Feature: Report for Q9HD40
  Reports for the sequence Q9HD40

  Background: Setup
    Given the uniprot id 'Q9HD40'

  @wip
  Scenario: Mutation A239T
    Given the mutation 'A239T'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB 3HL2 . Annotations about this
      protein were obtained from UniProt entry SPCS_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a threonine at
      position 239. The figure below shows the schematic structures of the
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
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue is located in
      an alpha-helix. The mutation converts the wild-type residue in a residue
      that does not prefer alpha-helices as secondary structure.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Your mutant residue is among
      the other residue types that have been observed at this position in
      homologous sequences. This means that this mutation can occur at this
      position and is probably not damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      The mutation is located in a region with known splice variants, described
      as: In isoform 2. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein (or protein-complex). The mutant
      residue is bigger and probably will not fit. The hydrophobicity of the
      wild-type and new mutant residue differs. The mutation will cause loss of
      hydrophobic interactions in the core of the protein (or protein-complex).
      """

  @wip
  Scenario: Mutation Y334C
    Given the mutation 'Y334C'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB 3HL2 . Annotations about this
      protein were obtained from UniProt entry SPCS_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a threonine at
      position 334. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The mutant
      residue is more hjydrophobic than the wild-type residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Asparagine on
      position 285. The size difference between wild-type and new mutant
      residue makes that the new residue is not in the correct position to make
      the same hydrogenbond as the original wild-type residue did. The
      difference in hydrophobicity will affect hydrogenbond formation.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Neither your mutant residue
      nor another residue type with similar properties was not observed at this
      position in other homologous sequences. The mutation might be damaging to
      the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Pontocerebellar hypoplasia type 2D (PCH2D) [MIM:613811] .
      See the ExPASy site about this variant: VAR_065586 . The variant is
      annotated with severity: "DISEASE".The mutation is located in a region
      with known splice variants, described as: In isoform 2. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. The mutation will cause an
      empty space in the core of the protein. The hydrophobicity of the
      wild-type and new mutant residue differs. The mutation will cause loss of
      hydrogenbonds in the core of the protein and as a result disturb correct
      folding.
      """
