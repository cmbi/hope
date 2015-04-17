Feature: Report for P31040
  Reports for the sequence P31040

  Background: Setup
    Given the uniprot id 'P31040'

  @wip
  Scenario: Mutation R589W
    Given the mutation 'R589W'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZOY. More information
      about your protein of interest can be found in Uniprot entry: DHSA_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a serine at
      position 56. The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Aspartic acid on
      position 602. The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogenbond as the original wild-type residue did. The difference
      in hydrophobicity will affect hydrogenbond formation. The wildtype
      residue forms a hydrogen bond with the Aspartic acid on position 131. The
      size difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The difference in hydrophobicity will
      affect hydrogenbond formation. The wildtype residue forms a hydrogen bond
      with the Glutamic acid on position 587. The size difference between
      wild-type and mutant residue makes that the new residue is not in the
      correct position to make the same hydrogenbond as the original wild-type
      residue did. The difference in hydrophobicity will affect hydrogenbond
      formation. The wildtype residue forms a salt bridge with the Aspartic
      acid on position 602. The wildtype residue forms a salt bridge with the
      Glutamic acid on position 603. The wildtype residue forms a salt bridge
      with the Aspartic acid on position 131. The wildtype residue forms a salt
      bridge with the Glutamic acid on position 587. The difference in charge
      will disturb the ionic interaction made by the original, wild-type
      residue.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. The residue is 100%
      conserved. This indicates that the residue has an important function and
      therefore mutation of this residue can be damaging to the protein. Your
      mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "Succinate
      dehydrogenase, flavoprotein subunit" ( IPR011281 ). This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: oxidoreductase activity, acting on the CH-CH group of donors (
      GO:0016627 ). flavin adenine dinucleotide binding ( GO:0050660 ). More
      broadly speaking, these GO annotations indicate the domain has a function
      in ion binding ( GO:0043167 ). oxidoreductase activity ( GO:0016491 ).
      nucleotide binding ( GO:0000166 ). cofactor binding ( GO:0048037 ). This
      residue is part of an interpro domain named "Succinate
      dehydrogenase/fumarate reductase, flavoprotein subunit" ( IPR014006 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: oxidoreductase activity, acting on the CH-CH group
      of donors ( GO:0016627 ). flavin adenine dinucleotide binding (
      GO:0050660 ). More broadly speaking, these GO annotations indicate the
      domain has a function in ion binding ( GO:0043167 ). oxidoreductase
      activity ( GO:0016491 ). nucleotide binding ( GO:0000166 ). cofactor
      binding ( GO:0048037 ). This residue is part of an interpro domain named
      "Fumarate reductase/succinate dehydrogenase flavoprotein-like,
      C-terminal" ( IPR015939 ). This domain is annotated with the following
      Gene-Ontology (GO) terms to indicate its function: oxidoreductase
      activity ( GO:0016491 ). More broadly speaking, these GO annotations
      indicate the domain has a function in catalytic activity ( GO:0003824 ).
      The mutated residue is located in a domain that is important for the main
      activity of the protein. The differences between the wild-type and mutant
      residue can disturb the core structure of this important domain and
      thereby affect the catalytic activity.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Paragangliomas type 5 (PGL5) [MIM:614165]. See the ExPASy
      site about this variant: VAR_065975 . The variant is annotated with
      severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation. The wild-type and mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein. The mutant residue is bigger and
      probably will not fit. The hydrophobicity of the wild-type and mutant
      residue differs. The mutation will cause loss of hydrogenbonds in the
      core of the protein and as a result disturb correct folding.
      """

  @wip
  Scenario: Mutation F33V
    Given the mutation 'F33V'
    When the report is created
    Then the section 'Method' should contain:
      """
      There is no structural information known for this protein. No solved
      3D-structure or modelling template was found.
      """
    And the section 'Amino Acids' is not included
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within the transit peptide. This peptide forms a
      special signal that is required to find the correct location of the
      protein. The location for this protein is annotated as "Mitochondrion". A
      mutation in this peptide might change the recognition signal and affect
      the correct localization of the protein.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_049214 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein (or protein-complex). (Note: a
      DAS-server was used to predict whether this residue is buried or not)
      """

  @wip
  Scenario: Mutation D38V
    Given the mutation 'D38V'
    When the report is created
    Then the section 'Method' should contain:
      """
      No protein structure or template could be found.
      """
    And the section 'Amino Acids' is not included
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within the transit peptide. This peptide forms a
      special signal that is required to find the correct location of the
      protein. The location for this protein is annotated as "Mitochondrion". A
      mutation in this peptide might change the recognition signal and affect
      the correct localization of the protein.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_049215 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue (either in the protein
      or in the protein-complex) is lost by this mutation. (Note: a DAS-server
      was used to predict whether this residue is buried or not) The wild-type
      and mutant amino acids differ in size. The mutant residue is smaller than
      the wild-type residue. The mutation will cause an empty space in the core
      of the protein (or protein-complex). (Note: a DAS-server was used to
      predict whether this residue is buried or not) The hydrophobicity of the
      wild-type and mutant residue differs. The mutation will cause loss of
      hydrogenbonds in the core of the protein (or protein-complex) and as a
      result disturb correct folding. (Note: a DAS-server was used to predict
      whether this residue is buried or not).
      """

  @wip
  Scenario: Mutation E240Q
    Given the mutation 'E240Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZOY. More information
      about your protein of interest can be found in Uniprot entry: DHSA_HUMAN.
      """
    And the section 'Amino Acids' is not included
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Tryptophan on
      position 558.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_049216 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules.
      """

  @wip
  Scenario: Mutation V657I
    Given the mutation 'V657I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZOY. More information
      about your protein of interest can be found in Uniprot entry: DHSA_HUMAN.
      """
    And the section 'Amino Acids' is not included
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Tryptophan on
      position 558.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue is among the observed residue types at this position in other,
      homologous sequences. This sometimes suggests that this variant is not
      damaging for the protein's structure and function, but in this case you
      have already established that the mutation is deleterious.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: undefined effect. See the ExPASy site about this variant:
      VAR_049217 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger, this might lead to bumps.
      """
