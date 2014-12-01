import logging
import xml.etree.ElementTree as ET
from collections import namedtuple

from hope.domain.factory import make_point_feature
from hope.services.mrs import mrs_search
from hope.services.pisa import pisa
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


ChainTransform = namedtuple('ChainTransform', [
    'chain_id',
    'rxx', 'rxy', 'rxz', 'tx',
    'ryx', 'ryy', 'ryz', 'ty',
    'rzx', 'rzy', 'rzz', 'tz',
])

# TODO: Why is the PDB data downloaded from mrs and annotated manually. Why
#       not use the pdb option from the pisa service?
# TODO: Why is PIMAT and PKILL needed? These are not official PDB format
#       tokens.
# TODO: All of this needs testing to see if it's doing what's intended. I'm
#       suspicious of it.
# TODO: Should I use better structure for matrices? Can numpy help?


def is_chain_transformation_unity(ct):
    """
    Returns True if the diagonals are 1.0 and the rest 0.0.

    :param ct: the chain transformation to check the unity of.
    """
    if ct.rxx == 1.0 and ct.ryy == 1.0 and ct.rzz == 1.0 and \
       ct.rxy == 0.0 and ct.rxz == 0.0 and ct.ryx == 0.0 and \
       ct.ryz == 0.0 and ct.rzx == 0.0 and ct.rzy == 0.0:
        return True
    return False


def is_chain_transformation_stationary(ct):
    if ct.tx == 0.0 and ct.ty == 0.0 and ct.ty == 0.0:
        return True
    return False


