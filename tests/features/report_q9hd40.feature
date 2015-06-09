Feature: Report for Q9HD40
  Reports for the sequence Q9HD40

  Background: Setup
    Given the uniprot id 'Q9HD40'

  Scenario: Mutation A239T
    Given the mutation 'A239T'
    When the report is created
    Then the section 'Method' should contain:
      """
       The 3D-structure of your protein of interest is known. Information from
       this 3D-structure will be obtained using WHAT IF Web services, the
       UniProt database and a series of DAS-servers. The structural information
       was obtained from the analysis of PDB: 3HL2. Annotations about this
       protein were obtained from UniProt entry SPCS_HUMAN. See the method page
       for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a threonine at
      position 239.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The wild-type
      residue is more hydrophobic than the mutant residue.  The report will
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
      an α-helix.  The mutation converts the wild-type residue in a residue
      that does not prefer α-helices as secondary structure.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position.  Another residue
      type was observed more often at this position in other homologous
      sequences. This means that other homologous proteins exist with that
      other residue type than with the wild-type residue in your protein
      sequence.  The other residue type is not similar to your mutant residue.
      Therefore, the mutation is possibly damaging.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Soluble Liver
      Antigen/liver Pancreas Antigen ( IPR008829 ).  This domain is annotated
      with the following Gene-Ontology (GO) terms to indicate its function:
      Transferase Activity ( GO:0016740 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Catalytic Activity (
      GO:0003824 ) This residue is part of an interpro domain named Pyridoxal
      Phosphate-Dependent Transferase ( IPR015424 ).  This residue is part of
      an interpro domain named O-Phosphoseryl-Trna(sec) Selenium Transferase (
      IPR019872 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Transferase Activity, Transferring
      Selenium-Containing Groups ( GO:0016785 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Transferase Activity (
      GO:0016740 ) This residue is part of an interpro domain named Pyridoxal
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
      description: Pontocerebellar hypoplasia 2D (PCH2D) [MIM:613811] .  See
      the ExPASy site about this variant: VAR_065585 .  The variant is
      annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is bigger than the wild-type residue.  The wild-type residue was buried
      in the core of the protein. The mutant residue is bigger and probably
      will not fit.  The hydrophobicity of the wild-type and mutant residue
      differs.  The mutation will cause loss of hydrophobic interactions in the
      core of the protein.
      """

  Scenario: Mutation Y334C
    Given the mutation 'Y334C'
    When the report is created
    Then the section 'Method' should contain:
      """
       The 3D-structure of your protein of interest is known. Information from
       this 3D-structure will be obtained using WHAT IF Web services, the
       UniProt database and a series of DAS-servers. The structural information
       was obtained from the analysis of PDB: 3HL2. Annotations about this
       protein were obtained from UniProt entry SPCS_HUMAN. See the method page
       for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tyrosine into a cysteine at
      position 334.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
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
    And the section 'Contacts' should contain:
      """
      The wild-type residue forms a hydrogen bond with: asparagine at position
      285, The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same hydrogen
      bond as the original wild-type residue did.  The difference in
      hydrophobicity will affect hydrogen bond formation.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      Your mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Soluble Liver
      Antigen/liver Pancreas Antigen ( IPR008829 ).  This domain is annotated
      with the following Gene-Ontology (GO) terms to indicate its function:
      Transferase Activity ( GO:0016740 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Catalytic Activity (
      GO:0003824 ) This residue is part of an interpro domain named Pyridoxal
      Phosphate-Dependent Transferase ( IPR015424 ).  This residue is part of
      an interpro domain named O-Phosphoseryl-Trna(sec) Selenium Transferase (
      IPR019872 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Transferase Activity, Transferring
      Selenium-Containing Groups ( GO:0016785 ) More broadly speaking, these GO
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
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Pontocerebellar hypoplasia 2D (PCH2D) [MIM:613811] .  See
      the ExPASy site about this variant: VAR_065586 .  The variant is
      annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is smaller than the wild-type residue.  The mutation will cause an empty
      space in the core of the protein.  The hydrophobicity of the wild-type
      and mutant residue differs.  The mutation will cause loss of hydrogen
      bonds in the core of the protein and as a result disturb correct folding.
      """
