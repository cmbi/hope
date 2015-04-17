Feature: Report for Q15746
  Reports for the sequence Q15746

  Background: Setup
    Given the uniprot id 'Q15746'

  @wip
  Scenario: Mutation A1754T
    Given the mutation 'A1754T'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2X0G . More
      information about your protein of interest can be found in UniProt entry
      MYLK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a threonine at
      position 1754. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was more hydrophobic than the mutant residue. The report will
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
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant. The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions. The mutation introduces a less hydrophobic residue.
      Sometimes, hydrophobicity is important for multimerisation and therefore
      this mutation could affect the multimer contacts.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in UniProt
      as a special region: "Calmodulin-binding". The differences in amino acid
      properties can disturb this region and disturb its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue occurs often at this position. The mutant residue
      was not found at this position, although a residue with similar
      properties was observed here. This means that the mutation could occur
      without damaging the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      The mutation is located in a region with known splice variants, described
      as: In isoform 6..
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The residue is located on
      the surface of the protein, mutation of this residue can disturb
      interactions with other molecules or other parts of the protein. The
      hydrophobicity of the wild-type and new mutant residue differs. The
      mutation might cause loss of hydrophobic interactions with other
      molecules on the surface of the protein.
      """

  @wip
  Scenario: Mutation S1759P
    Given the mutation 'S1759P'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2X0G . More
      information about your protein of interest can be found in UniProt entry
      MYLK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a threonine at
      position 1754. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was more hydrophobic than the mutant residue. The report will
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
      The size difference between wild-type and new mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in UniProt
      as a special region: "Calmodulin-binding". The differences in amino acid
      properties can disturb this region and disturb its function. In the
      3D-structure can be seen that the wild-type residue is located in an
      α-helix. Proline disrupts an α-helix when not located at one of the first
      two positions. In case of the mutation at hand, the helix will be
      disturbed and this can have severe effects on the structure of the
      protein.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was not very conserved but the mutated residue was
      not observed at this position. This indicates that the mutation can be
      damaging for the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' should contain:
      """
      The original wild-type residue is annotated in UniProt as being modified
      into a "Phosphoserine". This modification can be important for protein
      function, mutation into another residue type might disturb the
      modification and consequently the function of the residue.
      """
    And the section 'Variants' should contain:
      """
      The mutation is located in a region with known splice variants, described
      as: In isoform 6..
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The residue is located on
      the surface of the protein, mutation of this residue can disturb
      interactions with other molecules or other parts of the protein. The
      hydrophobicity of the wild-type and new mutant residue differs.
      """

  @wip
  Scenario: Mutation A1527V
    Given the mutation 'A1527V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2X0G . More
      information about your protein of interest can be found in UniProt entry
      MYLK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a valine at
      position 1527. The figure below shows the schematic structures of the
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
      The mutation is located within a domain, annotated in UniProt as:
      "Protein kinase". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_040858 . The variant is annotated with severity: POLYMORPHISM. The
      mutation is located in a region with known splice variants, described as:
      In isoform 6., In isoform 4. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger, this might lead to bumps.
      """
