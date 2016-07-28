import codecs
import logging

from itertools import chain, ifilter
from ConfigParser import SafeConfigParser

from hope.domain.models import Charge, Hydrophobicity, aa_differ, get_aa_for_letter
from hope.frontend.functions import blosum62, residue_by_profile
from hope.models.blast_hit import BlastHit


_log = logging.getLogger(__name__)


# TODO: Add logging
# TODO: Do all these classes belong here? Maybe factories.py?
#       something-else.py?
# TODO: Could possibly use Specification pattern for the business rules.
# TODO: Replace ifilter with filter: cannot use if list: when list is created
#       with ifilter because it's not yet a list.


class Report(object):
    def __init__(self, job):
        self._job = job
        self._sections = []

    @property
    def sections(self):
        return self._sections

    def add_section(self, section):
        self._sections.append(section)

    def render(self, renderer):
        return renderer.render_report(self)


# TODO: Should this be part of the composite?
class Section(object):
    def __init__(self, title):
        self._title = title
        self._score = 0
        self._elements = []

    @property
    def title(self):
        return self._title

    @property
    def score(self):
        return self._score

    @property
    def elements(self):
        return self._elements

    def add(self, element):
        self._elements.append(element)

    def adjust_score(self, change):
        self._score += change

    def render(self, renderer):
        return renderer.render_section(self)


class Paragraph(object):
    def __init__(self):
        self._elements = []

    @property
    def elements(self):
        return self._elements

    def add(self, element):
        assert hasattr(element, 'render') # TODO: Ducktyping
        self._elements.append(element)

    def render(self, renderer):
        return renderer.render_paragraph(self)


# TODO: Should be Text, and other Text should be LookupText or something
class FText(object):
    def __init__(self, text):
        self._text = text

    @property
    def text(self):
        return self._text

    def render(self, renderer):
        return renderer.render_ftext(self)


class Text(object):
    # TODO: hardcoded path
    # Use codecs so we can force utf-8 reading.
    ini = SafeConfigParser()
    path = '/home/jon/projects/jonblack/hope-flask/hope/report/content_text.ini'
    ini.readfp(codecs.open(path, 'r', 'utf8'))

    def __init__(self, section, option, *args):
        self._section = section
        self._option = option
        self._args = args

    @property
    def text(self):
        text = Text.ini.get(self._section, self._option)
        if len(self._args) > 0:
            text = text.format(*self._args)
        return text

    def render(self, renderer):
        return renderer.render_text(self)


class List(object):
    def __init__(self):
        self._items = []

    @property
    def items(self):
        return self._items

    def add(self, item):
        self._items.append(item)

    def render(self, renderer):
        return renderer.render_list(self)


class Link(object):
    def __init__(self, text, url):
        self._text = text
        self._url = url

    @property
    def text(self):
        return self._text

    @property
    def url(self):
        return self._url

    def render(self, renderer):
        return renderer.render_link(self)


class SpLink(Link):
    url_base = "http://www.uniprot.org/uniprot/"

    def __init__(self, swissprot_id):
        url = SpLink.url_base + swissprot_id
        super(self.__class__, self).__init__(swissprot_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)


class PdbLink(Link):
    url_base = "http://pdb.rcsb.org/pdb/explore/explore.do?structureId="

    def __init__(self, pdb_id):
        url = PdbLink.url_base + pdb_id
        super(self.__class__, self).__init__(pdb_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)


class Image(object):
    def __init__(self, uri):
        self._uri = uri

    @property
    def uri(self):
        return self._uri

    def render(self, renderer):
        return renderer.render_image(self)


# TODO: Is this really needed. Duck-typing might help reduce code.
class SectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self, title):
        raise NotImplemented

# TODO: Could use Specification pattern for all these rules.

class MethodSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Method")
        p1 = Paragraph()

        pdb_blast_hit = self._job.get_blast_hit("pdb")
        su_blast_hit = self._job.get_blast_hit('swissprot')
        if pdb_blast_hit:
            if pdb_blast_hit.get_hit_type() == BlastHit.HitType.template:
                p1.add(Text('method', 'model'))
                # TODO: Find out what this is doing and make it a single
                # function in BlastHit.
                if pdb_blast_hit.get_identity() - pdb_blast_hit.get_required_identity() < 5:
                    p1.add(Text('method', 'low_identity'))
                p1.add(Text('method', 'template'))
                p1.add(PdbLink(pdb_blast_hit.get_accession_code()))
                su_blast_hit = self._job.get_blast_hit("swissprot")
                if su_blast_hit:
                    p1.add(Text('method', 'uniprot'))
                    p1.add(SpLink(su_blast_hit.get_accession_code()))
            elif pdb_blast_hit.get_hit_type() == BlastHit.HitType.structure:
                p1.add(Text('method', 'structure'))

                p1.add(Text('method', 'pdb'))
                p1.add(PdbLink(pdb_blast_hit.get_accession_code()))
                if su_blast_hit:
                    p1.add(Text('method', 'uniprot_annotation'))
                    p1.add(SpLink(su_blast_hit.get_accession_code()))
            else:
                raise ValueError("Unexpected BLAST hit type: '{}'".format(
                    pdb_blast_hit.get_hit_type()))
        else:
            p1.add(Text('method', 'no_structure'))
            if su_blast_hit:
                p1.add(Text('method', 'uniprot'))
                p1.add(SpLink(su_blast_hit.get_accession_code()))
        p1.add(Text('method', 'method'))
        section.add(p1)
        return section


class AminoAcidSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section('Amino Acids')

        wld = self._job.wildtype
        mut = self._job.mutant
        pos = self._job.position

        p1 = Paragraph()
        p1.add(Text('amino_acid', 'info', wld.name, mut.name, pos))
        section.add(p1)

        p2 = Paragraph()
        p2.add(Text('amino_acid', 'figure'))
        section.add(p2)

        p3 = Paragraph()
        p3.add(Image('images/aa/' + wld.code + '.jpg'))
        p3.add(Image('images/mutation_arrow.jpg'))
        p3.add(Image('images/aa/' + mut.code + '.jpg'))
        section.add(p3)

        p4 = Paragraph()
        if aa_differ(wld, mut):
            p4.add(Text('amino_acid', 'differences'))

            if mut.size < wld.size:
                p4.add(Text('amino_acid', 'smaller'))
            elif mut.size > wld.size:
                p4.add(Text('amino_acid', 'bigger'))

            if wld.charge != mut.charge:
                p4.add(Text('amino_acid', 'charge',
                            wld.charge.name, mut.charge.name))

            if wld.hydrophobicity.value != mut.hydrophobicity.value:
                if wld.letter != 'G' or mut.letter != 'G':
                    if wld.hydrophobicity.value > mut.hydrophobicity.value:
                        p4.add(Text('amino_acid', 'wld_more_hydrophobic'))
                    else:
                        p4.add(Text('amino_acid', 'mut_more_hydrophobic'))

            if mut.code == 'SEC' or mut.code == 'PYL':
               p4.add(Text('amino_acid', 'unnatural_mutant'))
            section.add(p4)

        p5 = Paragraph()
        p5.add(Text('amino_acid', 'explain_report'))
        section.add(p5)

        return section


class ActiveSiteSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section('Active Site')
        p1 = Paragraph()
        p1.add(Text('active_site', 'active_site'))
        section.add(p1)
        return section


class ContactsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section('Contacts')
        section = self._process_metal_contacts(section)
        section = self._process_disulfide_bridges(section)
        section = self._process_ligand_contacts(section)
        section = self._process_dna_interactions(section)
        section = self._process_nucleotide_interactions(section)
        section = self._process_hydrogen_bonds(section)
        section = self._process_bindings_sites(section)
        section = self._process_cross_links(section)
        section = self._process_salt_bridges(section)
        section = self._process_lipid_contacts(section)
        section = self._process_multimer_contacts(section)
        return section

    def _process_metal_contacts(self, section):
        pos = self._job.position

        # XXX: Using first feature. See Issue #80
        metals = self._job.find_features(pos, 'METAL')
        ca_binds = self._job.find_features(pos, 'CA_BIND')
        cm_contacts = self._job.find_features(pos, 'CYSTEINE_METAL_CONTACT')

        # TODO: Not the most elegant; probably not fast either.
        if not metals and not ca_binds and not cm_contacts:
            if self._job.find_features(pos - 1, 'METAL') or \
               self._job.find_features(pos + 1, 'METAL') or \
               self._job.find_features(pos - 1, 'CA_BIND') or \
               self._job.find_features(pos + 1, 'CA_BIND') or \
               self._job.find_features(pos - 1, 'CYSTEINE_METAL_CONTACT') or \
               self._job.find_features(pos + 1, 'CYSTEINE_METAL_CONTACT'):
                section.add(Text('contacts', 'metal_neighbour'))
        else:
            if ca_binds:
                note = "Calcium"
            elif cm_contacts:
                note = cm_contacts[0].metadata['note']
            elif metals:
                note = metals[0].metadata['note']
            else:
                note = "unspecified metal"

            if cm_contacts:
                section.add(Text('contacts', 'cysteine_metal', note))
            elif metals:
                if metals[0].source == 'whatif':
                    if metals[0].metadata['score'] > 0.24:
                        section.add(Text('contacts', 'metal_whatif'))
                elif metals[0].source == 'uniprot':
                    section.add(Text('contacts', 'metal_uniprot'))

            wld = self._job.wildtype
            mut = self._job.mutant

            if wld.size != mut.size:
                # TODO: This is duplicated from amino_acid.
                if mut.size < wld.size:
                    section.add(Text('amino_acid', 'smaller'))
                elif mut.size > wld.size:
                    section.add(Text('amino_acid', 'bigger'))
                section.add(Text('contacts', 'metal_size_differs', note))

            if wld.charge != mut.charge:
                section.add(Text('contacts', 'charges_differ', note))
                section.add(Text('amino_acid', 'charge', wld.charge.name,
                                 mut.charge.name))
                if wld.charge == Charge.NEGATIVE:
                    if mut.charge == Charge.NEUTRAL:
                        section.add(Text('contacts', 'lost_negative_charge',
                                         note))
                    else:
                        section.add(Text('contacts', 'intro_positive_charge',
                                         note))
                elif wld.charge == Charge.NEUTRAL:
                    if mut.charge == Charge.NEGATIVE:
                        section.add(Text('contacts', 'disturb_interaction',
                                         note))
                    else:
                        section.add(Text('contacts', 'intro_positive_charge',
                                         note))
                elif wld.charge == Charge.POSITIVE:
                    section.add(Text('contacts', 'disturb_interaction', note))

            if wld.code == 'Cys' and 'iron' in note:
                section.add(Text('contacts', 'fes_disturbed'))

        return section

    def _process_disulfide_bridges(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        disulfides = self._job.find_features(pos, 'METAL')

        if not disulfides:
            disulfides = self._job.find_features(pos - 1, 'METAL')
            disulfides.extend(self._job.find_features(pos + 1, 'METAL'))

            if disulfides:
                if aa_differ(wld, mut):
                    section.add(Text('contacts', 'ss_bridge_neighbour'))

        else:
            # XXX: The source of the feature matters. Due to issue #80 we may
            # not be selecting the most optimal.
            disulfide = disulfide[0]
            if disulfide.source == 'whatif':
                section.add(Text('contacts', 'ss_bridge_whatif'))
            elif disulfide.source == 'uniprot':
                section.add(Text('contacts', 'ss_bridge_uniprot'))

            if aa_differ(wld, mut):
              section.add(Text('contacts', 'aa_prop_differ'))

        return section

    def _process_ligand_contacts(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        ligands = self._job.find_features(pos, 'LIGAND')

        if not ligands:
            ligands = self._job.find_features(pos - 1, 'LIGAND')
            ligands.extend(self._job.find_features(pos + 1, 'LIGAND'))
            if len(ligands) > 0:
                if aa_differ(wld, mut):
                    section.add(Text('contacts', 'ligand_neighbour'))
        else:
            ligand = ligands[0]
            if ligand.source == 'whatif':
                section.add(Text('contacts', 'ligand_whatif'))
                # TODO: hardcoded url
                url = "http://ligand-expo.rcsb.org/pyapps/ldHandler.py?formid=cc-index-search&target={}&operation=ccid".format(ligand.metadata['note'])
                section.add(Link(ligand.metadata['note'], url))

            if aa_differ(wld, mut):
                section.add(Text('contacts', 'ligand_aa_prop_differ'))

        return section

    def _process_dna_interactions(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        p_nucleics = self._job.find_features(pos, 'PROTEIN_NUCLEIC')
        dna_binds = self._job.find_features(pos, 'DNA_BIND')

        if p_nucleics or dna_binds:
            p_nucleics = self._job.find_features(pos - 1, 'PROTEIN_NUCLEIC')
            p_nucleics.extend(self._job.find_features(pos + 1, 'PROTEIN_NUCLEIC'))
            dna_binds = self._job.find_features(pos - 1, 'DNA_BIND')
            dna_binds.extend(self._job.find_features(pos + 1, 'DNA_BIND'))

            if p_nucleics or dna_binds:
                if aa_differ(wld, mut):
                    section.add(Text('contacts', 'dna_int_neighbour'))
        elif p_nucleics:
            # XXX: The source of the feature matters. Due to issue #80 we may
            # not be selecting the most optimal.
            p_nucleic = p_nucleic[0]
            if p_nucleic.source != 'whatif' or \
               p_nucleic.metadata['score'] >= 0.25:
                if aa_differ(wld, mut):
                    section.add(Text('contacts', 'dna_int_aa_prop_differ'))
                    if dna_binds:
                        dna_bind = dna_binds[0]
                        section.add(Text('contacts', 'dna_int_uniprot',
                                         dna_bind.metadata['note']))
                    elif p_nucleic:
                        section.add(Text('contacts', 'dna_int_whatif'))
        return section

    def _process_nucleotide_interactions(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        np_binds = self._job.find_features(pos, 'NP_BIND')

        if not np_binds:
            np_binds = self._job.find_features(pos - 1, 'NP_BIND')
            np_binds.extend(self._job.find_features(pos + 1, 'NP_BIND'))
            if np_binds:
                section.add(Text('contacts', 'nuc_int_neighbour'))
        else:
            if aa_differ(wld, mut):
                np_bind = np_bind[0]
                section.add(Text('contacts', 'nuc_int_aa_prop_differ',
                                 np_bind.metadata['note']))
        return section

    def _process_hydrogen_bonds(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        h_bonds = self._job.find_features(pos, 'HYDROGEN_BOND')
        h_bonds = filter(lambda x: x.metadata['score'] <= 3.5, h_bonds)
        h_bonds = filter(lambda x: x.metadata['note'] not in ['O', 'N'], h_bonds)
        h_bonds = filter(lambda x: x.pos_from == pos, h_bonds)

        if h_bonds > 0:
            p1 = Paragraph()
            h_bonds_valid = filter(lambda x: x.pos_to is not None, h_bonds)
            if h_bonds_valid > 0:
                p1.add(Text('contacts', 'hbond'))
                l1 = List()
                for h_bond in h_bonds_valid:
                    residue = self._job.get_residue(h_bond.pos_to)
                    l1.add(Text('contacts', 'hbond_acceptor',
                                residue.amino_acid.name, h_bond.pos_to))
                p1.add(l1)
                section.add(p1)

            # TODO: The below text is shown even in cases where the
            # hydrogenbonds are considered invalid. Is this correct?
            if wld.size != mut.size:
                p = Paragraph()
                p.add(Text('contacts', 'hbond_size_differs'))
                section.add(p)

            if wld.hydrophobicity != mut.hydrophobicity:
                p = Paragraph()
                p.add(Text('contacts', 'hbond_hydr_differs'))
                section.add(p)
        return section

    def _process_bindings_sites(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        bindings = self._job.find_features(pos, 'BINDING')
        sites = self._job.find_features(pos, 'SITES')

        if not bindings or not sites:
            bindings = self._job.find_features(pos - 1, 'BINDING')
            bindings.extend(self._job.find_features(pos + 1, 'BINDING'))
            sites = self._job.find_features(pos - 1, 'SITES')
            sites.extend(self._job.find_features(pos + 1, 'SITES'))
            if bindings or sites:
                if aa_differ(wld, mut):
                    section.add(Text('contacts', 'bindingsite_neighbour'))
        else:
            if aa_differ(wld, mut):
                section.add(Text('contacts', 'bindingsite_aa_prop_differ',
                                 binding[0].metadata['note']))

        return section

    def _process_cross_links(self, section):
        pos = self._job.position

        crosslinks = self._job.find_features(pos, 'CROSSLINK')
        if crosslinks:
            section.add(Text('contacts', 'crosslink'))
        return section

    def _process_salt_bridges(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # TODO: Is it possible for a salt bridge to not start from the current
        #       residue but still be a feature on it?
        salt_bridges = self._job.find_features(pos, 'SALT_BRIDGE')
        salt_bridges = filter(lambda x: x.pos_from == pos, salt_bridges)
        salt_bridges = filter(lambda x: x.pos_to is not None, salt_bridges)

        if salt_bridges:
            p = Paragraph()
            p.add(Text('contacts', 'salt_bridge'))
            section.add(p)

        p = Paragraph()
        l1 = List()
        for salt_bridge in salt_bridges:
            residue = self._job.get_residue(salt_bridge.pos_to)
            l1.add(Text('contacts', 'salt_bridge_contact',
                        residue.amino_acid.name,
                        salt_bridge.pos_to))
        p.add(l1)
        section.add(p)

        if salt_bridges:
            if wld.charge != mut.charge:
                p = Paragraph()
                p.add(Text('contacts', 'salt_bridge_charge_differs'))
                section.add(p)

        return section

    def _process_lipid_contacts(self, section):
        pos = self._job.position

        # TODO: Is it possible for a salt bridge to not start from the current
        #       residue but still be a feature on it?
        # XXX: Using first feature. See Issue #80
        lipids = self._job.find_features(pos, 'LIPID')
        if lipids:
            section.add(Text('contacts', 'lipid', lipids[0].metadata['note']))
        return section

    def _process_multimer_contacts(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        multimers = self._job.find_features(pos, 'MULTIMER')
        access_assemblies = self._job.find_features(pos, 'PISA_ACCESS_ASSEMBLY')
        access_chains = self._job.find_features(pos, 'PDB_ACCESS_CHAINONLY')

        if multimers:
            if access_assemblies and access_chains:
                if access_assemblies[0].metadata['score'] < \
                   access_chains[0].metadata['score']:
                    section.add(Text('contacts', 'multimer_pdb_pisa'))
                else:
                    section.add(Text('contacts', 'multimer_pdb'))
            else:
                section.add(Text('contacts', 'multimer_pdb'))

            if wld.size != mut.size:
                if wld.size > mut.size:
                    section.add(Text('contacts', 'multimer_wt_bigger'))
                else:
                    section.add(Text('contacts', 'multimer_wt_smaller'))

            if wld.hydrophobicity != mut.hydrophobicity:
                if wld.hydrophobicity > mut.hydrophobicity:
                    section.add(Text('contacts', 'multimer_wt_hydrophobe'))
                else:
                    section.add(Text('contacts', 'multimer_mt_hydrophobe'))

            if wld.charge != mut.charge:
                # TODO: Is it possible for a salt bridge to not start from the current
                #       residue but still be a feature on it?
                salt_bridges = self._job.find_features(pos, 'SALT_BRIDGES')
                salt_bridges = ifilter(lambda x: x.pos_from == pos)
                salt_bridges = ifilter(lambda x: x.pos_to is not None)
                salt_bridges = ifilter(lambda x: x.metadata['score'] > 0.25)
                if salt_bridges:
                    if mut.charge == Charge.NEUTRAL:
                        section.add(Text('contacts', 'multimer_lost_salt_bridge'))
                    else:
                        section.add(Text('contacts', 'multimer_lost_salt_bridge_repulsion'))
        else:
            if access_assemblies and access_chains:
                if access_assemblies[0].metadata['score'] < \
                   access_assemblies[0].metadata['score']:
                    section.add(Text('contacts', 'multimer_pisa'))

                    if wld.size != mut.size:
                        if wld.size > mut.size:
                            section.add(Text('contacts', 'multimer_wt_bigger'))
                        else:
                            section.add(Text('contacts', 'multimer_wt_smaller'))

                    if wld.hydrophobicity != mut.hydrophobicity:
                        if wld.hydrophobicity > mut.hydrophobicity:
                            section.add(Text('contacts', 'multimer_wt_hydrophobe'))
                        else:
                            section.add(Text('contacts', 'multimer_mt_hydrophobe'))

                    if wld.charge != mut.charge:
                        # TODO: Is it possible for a salt bridge to not start from the current
                        #       residue but still be a feature on it?
                        salt_bridges = self._job.find_features(pos, 'SALT_BRIDGES')
                        salt_bridges = ifilter(lambda x: x.pos_from == pos)
                        salt_bridges = ifilter(lambda x: x.pos_to is not None)
                        salt_bridges = ifilter(lambda x: x.metadata['score'] > 0.25)
                        if salt_bridges:
                            if mut.charge == Charge.NEUTRAL:
                                section.add(Text('contacts', 'multimer_lost_salt_bridge'))
                            else:
                                section.add(Text('contacts', 'multimer_lost_salt_bridge_repulsion'))
        return section


class StructureSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Structure")

        section = self._process_active_site(section)
        section = self._process_transmembrane_domains(section)
        section = self._process_intramembrane_domains(section)
        section = self._process_domains(section)
        section = self._process_motifs(section)
        section = self._process_regions(section)
        section = self._process_zinc_fingers(section)
        section = self._process_signal_peptides(section)
        section = self._process_transit_peptides(section)
        section = self._process_repeats(section)
        section = self._process_topological_domains(section)
        section = self._process_proline_effect(section)
        section = self._process_glycine_effect(section)

        # only show the secondary structure report if structure doesn't provide
        # any information.
        # TODO: It would be nicer if the condition were something like:
        #       `if no_structure`.
        if len(section.elements) == 0:
            section = self._process_secondary_structure(section)
        return section

    def _process_active_site(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        active_sites = self._job.find_features(pos - 1, 'ACT_SITE')
        active_sites.extend(self._job.find_features(pos + 1, 'ACT_SITE'))
        if active_sites:
            if aa_differ(wld, mut):
                section.add(Text('structure', 'active_site'))
        return section

    def _process_transmembrane_domains(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        transmems = self._job.find_features(pos, 'TRANSMEM')
        if transmems:
            if transmems[0].source == 'uniprot':
                section.add(Text('structure', 'transmem_uniprot'))
            elif transmems[0].source == 'reprof':
                section.add(Text('structure', 'transmem_reprof'))

            # XXX: Explicitly checking for multiple. See Issue #80.
            if len(transmems) > 1:
                if wld.charge != mut.charge:
                    section.add(Text('amino_acid', 'charge', wld.charge.name,
                                     mut.charge.name))
                section.add(Text('structure', 'transmem_charge_differs'))

                if wld.size != mut.size:
                    # TODO: This is duplicated from amino_acid.
                    if mut.size < wld.size:
                        section.add(Text('amino_acid', 'smaller'))
                    elif mut.size > wld.size:
                        section.add(Text('amino_acid', 'bigger'))
                    section.add(Text('structure', 'transmem_size_differs'))

                if wld.hydrophobicity != mut.hydrophobicity:
                    # TODO: This is duplicated from amino_acid
                    if wld.letter != 'G' or mut.letter != 'G':
                        if wld.hydrophobicity.value > mut.hydrophobicity.value:
                            section.add(
                                Text('amino_acid', 'wld_more_hydrophobic'))
                        else:
                            section.add(
                                Text('amino_acid', 'mut_more_hydrophobic'))
                    section.add(Text('structure', 'transmem_hydr_differs'))
            else:
                # There is only one transmembrane domain
                if wld.size != mut.size:
                    # TODO: This is duplicated from amino_acid.
                    if mut.size < wld.size:
                        section.add(Text('amino_acid', 'smaller'))
                    elif mut.size > wld.size:
                        section.add(Text('amino_acid', 'bigger'))
                    section.add(Text('structure', 'transmem_size_differs_one_tmb'))

                if wld.hydrophobicity != mut.hydrophobicity:
                    # TODO: This is duplicated from amino_acid
                    if wld.letter != 'G' or mut.letter != 'G':
                        if wld.hydrophobicity.value > mut.hydrophobicity.value:
                            section.add(
                                Text('amino_acid', 'wld_more_hydrophobic'))
                        else:
                            section.add(
                                Text('amino_acid', 'mut_more_hydrophobic'))
                    section.add(Text('structure', 'transmem_hydr_differs_one_tmb'))
        return section

    def _process_intramembrane_domains(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        intramems = self._job.find_features(pos, 'INTRAMEM')

        if intramems:
            section.add(Text('structure', 'intramem'))

            if wld.hydrophobicity != mut.hydrophobicity:
                # TODO: What is special about these amino acids? What is it
                # really checking? Something to do with hydrophobicity. Can I
                # just check the attribute on the amino acid?
                if wld.letter in 'FCVIPWALM':
                    section.add(Text('structure', 'intramem_mut_hydrophobic'))
                elif wld.letter in 'RKDENQHYST':
                    section.add(Text('structure', 'intramem_mut_hydrophylic'))

            if wld.size != mut.size:
                if wld.size > mut.size:
                    section.add(Text('structure', 'intramem_mut_smaller'))
                else:
                    section.add(Text('structure', 'intramem_mut_bigger'))
        return section

    def _process_domains(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Explicitly uses all features, but doesn't check for duplicates.
        #      See Issue #80.
        domains = self._job.find_features(pos, 'DOMAIN')
        if domains and aa_differ(wld, mut):
            section.add(Text('structure', 'domain'))
            section.add(List([d.metadata['note'] for d in domains]))
            section.add(Text('structure', 'domain_props'))
        return section

    def _process_motifs(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        motifs = self._job.find_features(pos, 'MOTIF')
        if motifs and aa_differ(wld, mut):
            section.add(Text('structure', 'domain_motif',
                             motifs[0].metadata['note']))
        return section

    def _process_regions(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        regions = self._job.find_features(pos, 'REGION')
        if regions and aa_differ(wld, mut):
            section.add(Text('structure', 'domain_region',
                             regions[0].metadata['note']))
        return section

    def _process_zinc_fingers(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        fingers = self._job.find_features(pos, 'ZN_FING')
        if fingers and aa_differ(wld, mut):
            section.add(Text('structure', 'domain_finger'))
        return section

    def _process_signal_peptides(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        signals = self._job.find_features(pos, 'SIGNAL')
        if signals:
            section.add(Text('structure', 'signal_peptide'))
            if aa_differ(wld, mut):
                section.add(Text('structure', 'signal_peptide_aa_prop_differ'))
            else:
                section.add(Text('structure', 'signal_peptide_aa_prop_equal'))
        return section

    def _process_transit_peptides(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        tr_peptides = self._job.find_features(pos, 'TRANSIT_PEPTIDES')
        if tr_peptides:
            section.add(Text('structure', 'transit_peptide',
                             tr_peptides[0].source))
        return section

    def _process_repeats(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        repeats = self._job.find_features(pos, 'REPEAT')
        if repeats:
            if aa_differ(wld, mut):
                section.add(Text('structure', 'repeated', repeats[0].source))
        return section

    def _process_topological_domains(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        top_domains = self._job.find_features(pos, 'TOPO_DOM')
        if top_domains:
            note = top_domains[0].metadata['note']
            if aa_differ(wld, mut) and \
               note not in ['Cytoplasmic', 'Extracellular']:
                section.add(Text('structure', 'repeated', note))
        return section

    def _process_proline_effect(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # TODO: Support clearer comparision e.g. mut != AminoAcid.Proline
        if mut.letter != 'P':
            if wld.letter == 'P':
                section.add(Text('structure', 'proline_wildtype'))
        else:
            # XXX: Using last feature. See Issue #80
            helices = self._job.find_features(pos, 'HELIX')
            if helices:
                if mut.letter == 'P':
                    # Is the current position one of the first three residues
                    # of a helix?
                    # TODO: Condition was residue.in_structural_element
                    h_pos = (pos - helices[-1]['beg']) + 1
                    if h_pos >= 1 and h_pos <= 3:
                        if helices[-1].source == 'whatif':
                            section.add(Text('structure', 'helix_whatif'))
                        elif helices[-1].source == 'uniprot':
                            section.add(Text('structure', 'helix_uniprot'))
                        elif helices[-1].source == 'reprof':
                            section.add(Text('structure', 'helix_reprof'))
                        section.add(Image('images/proline_in_helix.jpg'))
                        section.add(Text('structure', 'helix_proline_mut'))
                    else:
                        proline_mutations = self._job.find_features(
                                pos, 'PROLINE_MUTATION')
                        if proline_mutations:
                            if proline_mutations[0]['value'] > 0.5:
                                section.add(Text('structure',
                                                 'helix_proline_stabelise'))
                else:
                    # Mutated into another residue other than a proline
                    # TODO: More descriptive condition: what is it checking?
                    if wld.letter in 'AMELK' and mut.letter not in 'AMELK':
                        if helices[-1].source == 'whatif':
                            section.add(Text('structure', 'helix_whatif'))
                        elif helices[-1].source == 'uniprot':
                            section.add(Text('structure', 'helix_uniprot'))
                        elif helices[-1].source == 'reprof':
                            section.add(Text('structure', 'helix_reprof'))
                        section.add(Text('structure', 'helix_unfavourable_mut'))

            # XXX: Using first feature. See Issue #80
            proline_mutations = self._job.find_features(pos, 'PROLINE_MUTATION')
            if proline_mutations:
                if proline_mutations[0]['value'] > 0.5:
                    section.add(Text('structure', 'proline_stabelisation'))
                else:
                    section.add(Text('structure', 'proline_inflexible'))

        return section

    def _process_glycine_effect(self, section):
        wld = self._job.wildtype
        mut = self._job.mutant

        if wld.letter == 'G':
            section.add(Text('structure', 'glycine_flexible'))

        if mut.letter == 'G':
            section.add(Text('structure', 'glycine_introduced'))

        return section

    def _process_secondary_structure(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature after reverse sorting. See Issue #80
        # TODO: Why sort in reverse by source?
        helices = self._job.find_features(pos, 'HELIX')
        helices.sort(reverse=True, key=lambda x: x.source)
        helix = helices[0] if helices else None

        strands = self._job.find_features(pos, 'STRAND')
        strands.sort(reverse=True, key=lambda x: x.source)
        strand = strands[0] if strands else None

        turns = self._job.find_features(pos, 'TURN')
        turns.sort(reverse=True, key=lambda x: x.source)
        turn = turns[0] if turns else None

        if helix:
            if mut.letter == 'P':
                # XXX: Using last feature. See Issue #80
                # TODO: This is slightly different to 3d structure version
                #       because of sorting in reverse.
                # TODO: Condition was residue.in_structural_element
                h_pos = (pos - helix['beg']) + 1
                if h_pos >= 1 and h_pos <= 3:
                    proline_mutations = self._job.find_features(
                        pos, 'PROLINE_MUTATION')
                    if proline_mutations and proline_mutations[0]['score'] > 0.5:
                        section.add(Text('structure', 'helix_proline_stabelise'))
                else:
                    if helix.source == 'whatif':
                        section.add(Text('structure', 'helix_whatif'))
                    elif helix.source == 'uniprot':
                        section.add(Text('structure', 'helix_uniprot'))
                    elif helix.source == 'reprof':
                        section.add(Text('structure', 'helix_reprof'))
                    section.add(Text('structure', 'helix_proline_mut'))
                    section.add(Image('images/proline_in_helix.jpg'))
            elif wld.letter in 'AMELK' and not mut.letter in 'AMELK':
                # TODO: More descriptive condition (above): what is it checking?
                if helix.source == 'whatif':
                    section.add(Text('structure', 'helix_whatif'))
                elif helix.source == 'uniprot':
                    section.add(Text('structure', 'helix_uniprot'))
                elif helix.source == 'reprof':
                    section.add(Text('structure', 'helix_reprof'))
                section.add(Text('structure', 'helix_unfavourable_mut'))
        elif strand:
            if wld.letter in 'VITWYF' and mut.letter not in 'VITWYF':
                if strand.source == 'whatif':
                    section.add(Text('structure', 'strand_whatif'))
                elif strand.source == 'uniprot':
                    section.add(Text('structure', 'strand_uniprot'))
                elif strand.source == 'reprof':
                    section.add(Text('structure', 'strand_reprof'))
        elif turn:
            if wld.letter in 'DGPNS' and mut.letter not in 'DGPNS':
                if turn.source == 'whatif':
                    section.add(Text('structure', 'turn_whatif'))
                elif turn.source == 'uniprot':
                    section.add(Text('structure', 'turn_uniprot'))
                elif turn.source == 'reprof':
                    section.add(Text('structure', 'turn_reprof'))
        return section


class VariantsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Variants")

        section = self._process_sequence_vars(section)
        section = self._process_expasys(section)
        section = self._process_splices(section)
        section = self._process_mutagens(section)
        section = self._process_conflicts(section)
        section = self._process_unsure_residues(section)

        return section

    def _process_sequence_vars(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        variants = self._job.find_features(pos, 'SEQUENCE_VARIANT')
        variant = None
        for f in variants:
            if f['variation'] == mut.letter:
                variant = f
                break

        if not variant:
            for v in variants:
                section.add(Text('variant', 'seq_var_non_matching'),
                                 v['variation'])
                if variant['note']:
                    section.add(Text('variant', 'mutant_annotation'),
                                     v['note'])
                if variant['beg'] != variant['end']:
                    section.add(Text('variant', 'larger_variant'))
        else:
            section.add(Text('variant', 'seq_var_matching'))
            if variant['feature_id']:
                url = 'http://www.expasy.org/cgi-bin/variant_pages/get-sprot-variant.pl?' + variant['feature_id']
                section.add(Text('variant', 'see_expasy'))
                section.add(Link(variant['feature_id'], url))
            if variant['note']:
                section.add(Text('variant', 'mutant_annotation'), v['note'])
            if variant['beg'] != variant['end']:
                section.add(Text('variant', 'larger_variant'))

        return section

    def _process_expasys(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        expasys = self._job.find_features(pos, 'EXPASY_VARIANT')
        expasy = None
        for f in expasys:
            if f.metadata['variation'] == mut.letter:
                expasy = f
                break

        if not expasy:
            for v in expasys:
                if not v.metadata['mutant']:
                    section.add(Text('variant', 'non_match', 'missing'))
                else:
                    section.add(Text('variant', 'non_match', v.metadata['mutant'].name))

                if variant.metadata['note']:
                    section.add(Text('variant', 'mutant_annotation'), v.metadata['note'])
                if variant.metadata['beg'] != variant.metadata['end']:
                    section.add(Text('variant', 'larger_variant'))
        else:
            if expasy.metadata['note'] == '':
                section.add(Text('variant', 'mutant_matches_variant',
                                 'undefined effect'))
            else:
                section.add(Text('variant', 'mutant_matches_variant',
                                 expasy.metadata['note']))

            url = 'http://www.expasy.org/cgi-bin/variant_pages/get-sprot-variant.pl?' + expasy.metadata['feature_id']
            section.add(Text('variant', 'see_expasy'))
            section.add(Link(expasy.metadata['feature_id'], url))

            if expasy.metadata['severity'] == 'UNCLASSIFIED':
                section.add(Text('variant', 'severity_unknown'))
            else:
                section.add(Text('variant', 'severity', expasy.metadata['severity']))

            if expasy.pos_beg != expasy.pos_end:
                section.add(Text('variant', 'larger_variant'))
        return section

    def _process_splices(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        splices = self._job.find_features(pos, 'EXPASY_VARIANT')

        if splices:
            section.add(Text('variant', 'splice'))
            for splice in splices:
                section.add(FText(splice.metadata['note']))
        return section

    def _process_mutagens(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        mutagens = self._job.find_features(pos, 'MUTAGEN')
        mutagen = None
        for f in mutagens:
            if f['variation'] == mut.letter:
                mutagen = f
                break

        if not mutagen:
            for m in mutagens:
                section.add(Text('variant', 'mutagen_non_matching',
                                 m.metadata['variation'], m.metadata['note']))
        else:
            section.add(Text('variant', 'mutagen_matching', mutagen.metadata['note']))
        return section

    def _process_conflicts(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        conflicts = self._job.find_features(pos, 'SEQUENCE_CONFLICT')
        conflict = None
        for f in conflicts:
            if f.metadata['variation'] == mut.letter:
                conflict = f
                break

        if not conflict:
            for c in conflicts:
                if v.metadata['mutant'] == '':
                    section.add(Text('variant', 'mutant_unmappable'))

                    if v.metadata['references']:
                        url = 'http://dx.doi.org/' + v['references']
                        section.add(FText('DOI:'))
                        section.add(Link(v['references'], url))

                    if c.pos_beg != c.pos_end:
                        section.add(Text('variant', 'larger_variant'))
        else:
            section.add(Text('variant', 'mutant_matches_conflict'),
                             conflict.metadata['note'])
            if v.metadata['references']:
                url = 'http://dx.doi.org/' + v.metadata['references']
                section.add(FText('DOI:'))
                section.add(Link(v['references'], url))

            if c.pos_beg != c.pos_end:
                section.add(Text('variant', 'larger_variant'))

        return section

    def _process_unsure_residues(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        u_residues = self._job.find_features(pos, 'UNSURE_RESIDUES')
        if u_residues:
            section.add(Text('variant', 'unsure', u_residues[0].metadata['note']))
        return section


class ConservationSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section('Conservation')

        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        hssp_profs = self._job.find_features(pos, 'PROFILE_HSSP')
        hssp_prof_wt = None
        for f in hssp_profs:
            if f.metadata['mutant'] == wld.letter:
                hssp_prof_wt = f
                break

        hssp_prof_mt = None
        for f in hssp_profs:
            if f.metadata['mutant'] == mut.letter:
                hssp_prof_mt = f
                break

        if hssp_prof_wt:
            if hssp_prof_wt.metadata['score'] == 100:
                section.add(Text('conservation', 'conserved'))

                if blosum62(wld.letter, mut.letter) > 0:
                    section.add(Text('conservation', 'conserved_mutantsimilar'))
                else:
                    section.add(Text('conservation', 'conserved_mutantdifferent'))
            elif hssp_prof_wt.metadata['score'] > 75:
                section.add(Text('conservation', 'veryconserved'))

                # XXX: Where does features come from? Bug in template too?
                if hssp_prof_mt and hssp_prof_mt['score'] > 0:
                    section.add(Text('conservation', 'veryconserved_mutantoccurs'))
                elif residue_by_blosum62('PROFILE_HSSP', wld, features, 0):
                    section.add(Text('conservation', 'veryconserved_similarmutantoccurs'))
                else:
                    section.add(Text('conservation', 'veryconserved_mutantoccursnever'))
            elif hssp_prof_wt.metadata['score'] < 50:
                section.add(Text('conservation', 'notconserved'))

                if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 50:
                    section.add(Text('conservation', 'notconserved_mutantcommon'))
                elif residue_by_profile(wld, hssp_profs, 50):
                    section.add(Text('conservation', 'notconserved_othermutantcommon'))

                    if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                        section.add(Text('conservation', 'notconserved_mutantoccurs'))
                    else:
                        rbp = residue_by_profile(wld, hssp_profs, 50)
                        if blosum62(rbp.letter, mut.letter) > 0:
                            section.add(Text('conservation', 'notconserved_similarmutantcommon'))
                        else:
                            section.add(Text('conservation', 'notconserved_differentmutantcommon'))
                elif hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                    section.add(Text('conservation', 'notconserved_mutantoccursinfrequent'))
                else:
                    section.add(Text('conservation', 'notconserved_mutantoccursnever'))
            else:
                # Remaining case which handles wildtype between 0.5 and 0.75
                # conservation scores.
                section.add(Text('conservation', 'mediumconserved'))

                # XXX: Where does features come from? Bug in template too?
                if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                    section.add(Text('conservation', 'mediumconserved_mutantoccurs'))
                elif residue_by_blosum62('PROFILE_HSSP', wld, features, 0):
                    section.add(Text('conservation', 'mediumconserved_similarmutant'))
                else:
                    section.add(Text('conservation', 'mediumconserved_mutantoccursnever'))

        if self._near_conserved_pos(90):
            section.add(Text('conservation', 'conservedneighbour'))

        return section

    def _near_conserved_pos(self, min_conservation):
        pos = self._job.position

        res_l = self._job.get_residue(pos - 1)
        hssp_profs_l = self._job.find_features(pos - 1, 'PROFILE_HSSP')
        hssp_profs_l = ifilter(lambda f: f.metadata['mutant'] == res_l.amino_acid.letter,
                               hssp_profs_l)

        res_r = self._job.get_residue(pos + 1)
        hssp_profs_r = self._job.find_features(pos + 1, 'PROFILE_HSSP')
        hssp_profs_r = ifilter(lambda f: f.metadata['mutant'] == res_r.amino_acid.letter,
                               hssp_profs_r)

        features = chain(hssp_profs_l, hssp_profs_r)
        for f in features:
            if f.metadata['score'] >= min_conservation:
                return True
        return False


class DomainsSectionFactory(SectionFactory):
    # TODO: Factor out duplicate feature gathering

    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Domains")

        section = self._process_interpro(section)
        section = self._process_spatial(section)

        return section

    def _process_interpro(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        url_base = 'http://www.ebi.ac.uk/interpro/entry/{}'

        processed = []
        interpros = self._job.find_features(pos, 'INTERPRO')
        for interpro in interpros:
            p1 = Paragraph()

            # Skip duplicate accession codes
            if interpro.metadata['ac_code'] in processed: continue
            processed.append(interpro.metadata['ac_code'])

            p1.add(Text('domains', 'hasdomain'))
            url = url_base.format(interpro.metadata['ac_code'])
            p1.add(FText(interpro.metadata['note'].title()))
            p1.add(Link(interpro.metadata['ac_code'], url))

            if interpro.metadata['note'] == 'SH2 motif':
                p1.add(Text('domains', 'sh2'))

            if 'Cadherin' in interpro.metadata['note']:
                p1.add(Text('domains', 'cadherin'))

            if 'Immunoglobulin' in interpro.metadata['note']:
                p1.add(Text('domains', 'immunoglobulin'))
            section.add(p1)

            # Process GO terms
            if interpro.metadata['go_terms']:
                p2 = Paragraph()
                p2.add(Text('domains', 'go_intro'))
                section.add(p2)

                parent_terms = []
                p3 = Paragraph()
                l1 = List()
                for go_term in interpro.metadata['go_terms']:
                    p = Paragraph()
                    p.add(FText(go_term['name'].title()))
                    url = url_base.format(go_term['id'])
                    p.add(Link(go_term['id'], url))
                    l1.add(p)
                    parent_terms.extend(go_term['interesting_parents'])
                p3.add(l1)
                section.add(p3)

                if parent_terms:
                    p4 = Paragraph()
                    p4.add(Text('domains', 'go_parents'))
                    section.add(p4)

                    p5 = Paragraph()
                    l2 = List()
                    for parent_term in parent_terms:
                        p = Paragraph()
                        p.add(FText(parent_term['name'].title()))
                        url = url_base.format(parent_term['id'])
                        p.add(Link(parent_term['id'], url))
                        l2.add(p)
                    section.add(l2)
        return section

    def _process_spatial(self, section):
        """
        Check whether the mutated residue is located on the surface where it
        can directly disturb binding.
        """

        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        spatials = self._job.find_features(pos, 'SPATIAL')
        res_function = self._get_residue_function(pos)
        touched_domains = self._get_touched_domains(pos)

        if touched_domains:
            for td in touched_domains:
                p = Paragraph()
                # Create the key for the report text.
                if td not in ['activity', 'binding', 'inhibitor', 'regulator']:
                    td = 'other'
                text_key = "{}_{}".format(res_function, td)
                p.add(Text('domains', text_key))
                section.add(p)
        else:
            solvents = self._job.find_features(pos, 'SOLVENT_ACCESS')
            p = Paragraph()
            if solvents:
                if self._residue_is_buried(pos):
                    text_key = "buried_{}".format(res_function)
                else:
                    text_key = "notburied_{}".format(res_function)
                p.add(Text('domains', text_key))

                # XXX: Using first feature. See Issue #80
                if solvents[0].source == 'reprof':
                    p.add(Text('domains', 'reprof'))
            else:
                if res_function != 'unknown':
                    text_key = "nonsolvent_{}".format(res_function)
                    p.add(Text('domains', text_key))
            section.add(p)
        return section

    def _residue_is_buried(self, pos):
        # XXX: This funcion return None in some cases, which isn't very truthy.
        _log.debug("Checking if {} is buried".format(pos))

        amino_acid = self._job.get_residue(pos).amino_acid

        # XXX: Using first feature. See Issue #80
        paos = self._job.find_features(pos, 'PDB_ACCESS_CHAINONLY')
        pao_feature = paos[0] if paos else None

        if pao_feature:
            accessibility = pao_feature['score']

            if amino_acid.code in ['ALA', 'GLY']:
                return accessibility <= 4.5
            elif amino_acid.code in ['CYS', 'SER']:
                return accessibility <= 6.5
            elif amino_acid.code in ['PRO', 'VAL']:
                return accessibility <= 7.0
            elif amino_acid.code in ['THR']:
                return accessibility <= 7.5
            elif amino_acid.code in ['ASN', 'ASP']:
                return accessibility <= 8.0
            elif amino_acid.code in ['ILE', 'LEU', 'MET']:
                return accessibility <= 9.0
            elif amino_acid.code in ['HIS', 'LYS', 'ARG']:
                return accessibility <= 10.0
            elif amino_acid.code in ['GLN', 'GLU']:
                return accessibility <= 11.0
            elif amino_acid.code in ['TYR', 'PHE']:
                return accessibility <= 12.0
            elif amino_acid.code in ['TRP']:
                return accessibility <= 15.0
            else:
                assert False
        else:
            # Retrieve the accessibility data
            # XXX: Using first feature. See Issue #80
            solvents = self._job.find_features(pos, 'SOLVENT_ACCESS')
            sa_feature = solvents[0] if solvents else None
            if sa_feature is None:
                return None

            if sa_feature.source == 'whatif':
                # If the accessibility is less then 25 square Angstrom (WhatIf
                # scale) the residue is buried
                return sa_feature.metadata['score'] <= 25.0
            elif sa_feature.metadata['source'] == 'reprof':
                # If the accessibility is less then 50 on the DAS scale the
                # residue is buried
                return sa_feature.metadata['score'] <= 50.0
            else:
                return None

    def _get_residue_function(self, pos):
        # XXX: This function takes the last function it finds. It loops through
        #      all terms, taking whatever the last one is.
        domains = self._job.find_features(pos, 'INTERPRO')

        function = 'unknown'
        if domains:
            # Check domain function from GO terms
            # Gather all direct GO annotations and GO-parents for this residue.
            go_annotations = []
            for domain in domains:
                go_annotations.extend(domain.metadata['go_terms'])
                for term in domain.metadata['go_terms']:
                    go_annotations.extend(term['interesting_parents'])

            for term in go_annotations:
                if 'activity' in term['name']:
                    function = 'activity'
                elif 'regulator' in term['name']:
                    function = 'regulator'
                elif 'inhibitor' in term['name']:
                    function = 'inhibitor'
                elif 'binding' in term['name']:
                    function = 'binding'
        return function

    def _get_touched_domains(self, pos):
        domains = []

        interpros = self._job.find_features(pos, 'INTERPRO')
        spatials = self._job.find_features(pos, 'SPATIAL')
        for spatial in spatials:
            pos_to = spatial.pos_to
            domains = filter(
                lambda f: pos_to >= f.pos_beg and pos_to <= f.pos_end, interpros
            )

        #_log.debug("Found {} unique contacted domains".format(len(domains)))

        result = []
        for td in domains:
            go_terms = td.metadata['go_terms']

            for gt in go_terms:
                if gt['interesting_parents']:
                    go_terms.extend(gt['interesting_parents'])

                category = 'unknown'
                if 'activity' in gt['name']:
                    category = 'activity'
                elif 'regulator' in gt['name']:
                    category = 'regulator'
                elif 'inhibitor' in gt['name']:
                    category = 'inhibitor'
                elif 'binding' in gt['name']:
                    category = 'binding'
                result.append(category)
        return list(set(result))


class MotifsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Motifs")

        pos = self._job.position

        # TODO: What does it mean when a SLIM has a wild_status of 4?
        # TODO: Why is the wild_status a string represenation of a number?
        slims = self._job.find_features(pos, 'SLIM')
        annotated_slims = ifilter(lambda f: f['wild_status'] in ['4'], slims)
        predicted_slims = ifilter(lambda f: f['wild_status'] in ['0', '1', '2', '3'], slims)

        if list(annotated_slims):
            section.add(FText('The following motifs are annotated at this position:'))
            for slim in slims:
                section.add(FText(slim['class']))
                url = "http://elm.eu.org/elms/" + slim['name']
                section.add(Link(slim['name'], url))
                if slim['mutant_status'] != slim['wild_status']:
                    section.add(FText('The motif is damaged by the mutation.'))
                else:
                    section.add(FText('The motif is not damaged by the mutation.'))

        if list(predicted_slims):
            section.add(FText('The following motifs are predicted at this position:'))
            for slim in predicted_slims:
                section.add(FText(slim['class']))
                url = "http://elm.eu.org/elms/" + slim['name']
                section.add(Link(slim['name'], url))
                if slim['mutant_status'] != slim['wild_status']:
                    section.add(FText('The motif is damaged by the mutation.'))
                else:
                    section.add(FText('The motif is not damaged by the mutation.'))

        return section


class ModificationsSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Modifications")

        pos = self._job.position

        # TODO: What does it mean when a SLIM has a wild_status of 4?
        # TODO: Why is the wild_status a string represenation of a number?
        ptms = self._job.find_features(pos, 'PTM')
        annotated_ptms = ifilter(lambda f: f['wild_status'] in ['4'], ptms)
        predicted_ptms = ifilter(lambda f: f['wild_status'] in ['0', '1', '2', '3'], ptms)

        for ptm in annotated_ptms:
            if ptm['name'] == 'N-glycosylation' or \
               ptm['name'] == 'O-glycosylation':
                section.add(Text('modifications', 'annotated_site', ptm['name']))
            else:
                section.add(Text('modifications', 'annotated_modified', ptm['description']))

            section.add(Text('modifications', 'annotated_important'))

            # TODO: What does a mutant_status of 0 mean?
            # TODO: Why is it a string representation of a number?
            if ptm['mutant_status'] == '0':
                section.add(Text('modifications', 'annotated_disturb'))
            else:
                section.add(Text('modifications', 'annotated_mightnot_disturb'))

        for ptm in predicted_ptms:
            section.add(Text('modifications', 'predicted_kmad', ptm['name']))

            if ptm['name'] == 'phosphorylation':
                if mut.code in ['SER', 'THR', 'TYR']:
                    section.add(Text('modifications', 'predicted_phosphorylated_also'))
                else:
                    section.add(Text('modifications', 'predicted_phosphorylated_disturb'))
            elif ptm['mutant_status'] == '0':
                section.add(Text('modifications', 'predicted_disturb'))
            else:
                section.add(Text('modifications', 'predicted_mightnot_disturb'))

        return section


class AminoAcidPropertiesSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Amino Acid Properties")

        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        solvents = self._job.find_features(pos, 'SOLVENT_ACCESS')
        solvent = solvents[0] if solvents else None

        if aa_differ(wld, mut):
            # Charge report
            if wld.charge != mut.charge:
                section.add(Text('aa_prop', 'charge_difference'))

                if solvent:
                    if self._is_buried(pos):
                        if mut.charge == Charge.NEUTRAL:
                            section.add(Text('aa_prop', 'charge_buried_mut_neutral'))
                        elif wld.charge == Charge.NEUTRAL:
                            section.add(Text('aa_prop', 'charge_buried_wld_neutral'))
                        else:
                            section.add(Text('aa_prop', 'charge_buried_other'))
                    else:
                        if mut.charge == Charge.NEUTRAL:
                            section.add(Text('aa_prop', 'charge_notburied_mut_neutral'))
                        elif wld.charge == Charge.NEUTRAL:
                            section.add(Text('aa_prop', 'charge_notburied_wld_neutral'))
                        else:
                            section.add(Text('aa_prop', 'charge_notburied_other'))

                        if solvent.source == 'reprof':
                            section.add(Text('aa_prop', 'reprof'))
                else:
                    if mut.charge == Charge.NEUTRAL:
                        section.add(Text('aa_prop', 'no_solvent_charge_mut_neutral'))
                    elif wld.charge == Charge.NEUTRAL:
                        section.add(Text('aa_prop', 'no_solvent_charge_wld_neutral'))
                    else:
                        section.add(Text('aa_prop', 'no_solvent_charge_other'))

            # Size report
            if wld.size != mut.size:
                section.add(Text('aa_prop', 'size_differs'))

                if solvent:
                    if mut.size > wld.size:
                        section.add(Text('aa_prop', 'size_mut_bigger'))
                        if self._residue_is_buried(pos):
                            section.add(Text('aa_prop', 'size_mut_bigger_buried'))
                        else:
                            section.add(Text('aa_prop', 'size_mut_bigger_notburied'))
                    else:
                        section.add(Text('aa_prop', 'size_mut_smaller'))
                        if self._residue_is_buried(pos):
                            section.add(Text('aa_prop', 'size_mut_smaller_buried'))
                        else:
                            section.add(Text('aa_prop', 'size_mut_smaller_notburied'))
                else:
                    if mut.size > wld.size:
                        section.add(Text('aa_prop', 'bumps'))
                    else:
                        section.add(Text('aa_prop', 'lose_interactions'))

            # hydrophobicity report
            if wld.hydrophobicity != mut.hydrophobicity and wld.letter != 'G':
                section.add(Text('aa_prop', 'hydrophobicity_differs'))
                if solvent:
                    if wld.hydrophobicity.value > mut.hydrophobicity.value:
                        if self._residue_is_buried(pos):
                            section.add(Text('aa_prop', 'hydro_buried_wld_more_hydrophobic'))
                        else:
                            section.add(Text('aa_prop', 'hydro_notburied_wld_more_hydrophobic'))
                    else:
                        if self._residue_is_buried(pos):
                            section.add(Text('aa_prop', 'hydro_buried_mut_more_hydrophobic'))

                    if solvent.source == 'reprof':
                        section.add(Text('aa_prop', 'reprof'))
                else:
                    if wld.hydrophobicity.value > mut.hydrophobicity.value:
                        section.add(Text('aa_prop', 'no_solvent_hydro_wld_more_hydrophobic'))
                    else:
                        section.add(Text('aa_prop', 'no_solvent_hydro_mut_more_hydrophobic'))
        else:
            section.add(Text('aa_prop', 'no_difference'))

        # Torsion angles
        # XXX: Using first feature. See Issue #80
        phis = self._job.find_features(pos, 'PHI')
        psis = self._job.find_features(pos, 'PSI')
        phi = phis[0] if phis else None
        psi = psis[0] if psis else None

        if not phi or not psi:
            if wld.code == 'GLY':
                section.add(Text('aa_prop', 'torsion_glycine'))
            elif wld.code == 'PRO':
                section.add(Text('aa_prop', 'torsion_proline'))
        else:
            phi_val = phi.metadata['score']
            psi_val = psi.metadata['score']
            if wld.code == 'GLY':
                is_regular_helix = (
                    (phi_val > -100 and phi_val < -40) and
                    (psi_val > -65 and psi_val < -40)
                )
                is_beta_sheet = (
                    (phi_val > -120 and phi_val < -60) and
                    (psi_val > 120 and psi_val < 170)
                )
                is_left_handed_helix = (
                    (phi_val > 40 and phi_val < 70) and
                    (psi_val > 10 and psi_val < 50)
                )
                if not is_regular_helix and \
                   not is_beta_sheet and \
                   not is_left_handed_helix:
                    section.add(Text('aa_prop', 'torsion_glycine'))
            elif wld.code == 'PRO':
                # TODO: What is this condition checking?
                if (((phi_val >= -55) and (phi_val <= 65)) and
                   (((psi_val >= -50) and (psi_val <= -40)) or
                    ((psi_val >= 130) and (psi_val <= 140)))):
                    section.add(Text('aa_prop', 'torsion_proline_within_range'))

        # Non-standard amino acids report
        # XXX: Using first feature. See Issue #80
        non_stds = self._job.find_features(pos, 'NON_STD')
        if non_stds and aa_differ(wld, mut):
            section.add(Text('aa_prop', 'non_standard', non_stds[0]['note']))

        return section

    # TODO: Duplicated from above! :(
    def _residue_is_buried(self, pos):
        # XXX: This funcion return None in some cases, which isn't very truthy.
        _log.debug("Checking if {} is buried".format(pos))

        amino_acid = self._job.get_residue(pos).amino_acid

        # XXX: Using first feature. See Issue #80
        paos = self._job.find_features(pos, 'PDB_ACCESS_CHAINONLY')
        pao_feature = paos[0] if paos else None

        if pao_feature:
            accessibility = pao_feature['score']

            if amino_acid.code in ['ALA', 'GLY']:
                return accessibility <= 4.5
            elif amino_acid.code in ['CYS', 'SER']:
                return accessibility <= 6.5
            elif amino_acid.code in ['PRO', 'VAL']:
                return accessibility <= 7.0
            elif amino_acid.code in ['THR']:
                return accessibility <= 7.5
            elif amino_acid.code in ['ASN', 'ASP']:
                return accessibility <= 8.0
            elif amino_acid.code in ['ILE', 'LEU', 'MET']:
                return accessibility <= 9.0
            elif amino_acid.code in ['HIS', 'LYS', 'ARG']:
                return accessibility <= 10.0
            elif amino_acid.code in ['GLN', 'GLU']:
                return accessibility <= 11.0
            elif amino_acid.code in ['TYR', 'PHE']:
                return accessibility <= 12.0
            elif amino_acid.code in ['TRP']:
                return accessibility <= 15.0
            else:
                assert False
        else:
            # Retrieve the accessibility data
            # XXX: Using first feature. See Issue #80
            solvents = self._job.find_features(pos, 'SOLVENT_ACCESS')
            sa_feature = solvents[0] if solvents else None
            if sa_feature is None:
                return None

            if sa_feature.source == 'whatif':
                # If the accessibility is less then 25 square Angstrom (WhatIf
                # scale) the residue is buried
                return sa_feature.metadata['score'] <= 25.0
            elif sa_feature.metadata['source'] == 'reprof':
                # If the accessibility is less then 50 on the DAS scale the
                # residue is buried
                return sa_feature.metadata['score'] <= 50.0
            else:
                return None


class ImagesSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Images")

        images = self._job.get_images()

        if images:
            p1 = Paragraph()
            p1.add(Image(images['overview.png']))
            p1.add(Text('images', 'overview'))
            p2 = Paragraph()
            p2.add(Image(images['grey.png']))
            p2.add(Text('images', 'grey'))
            p3 = Paragraph()
            p3.add(Image(images['zoom.png']))
            p3.add(Text('images', 'zoom'))
            p4 = Paragraph()
            p4.add(Image(images['zoom2.png']))
            p4.add(Text('images', 'zoom2'))
            p5 = Paragraph()
            p5.add(Image(images['zoom3.png']))
            p5.add(Text('images', 'zoom3'))
            section.add(p1)
            section.add(p2)
            section.add(p3)
            section.add(p4)
            section.add(p5)

        return section


class MoviesSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Movies")

        movies = self._job.get_movies()

        if movies:
            p1 = Paragraph()
            p1.add(Image(movies['turning.gif']))
            p1.add(Text('movies', 'turning'))
            p2 = Paragraph()
            p2.add(Image(movies['morphing.gif']))
            p2.add(Text('movies', 'morphing'))
            section.add(p1)
            section.add(p2)

        return section


class CitationSectionFactory(SectionFactory):
    def __init__(self, job):
        super(self.__class__, self).__init__(job)

    def make_section(self):
        section = Section("Citation")

        section.add(FText("Please use the following citation when " + \
                          "referencing the results in your report:"))
        section.add(FText("Protein structure analysis of mutations " + \
                          "causing inheritable diseases. An " + \
                          "e-Science approach with life scientist " + \
                          "friendly interfaces."))
        section.add(FText("BMC Bioinformatics. 2010 Nov 8;11(1):548. DOI:"))
        section.add(Link("10.1186/1471-2105-11-548.",
                         "http://dx.doi.org/10.1186/1471-2105-11-548"))
        section.add(FText("PubMed:"))
        section.add(Link("21059217.",
                         "http://www.ncbi.nlm.nih.gov/pubmed/21059217"))

        return section
