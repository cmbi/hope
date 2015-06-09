Feature: Report for Q92915
  Reports for the sequence Q92915

  Background: Setup
    Given the uniprot id 'Q92915'

  Scenario: Mutation F145S
    Given the mutation 'F145S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1Q1U. More information
      about your protein of interest can be found in UniProt entry:
      FGF14_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a phenylalanine into a serine at
      position 145. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue is more hydrophobic than the mutant residue. The report will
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
      its preferred secondary structure, a β-strand. The mutant residue prefers
      to be in another secondary structure, therefore the local conformation
      will be slightly destabilized.
      """
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein. The mutant and
      wild-type residue are not very similar. Based on this conservation
      information this mutation is probably damaging to the protein. Your
      mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Cytokine, Il-1-Like (
      IPR008996 ).  This residue is part of an interpro domain named Fibroblast
      Growth Factor Family ( IPR002209 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Growth
      Factor Activity ( GO:0008083 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Protein Binding (
      GO:0005515 ) This residue is part of an interpro domain named Fibroblast
      Growth Factor 14 ( IPR028284 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Growth
      Factor Activity ( GO:0008083 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Protein Binding (
      GO:0005515 ) This residue is part of an interpro domain named Il-1
      Family/fgf Family ( IPR028142 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Receptor
      Binding ( GO:0005102 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Protein Binding ( GO:0005515 ) The
      mutated residue is located in a domain that is important for binding of
      other molecules. The mutated residue is in contact with residues in
      another domain. It is possible that the mutation disturbs these contacts.
      The mutated residue is located in a domain that is important for binding
      of other molecules and in contact with residues in a domain that is also
      important for binding. The mutation might disturb the interaction between
      these two domains and as such affect the function of the protein.  The
      mutated residue is located in a domain that is important for binding of
      other molecules and in contact with residues in a domain that is
      important for the activity of the protein. The mutation might affect this
      interaction and thereby disturb signal transfer from binding domain to
      the activity domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Spinocerebellar ataxia 27 (SCA27) [MIM:609307] .  See the
      ExPASy site about this variant: VAR_022736 .  The variant is annotated
      with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein. The hydrophobicity of the wild-type and
      mutant residue differs. The mutation will cause loss of hydrophobic
      interactions in the core of the protein.
      """
