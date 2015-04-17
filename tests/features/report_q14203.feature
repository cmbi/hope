Feature: Report for Q14203
  Reports for the sequence Q14203

  Background: Setup
    Given the uniprot id 'Q14203'

  @wip
  Scenario: Mutation G71A
    Given the mutation 'G71A'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB-file 1TXQ . Annotations about this
      protein were obtained from Uniprot-entry DCTN1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a alanine at
      position 71. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "CAP-Gly". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function. The
      wild-type residue is a glycine, the most flexible of all residues. This
      flexibility might be necessary for the protein's function. Mutation of
      this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein. The mutant and
      wild-type residue are not very similar. Based on this conservation
      information this mutation is probably damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Perry syndrome (PERRYS) [MIM:168605] See the ExPASy site
      about this variant: VAR_063867 . The variant is annotated with severity:
      DISEASE. The mutation is located in a region with known splice
      variants, described as: In isoform p135..
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit. The torsion angles for this residue are unusual. Only glycine is
      flexible enough to make these torsion angles, mutation into another
      residue will force the local backbone into an incorrect conformation and
      will disturb the local structure.
      """
