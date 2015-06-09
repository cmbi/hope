Feature: Report for P15428
  Reports for the sequence P15428

  Background: Setup
    Given the uniprot id 'P15428'

  Scenario: Mutation A140P
    Given the mutation 'A140P'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2GDZ. More
      information about your protein of interest can be found in UniProt entry:
      PGDH_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a proline at
      position 140. The figure below shows the schematic structures of the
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
      In the 3D-structure can be seen that the wild-type residue is located in
      an α-helix.  Proline disrupts an α-helix when not located at one of the
      first 3 positions of that helix. In case of the mutation at hand, the
      helix will be disturbed and this can have severe effects on the structure
      of the protein.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Glucose/ribitol
      Dehydrogenase ( IPR002347 ).  This residue is part of an interpro domain
      named Short-Chain Dehydrogenase/reductase Sdr ( IPR002198 ).  This domain
      is annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Oxidoreductase Activity ( GO:0016491 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Catalytic
      Activity ( GO:0003824 ) This residue is part of an interpro domain named
      Nad(p)-Binding Domain ( IPR016040 ).  This residue is part of an interpro
      domain named Short-Chain Dehydrogenase/reductase, Conserved Site (
      IPR020904 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity ( GO:0016491
      ) More broadly speaking, these GO annotations indicate the domain has a
      function in: Catalytic Activity ( GO:0003824 ) The mutated residue is
      located in a domain that is important for the activity of the protein and
      in contact with residues in another domain. It is possible that this
      interaction is important for the correct function of the protein. The
      mutation can affect this interaction and as such affect protein function.
      The mutated residue is located in a domain that is important for the
      activity of the protein and in contact with another domain that is also
      important for the activity. The interaction between these domains could
      be disturbed by the mutation, which might affect the function of the
      protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Cranioosteoarthropathy (COA) [MIM:259100] . See the ExPASy
      site about this variant: VAR_046209 . The variant is annotated with
      severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is bigger than the wild-type residue.  The wild-type residue was buried
      in the core of the protein. The mutant residue is bigger and probably
      will not fit.
      """

  Scenario: Mutation Y217C
    Given the mutation 'Y217C'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2GDZ. More
      information about your protein of interest can be found in UniProt entry:
      PGDH_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tyrosine into a cysteine at
      position 217. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The mutant
      residue is more hydrophobic than the wild-type residue.  The report will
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
    And the section 'Structure' is not included
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Nad(p)-Binding Domain (
      IPR016040 ).  The mutated residue is located on the surface of a domain
      with unknown function. The residue was not found to be in contact with
      other domains of which the function is known within the used structure.
      However, contact with other molecules or domains is still possible and
      might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: None .  See the ExPASy site about this variant: VAR_006972 .
      The variant is annotated with severity: POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs.
      """
