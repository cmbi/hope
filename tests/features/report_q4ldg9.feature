Feature: Report for Q4LDG9
  Reports for the sequence Q4LDG9

  Background: Setup
    Given the uniprot id 'Q4LDG9'

  @wip
  Scenario: Mutation N150S
    Given the mutation 'N150S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1DS9 . More
      information about your protein of interest can be found in Uniprot entry
      DNAL1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a asparaginine into a serine at
      position 150. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Leucine on position
      152. The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogenbond formation. The wildtype residue
      forms a hydrogen bond with the Glutamic acid on position 153. The size
      difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The difference in hydrophobicity will
      affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "LRRCT". The mutation introduces an amino acid with Variants
      This mutation matches a previously described variant, with the following
      description: Primary ciliary dyskinesia type 16 (CILD16) [MIM:614017]
      See the ExPASy site about this variant: VAR_065739 . The variant is
      annotated with severity : DISEASE.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue is very conserved here. The mutant residue was not
      observed. This indicates that the mutation is likely to be damaging.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein. The hydrophobicity of the wild-type and
      mutant residue differs. The mutation will cause loss of hydrogenbonds in
      the core of the protein and as a result disturb correct folding.
      """
