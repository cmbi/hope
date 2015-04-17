Feature: Report for Q13351
  Reports for the sequence Q13351

  Background: Setup
    Given the uniprot id 'Q13351'

  @wip
  Scenario: Mutation E325K
    Given the mutation 'E315K'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2WBS. More information
      about your protein of interest can be found in UniProt entry: KLF1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a methionine at
      position 2303. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was negatively charged, the mutant residue is positively charged.
      The report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always.  In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The mutated residue is not in contact with a metal, however, one of the
      neighbouring residues does make a metal-contact that might be affected by
      the mutation in its vicinity. The residue has DNA interactions or is
      located in a DNA binding region. The differences in properties between
      wild-type and mutant residue can easily cause loss of these interactions
      or disturb the domain which will affect the function of the protein. The
      3D-structure of this protein shows that this residue is interacting with
      DNA. The wildtype residue forms a hydrogen bond with the Alanine on
      position 321. The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogenbond as the original wild-type residue did. The wildtype
      residue forms a hydrogen bond with the Arginine on position 322. The size
      difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The wildtype residue forms a salt
      bridge with the Arginine on position 328. The wildtype residue forms a
      salt bridge with the Lysine on position 307. The wildtype residue forms a
      salt bridge with the Arginine on position 322. The difference in charge
      will disturb the ionic interaction made by the original, wild-type
      residue.
      """
    And the section 'Structure' should contain:
      """
      The differences in amino acid properties disturb a Zinc-finger domain.
      These type of domains are known to bind DNA which might be disturbed by
      this mutation.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype amino acid is not conserved, other residue types including
      the mutant residue have been observed here. This means that the mutation
      might occur without damaging the protein. Although, in this case you have
      already established that the mutation can cause a disease.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named C-Type Lectin-Like (
      IPR016186 ). This residue is part of an interpro domain named C-Type
      Lectin Fold ( IPR016187 ). This residue is part of an interpro domain
      named C-Type Lectin, Conserved Site ( IPR018378 ). This residue is part
      of an interpro domain named C-Type Lectin ( IPR001304 ).

      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Congenital dyserythropoietic anemia type 4 (CDA4)
      [MIM:613673]. See the ExPASy site about this variant: VAR_064901 . The
      variant is annotated with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is reversed by this
      mutation, this can cause repulsion between residues in the protein core.
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein. The mutant residue is bigger and
      probably will not fit.
      """
