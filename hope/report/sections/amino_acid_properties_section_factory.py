import logging

from hope.report.elements import *
from hope.domain.models import aa_differ, Charge


_log = logging.getLogger(__name__)


class AminoAcidPropertiesSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Amino Acid Properties")
        section = self._process_solvent_access(section)
        section = self._process_torsion_angles(section)
        return section

    def _process_solvent_access(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        if aa_differ(wld, mut):
            # XXX: Using first feature. See Issue #80
            solvents = self._job.find_features(pos, 'SOLVENT_ACCESS')
            solvent = solvents[0] if solvents else None

            # Charge report
            if wld.charge != mut.charge:
                p = Paragraph()
                p.add(Text('aa_prop', 'charge_difference'))

                if solvent:
                    if self._residue_is_buried(pos):
                        if mut.charge == Charge.NEUTRAL:
                            p.add(Text('aa_prop', 'charge_buried_mut_neutral'))
                        elif wld.charge == Charge.NEUTRAL:
                            p.add(Text('aa_prop', 'charge_buried_wld_neutral'))
                        else:
                            p.add(Text('aa_prop', 'charge_buried_other'))
                    else:
                        if mut.charge == Charge.NEUTRAL:
                            p.add(Text('aa_prop', 'charge_notburied_mut_neutral'))
                        elif wld.charge == Charge.NEUTRAL:
                            p.add(Text('aa_prop', 'charge_notburied_wld_neutral'))
                        else:
                            p.add(Text('aa_prop', 'charge_notburied_other'))

                        if solvent.source == 'reprof':
                            p.add(Text('aa_prop', 'reprof'))
                else:
                    if mut.charge == Charge.NEUTRAL:
                        p.add(Text('aa_prop', 'no_solvent_charge_mut_neutral'))
                    elif wld.charge == Charge.NEUTRAL:
                        p.add(Text('aa_prop', 'no_solvent_charge_wld_neutral'))
                    else:
                        p.add(Text('aa_prop', 'no_solvent_charge_other'))
                section.add(p)

            # Size report
            if wld.size != mut.size:
                p = Paragraph()
                p.add(Text('aa_prop', 'size_differs'))

                if solvent:
                    if mut.size > wld.size:
                        p.add(Text('aa_prop', 'size_mut_bigger'))
                        if self._residue_is_buried(pos):
                            p.add(Text('aa_prop', 'size_mut_bigger_buried'))
                        else:
                            p.add(Text('aa_prop', 'size_mut_bigger_notburied'))
                    else:
                        p.add(Text('aa_prop', 'size_mut_smaller'))
                        if self._residue_is_buried(pos):
                            p.add(Text('aa_prop', 'size_mut_smaller_buried'))
                        else:
                            p.add(Text('aa_prop', 'size_mut_smaller_notburied'))
                else:
                    if mut.size > wld.size:
                        p.add(Text('aa_prop', 'bumps'))
                    else:
                        p.add(Text('aa_prop', 'lose_interactions'))
                section.add(p)

            # hydrophobicity report
            if wld.hydrophobicity != mut.hydrophobicity and wld.letter != 'G':
                p = Paragraph()
                p.add(Text('aa_prop', 'hydrophobicity_differs'))
                if solvent:
                    if wld.hydrophobicity.value > mut.hydrophobicity.value:
                        if self._residue_is_buried(pos):
                            p.add(Text('aa_prop', 'hydro_buried_wld_more_hydrophobic'))
                        else:
                            p.add(Text('aa_prop', 'hydro_notburied_wld_more_hydrophobic'))
                    else:
                        if self._residue_is_buried(pos):
                            p.add(Text('aa_prop', 'hydro_buried_mut_more_hydrophobic'))

                    if solvent.source == 'reprof':
                        p.add(Text('aa_prop', 'reprof'))
                else:
                    if wld.hydrophobicity.value > mut.hydrophobicity.value:
                        p.add(Text('aa_prop', 'no_solvent_hydro_wld_more_hydrophobic'))
                    else:
                        p.add(Text('aa_prop', 'no_solvent_hydro_mut_more_hydrophobic'))
                section.add(p)
        else:
            p = Paragraph()
            p.add(Text('aa_prop', 'no_difference'))
            section.add(p)
        return section

    def _process_torsion_angles(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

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
            accessibility = pao_feature.metadata['score']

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
            elif sa_feature.source == 'reprof':
                # If the accessibility is less then 50 on the DAS scale the
                # residue is buried
                return sa_feature.metadata['score'] <= 50.0
            else:
                return None
