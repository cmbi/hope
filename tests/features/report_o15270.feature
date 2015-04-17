Feature: Report for O15270
  Reports for the sequence O15270

  Background: Setup
    Given the uniprot id 'O15270'

  @wip
  Scenario: Mutation G382V
    Given the mutation 'G382V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2W8J. More information
      about your protein of interest can be found in UniProt entry:
      SPTC2_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a valine at
      position 382. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The mutant
      residue is more hydrophobic than the wild-type residue.  The report will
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
      The wild-type residue is a glycine, the most flexible of all residues.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was conserved here, although other residues have
      been found at this position too. The mutant residue was not among them,
      but residues with similar properties were observed at this position. This
      means that the mutation could possibly occur without damaging the
      protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Neuropathy, hereditary sensory and autonomic, 1C (HSAN1C)
      [MIM:613640] . See the ExPASy site about this variant: VAR_064799 . The
      variant is annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """

  @wip
  Scenario: Mutation V359M
    Given the mutation 'V359M'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database,  and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2W8J. More information
      about your protein of interest can be found in UniProt entry:
      SPTC2_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a methionine at
      position 359. The figure below shows the schematic structures of the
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
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue was not among the residue types observed at this position in
      other, homologous sequences which might indicate that the mutation is
      possibly damaging to the protein. Your mutant residue is located near a
      highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Aminotransferase, Class
      I/classii ( IPR004839 ).  This domain is annotated with the following
      Gene-Ontology (GO) terms to indicate its function: Pyridoxal Phosphate
      Binding ( GO:0030170 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Cofactor Binding ( GO:0048037 )
      Binding ( GO:0005488 ) Ion Binding ( GO:0043167 ) This residue is part of
      an interpro domain named Pyridoxal Phosphate-Dependent Transferase (
      IPR015424 ).  This residue is part of an interpro domain named Pyridoxal
      Phosphate-Dependent Transferase, Major Region, Subdomain 1 ( IPR015421 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Pyridoxal Phosphate Binding ( GO:0030170 )
      Catalytic Activity ( GO:0003824 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Cofactor Binding (
      GO:0048037 ) Binding ( GO:0005488 ) Ion Binding ( GO:0043167 )
      Molecular_function ( GO:0003674 ) The mutated residue is located in a
      domain that is important for binding of other molecules. The mutated
      residue is in contact with residues in another domain. It is possible
      that the mutation disturbs these contacts.  The mutated residue is
      located in a domain that is important for binding of other molecules and
      in contact with residues in a domain that is also important for binding.
      The mutation might disturb the interaction between these two domains and
      as such affect the function of the protein.  The mutated residue is
      located in a domain that is important for binding of other molecules and
      in contact with residues in a domain that is important for the activity
      of the protein. The mutation might affect this interaction and thereby
      disturb signal transfer from binding domain to the activity domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Neuropathy, hereditary sensory and autonomic, 1C (HSAN1C)
      [MIM:613640] . See the ExPASy site about this variant: VAR_064798 . The
      variant is annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit.
      """

  @wip
  Scenario: Mutation I504F
    Given the mutation 'I504F'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2W8J. More information
      about your protein of interest can be found in UniProt entry:
      SPTC2_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a isoleucine into a phenylalanine
      at position 504. The figure below shows the schematic structures of the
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
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wildtype residue was not conserved, another residue type occurs more
      often at this position. The mutant residue was not found at this position
      which indicates that the mutation could be damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Neuropathy, hereditary sensory and autonomic, 1C (HSAN1C)
      [MIM:613640] . See the ExPASy site about this variant: VAR_064800 . The
      variant is annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The residue is located on
      the surface of the protein, mutation of this residue can disturb
      interactions with other molecules or other parts of the protein.
      """
