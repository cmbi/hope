Feature: Report for P52788
  Reports for the sequence P52788

  Background: Setup
    Given the uniprot id 'P52788'

  Scenario: Mutation G56S
    Given the mutation 'G56S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3C6K. More information
      about your protein of interest can be found in UniProt entry: SPSY_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a serine at position
      56.  The figure below shows the schematic structures of the original
      (left) and the mutant (right) amino acid. The backbone, which is the same
      for each amino acid, is colored red. The side chain, unique for each
      amino acid, is colored black.  Each amino acid has its own specific size,
      charge, and hydrophobicity-value. The original wild-type residue and
      newly introduced mutant residue often differ in these properties.  The
      mutant residue is bigger than the wild-type residue.  The report will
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
      The wild-type residue is a glycine, the most flexible of all residues.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Spermine Synthase,
      Animal ( IPR015576 ).  This domain is annotated with the following
      Gene-Ontology (GO) terms to indicate its function: Spermine Synthase
      Activity ( GO:0016768 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Transferase Activity ( GO:0016740
      ) The mutated residue is located in a domain that is important for the
      main activity of the protein. The differences between the wild-type and
      mutant residue can disturb the core structure of this important domain
      and thereby affect the catalytic activity.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is bigger than the wild-type residue.  The wild-type residue was buried
      in the core of the protein. The mutant residue is bigger and probably
      will not fit.  The torsion angles for this residue are unusual. Only
      glycine is flexible enough to make these torsion angles, mutation into
      another residue will force the local backbone into an incorrect
      conformation and will disturb the local structure.
      """

  Scenario: Mutation V132G
    Given the mutation 'V132G'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3C6K. More information
      about your protein of interest can be found in UniProt entry: SPSY_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a glycine at position
      132.  The figure below shows the schematic structures of the original
      (left) and the mutant (right) amino acid. The backbone, which is the same
      for each amino acid, is colored red. The side chain, unique for each
      amino acid, is colored black.  Each amino acid has its own specific size,
      charge, and hydrophobicity-value. The original wild-type residue and
      newly introduced mutant residue often differ in these properties.  The
      mutant residue is smaller than the wild-type residue.  The wild-type
      residue is more hydrophobic than the mutant residue.  The report will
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
      The mutation is located within a domain, annotated in UniProt as: PABS .
      The mutation introduces an amino acid with different properties, which
      can disturb this domain and abolish its function.  The mutation
      introduces a glycine at this position. Glycines are very flexible and can
      disturb the required rigidity of the protein at this position.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named
      S-Adenosyl-L-Methionine-Dependent Methyltransferase ( IPR029063 ).  This
      residue is part of an interpro domain named Polyamine Biosynthesis Domain
      ( IPR030374 ).  This residue is part of an interpro domain named Spermine
      Synthase, Animal ( IPR015576 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Spermine
      Synthase Activity ( GO:0016768 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Transferase Activity (
      GO:0016740 ) The mutated residue is located in a domain that is important
      for the activity of the protein and in contact with residues in another
      domain. It is possible that this interaction is important for the correct
      function of the protein. The mutation can affect this interaction and as
      such affect protein function.  The mutated residue is located in a domain
      that is important for the activity of the protein and in contact with
      another domain that is also important for the activity. The interaction
      between these domains could be disturbed by the mutation, which might
      affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is smaller than the wild-type residue.  The mutation will cause an empty
      space in the core of the protein.  The hydrophobicity of the wild-type
      and mutant residue differs.  The mutation will cause loss of hydrophobic
      interactions in the core of the protein.
      """