class PisaFeatureProvider(object):
    def get_features(self, ac_code):
        _log.info("Getting features for '{}' from pisa".format(ac_code))

        annotated_pdb = self._get_annotated_pisa_pdb(ac_code)
        if annotated_pdb is None:
            _log.debug("No PISA data for '{}'".format(ac_code))
            return []

        # Upload the annotated PDB to whatif and use whatif to get
        # accessibility and symetry features.
        whatif_ac_code = whatif.call('UploadPDB', annotated_pdb)
        acc_sym_fts_pdb = whatif.call('ShowAccessAndSymmetry', ac_code)
        acc_sym_fts_pisa = whatif.call('ShowAccessAndSymmetry', whatif_ac_code)

        # TODO: Should the lengths of the two feature lists be the same?
        _log.debug("Found {} pdb features in whatif".format(
            len(acc_sym_fts_pdb)))
        _log.debug("Found {} pisa features in whatif".format(
            len(acc_sym_fts_pisa)))

        if len(acc_sym_fts_pdb) == 0 or len(acc_sym_fts_pisa) == 0:
            _log.info("No PISA-whatIf results for {}".format(ac_code))
            return []

        # For each PDB residue find the corresponding PISA residue
        features = []
        for pdb_ft in acc_sym_fts_pdb:
            for pisa_ft in acc_sym_fts_pisa:
                # Check if the residues are the same
                pdb_ft_res = pdb_ft['residue']
                pisa_ft_res = pisa_ft['residue']
                if pdb_ft_res['chain'] != pisa_ft_res['chain'] or \
                   pdb_ft_res['pdb_number'] != pisa_ft_res['pdb_number']:
                    continue

                position = int(pdb_ft_res['number'])

                # A single AccessAndSymmetryInfo has 15 values. See
                # http://wiws.cmbi.ru.nl/help" (entry:WSVJOP).
                pdb_values = pdb_ft['accsymvalues']
                pisa_values = pisa_ft['accsymvalues']

                # Structure only, contacts with neighbouring residues, chains
                # only
                feature = make_point_feature('PDB_ASIS_RESIDUECONTACTS', 'pisa',
                                             position)
                feature['score'] = pdb_values[10]
                features.append(feature)

                # Structure with symmetry, number of extra contacts after
                # symmetry operation
                feature = make_point_feature('PDB_SYMM_RESIDUECONTACTS', 'pisa',
                                             position)
                feature['score'] = pdb_values[12]
                features.append(feature)

                # Total number of biological contacts
                feature = make_point_feature('PDB_ASIS_RESIDUECONTACTS', 'pisa',
                                             position)
                feature['score'] = pisa_values[10]
                features.append(feature)

                feature = make_point_feature('PDB_ACCESS_CHAINONLY', 'pisa',
                                             position)
                feature['score'] = pdb_values[1]
                features.append(feature)

                feature = make_point_feature('PISA_ACCESS_ASSEMBLY', 'pisa',
                                             position)
                feature['score'] = pisa_values[3]
                features.append(feature)

        features = filter(lambda f: f is not None, features)
        assert None not in features

        _log.info("Got {} features from pisa".format(len(features)))
        return features

    def _get_annotated_pisa_pdb(self, ac_code):
        # TODO: Should this be done here?
        ac_code = ac_code.lower()

        cts, ias = self._get_chain_transformations(ac_code, 1, 1)

        _log.debug("Found {} cts".format(len(cts)))
        _log.debug("Found {} ias".format(len(ias)))

        if len(cts) == 0:
            _log.debug("No PISA data for '{}'".format(ac_code))
            return None

        # Get the pdb structure from mrs
        pdb_content = mrs_search.call("GetEntry", "pdb", ac_code)

        # Insert the transformations into the PDB
        modified_pdb_content = self._insert_transformations(pdb_content, cts,
                                                            ias)

        return modified_pdb_content

    def _get_chain_transformations(self, ac_code, set_num, assembly_num):
        """
        Gets the 3D rotation-translation biomolecule matrices.

        These matrices detail how chains in the specified PDB entry should be
        manipulated to obtain desired the PISA assembly.

        :param ac_code: the 4-letter PDB code we want the assembly of
        :param set_num: the PISA assembly set. "1" is most stable in solution
        :param assembly_num: the substructure within an assembly. Note that
                             structurally identical substructures get the same
                             assembly_num.
        :returns: a list of chain transformations
        """
        multimer_xml = pisa.get_assemblies_xml([ac_code])
        root = ET.fromstring(multimer_xml)

        # Unfortunately, multiple assemblies share the same <ID> subnode if
        # they are structurally identical So, we need indexing ("[1]") to get
        # only the first of an identical set of assemblies ('identical'
        # meaning "structurally identical except for ChainIDs")
        pdb_entry_elems = filter(lambda e: e.find('pdb_code').text == ac_code,
                                 root.findall('./pdb_entry'))
        assert len(pdb_entry_elems) == 1

        # Check the status of the pdb_entry
        if pdb_entry_elems[0].find('./status').text != "Ok":
            return [], []

        # Check that there are assemblies in the entry.
        if pdb_entry_elems[0].find('./total_asm').text == "0":
            return [], []

        pdb_entry_elem = pdb_entry_elems[0]
        asm_set_elems = filter(lambda e: e.find('ser_no').text == str(set_num),
                               pdb_entry_elem.findall('asm_set'))
        assert len(asm_set_elems) > 0
        asm_set_elem = asm_set_elems[0]

        assembly_elems = filter(
            lambda e: e.find('id').text == str(assembly_num),
            asm_set_elem.findall('assembly'))
        if len(assembly_elems) == 0:
            return []
        assembly_elem = assembly_elems[0]

        chain_transforms = []
        for molecule_elem in assembly_elem.findall('molecule'):
            chain_transform = ChainTransform(
                molecule_elem.find('chain_id').text,
                float(molecule_elem.find('rxx').text),
                float(molecule_elem.find('rxy').text),
                float(molecule_elem.find('rxz').text),
                float(molecule_elem.find('tx').text),
                float(molecule_elem.find('ryx').text),
                float(molecule_elem.find('ryy').text),
                float(molecule_elem.find('ryz').text),
                float(molecule_elem.find('ty').text),
                float(molecule_elem.find('rzx').text),
                float(molecule_elem.find('rzy').text),
                float(molecule_elem.find('rzz').text),
                float(molecule_elem.find('tz').text))
            chain_transforms.append(chain_transform)

        ignored_assemblies = []
        for assembly_elem in assembly_elems[1:]:
            for molecule_elem in assembly_elem.findall('molecule'):
                ignored_assemblies.append(molecule_elem.find('chain_id').text)
        return chain_transforms, ignored_assemblies

    def _insert_transformations(self, pdb_content, cts, ias):
        """
        Insert chain transformations into PDB content.

        :param pdb_content: the PDB content to update
        :param cts: the chain transformations to insert
        :param ias: the ignored assemblies to insert
        """

        output = ""
        in_scale_section = False
        for line in pdb_content.split('\n'):
            if line.startswith('SCALE'):
                in_scale_section = True

            # Insert the new PIMAT lines after the SCALE section
            if in_scale_section and not line.startswith('SCALE'):
                output += self._chain_transformations_to_pimat(cts)
                output += self._ignored_transformations_to_pikill(ias)
                in_scale_section = False

            # Don't copy existing PIMAT lines.
            if not in_scale_section and line.startswith('PIMAT'):
                continue

            output += line + '\n'
        return output

    def _chain_transformations_to_pimat(self, cts):
        """
        Convert chain transformations to PIMAT entries for a PDB file.

        Converts a series of {@link ChainTransform}s into a PDB MTRIX-like
        format.  The format mimics the PDB MTRIXn lines, only adding the ChainId
        at the end.  Transformations for HetAtom chainID's returned by Pisa
        (e.g. chainID = "[Mg]C:1001") are filtered out, since the WhatIf option
        this method targets treats hetatoms as part of their parent chains.  it
        yields:

        pos:      1         2         3         4         5         6         7
        01234567890123456789012345678901234567890123456789012345678901234567890
        PIMAT1 __i +rxx..... +rxy..... +rxz..... ______+tx.....    |  chainId\n
        PIMAT2 __i +ryx..... +ryy..... +ryz..... ______+ty.....    |  chainId\n
        PIMAT3 __i +rzx..... +rzy..... +rzz..... ______+tz.....    |  chainId\n
               (position used for pdb "don't use this line '1'") --^

        where:

        * 'i' = the array position, as integer number</dd>
        * 'r__' = the rotation matrix value, in range [-1,0,+1]
        * 't_' = the translation, in pdb units (= &aring;ngstrom)
        * '+' = sign position, either ' ' (space) or '-'
        * '.' = space always used by the number
        * '_' = leading whitespace available to be taken up by long numbers
        * ' ' = hard space, always present
        * '|' = the position where PDB's "don't use this line '1'" appears;
                Deliberately always clear (' ') for PIMAT lines

        //HDR    i +r_x..... +r_y..... +r_z..... +t_...........       chain
        PIMAT1   1  1.000000  0.000000  0.000000        0.00000       A
        PIMAT2   1  0.000000  1.000000  0.000000        0.00000       A
        PIMAT3   1  0.000000  0.000000  1.000000        0.00000       A
        PIMAT1   2  0.559048  0.722264  0.407186        0.00000       B
        PIMAT2   2 -0.789435  0.313528  0.527724        0.00000       B
        PIMAT3   2  0.253492 -0.616470  0.745457        0.00000       B
        PIMAT1   3  1.000000  0.000000  0.000000        0.00000       C
        PIMAT2   3  0.000000  1.000000  0.000000        0.00000       C
        PIMAT3   3  0.000000  0.000000  1.000000        0.00000       C
                                   ...
        PIMAT1 234  0.248875  0.325618 -0.912159        0.00000       C
        PIMAT2 234  0.325618 -0.915102 -0.237827        0.00000       C
        PIMAT3 234 -0.912159 -0.237827 -0.333773        0.00000       C

        :param cts: a list of chain transformations.
        """
        output = ""
        for i, ct in enumerate(cts):
            # Skip chains with long chainId's; These are individual metal
            # ions, WhatIf handles these implicitly along with their parent
            # chains.
            if len(ct.chain_id) > 1:
                continue

            if is_chain_transformation_unity(ct) and \
               is_chain_transformation_stationary(ct):
                dup_ltr = '+'
            else:
                dup_ltr = ' '

            output += (
                "PIMAT1 {0:3d} {3:9.6f} {4:9.6f} {5:9.6f} {6:14.5f}" +
                "       {1}{2}                \n" +
                "PIMAT2 {0:3d} {7:9.6f} {8:9.6f} {9:9.6f} {10:14.5f}" +
                "       {1}{2}                \n" +
                "PIMAT3 {0:3d} {11:9.6f} {12:9.6f} {13:9.6f} {14:14.5f}" +
                "       {1}{2}                \n").format(
                    i, ct.chain_id, dup_ltr, ct.rxx, ct.rxy, ct.rxz,
                    ct.tx, ct.ryx, ct.ryy, ct.ryz, ct.ty, ct.rzx,
                    ct.rzy, ct.rzz, ct.tz)
        return output

    def _ignored_transformations_to_pikill(self, ias):
        # Return empty if no chains need killing, effectively skipping the
        # section entirely
        if len(ias) == 0:
            return ""

        output = "PIKILL   "
        for chain_id in ias:
            # Ignore PISA's complex long-chain ID's
            if len(chain_id) == 1:
                output += chain_id
        output += '\n'
        return output
