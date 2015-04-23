Feature: Report for P28062
  Reports for the sequence P28062

  Background: Setup
    Given the uniprot id 'P28062'

  @wip
  Scenario: Mutation T75M
    Given the mutation 'T75M'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3UNF. More information
      about your protein of interest can be found in UniProt entry: PSB8_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a methionine at
      position 75. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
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
      interactions. A more hydrophobic residue is introduced here. Any hydrogen
      bond that could be made by the wild-type residue to other monomers will
      be lost now and affect the multimeric contacts.
      """
    And the section 'Structure' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue is located in
      its preferred secondary structure, a  β-strand. The mutant residue
      prefers to be in another secondary structure, therefore the local
      conformation will be slightly destabilized.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Your mutant residue was not
      among the other residue types observed at this position in other
      homologous proteins. However, residues that have some properties in
      common with your mutated residue were observed. This means that in some
      rare cases your mutation might occur without damaging the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Nucleophile
      Aminohydrolases, N-Terminal ( IPR029055 ).  This residue is part of an
      interpro domain named Proteasome B-Type Subunit ( IPR023333 ).  This
      domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Threonine-Type Endopeptidase Activity ( GO:0004298
      ) More broadly speaking, these GO annotations indicate the domain has a
      function in: Hydrolase Activity ( GO:0016787 ) This residue is part of an
      interpro domain named Proteasome, Subunit Alpha/beta ( IPR001353 ).  This
      domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Threonine-Type Endopeptidase Activity ( GO:0004298
      ) More broadly speaking, these GO annotations indicate the domain has a
      function in: Hydrolase Activity ( GO:0016787 ) The mutated residue is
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
       description: Nakajo syndrome (NKJO) [MIM:256040] .  See the ExPASy site
       about this variant: VAR_065291 .  The variant is annotated with
       severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The new mutant residue is bigger and probably
      will not fit. The hydrophobicity of the wild-type and new mutant residue
      differs. The mutation can cause loss of hydrogenbonds in the core of the
      protein and as a result disturb correct folding.
      """

  @wip
  Scenario: Mutation Q49K
    Given the mutation 'Q49K'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3UNF. More information
      about your protein of interest can be found in UniProt entry: PSB8_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamine into a lysine at
      position 49. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The report
      will evaluate the effect of the mutation on the following features:
      Contacts made by the mutated residue, structural domains in which the
      residue is located, modifications on this residue and known variants for
      this residue. A feature will only be shown when information is available.
      A short conclusion based on just the amino acid properties is shown
      always.  In case a 3D-structure/model is available you will also find
      images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant. The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within the signal peptide. This sequence of this
      peptide is important because it is recognized by other proteins and often
      cleaved of to generate the mature protein. The new residue that is
      introduced in the signal peptide differs in its properties from the
      original one. It is possible that this mutation disturbs recognition of
      the signal peptide.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue is among the observed residue types at this position in other,
      homologous sequences. This sometimes suggests that this variant is not
      damaging for the protein's structure and function, but in this case you
      have already established that the mutation is deleterious.
      """
    And the section 'Domains' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_065204 . The variant is annotated with severity: "POLYMORPHISM". The
      mutation is located in a region with known splice variants, described as:
      In isoform 2. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. (Note: a DAS-server was used to predict whether this residue is
      buried or not) The mutant residue introduces a charge in a buried residue
      (in the core of the protein or protein-complex) which can lead to protein
      folding problems. The wild-type and mutant amino acids differ in size.
      The mutant residue is bigger than the wild-type residue. (Note: a
      DAS-server was used to predict whether this residue is buried or not) The
      wild-type residue was buried in the core of the protein (or
      protein-complex). The mutant residue is bigger and probably will not fit.
      """

  @wip
  Scenario: Mutation T74S
    Given the mutation 'T74S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3UNF. More information
      about your protein of interest can be found in UniProt entry: PSB8_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a serine at
      position 74. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The report
      will evaluate the effect of the mutation on the following features:
      Contacts made by the mutated residue, structural domains in which the
      residue is located, modifications on this residue and known variants for
      this residue. A feature will only be shown when information is available.
      A short conclusion based on just the amino acid properties is shown
      always.  In case a 3D-structure/model is available you will also find
      images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The wild-type residue forms a hydrogen bond with: threonine at position
      73, The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogen bond as the original wild-type residue did. Residues in the
      vicinity of the mutated residue are annotated in the UniProt database as
      being a binding site. The mutation could affect the local structure and
      as a consequence affect this binding site.
      """
    And the section 'Structure' should contain:
      """
      The mutated residue is located very close to the active site. The
      mutation could affect the function of the protein by changing the local
      structure surrounding the active site.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Your mutant residue was among
      the residues at this position observed in other sequences. This means
      that homologous proteins exist with the same residue type as your mutant
      at this position and this mutation is possibly not damaging to the
      protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "Proteasome, subunit
      alpha/beta" ( IPR001353 ). This domain is annotated with the following
      Gene-Ontology (GO) terms to indicate its function: threonine-type
      endopeptidase activity ( GO:0004298 ). More broadly speaking, these GO
      annotations indicate the domain has a function in hydrolase activity (
      GO:0016787 ). This residue is part of an interpro domain named
      "Proteasome B-type subunit" ( IPR023333 ). This domain is annotated with
      the following Gene- Ontology (GO) terms to indicate its function:
      threonine-type endopeptidase activity ( GO:0004298 ). More broadly
      speaking, these GO annotations indicate the domain has a function in
      hydrolase activity ( GO:0016787 ). The mutated residue is located in a
      domain that is important for the main activity of the protein. The
      differences between the wild-type and mutant residue can disturb the core
      structure of this important domain and thereby affect the catalytic
      activity.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_057046 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein.
      """
