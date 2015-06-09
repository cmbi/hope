Feature: Report for P0CW18
  Reports for the sequence P0CW18

  Background: Setup
    Given the uniprot id 'P0CW18'

  Scenario: Mutation R176G
    Given the mutation 'R176G'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from
      WHAT IF Web services, the UniProt database, and a series of DAS-servers.
      As a possible modelling template, HOPE identified PDB: 3GYM. More
      information about your protein of interest can be found in UniProt entry:
      PRS56_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a glycine at
      position 176. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The wild-type
      residue was positively charged, the mutant residue is neutral.  The
      mutant residue is more hydrophobic than the wild-type residue.  The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always. In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as:
      Peptidase S1 . The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.  The
      mutation introduces a glycine at this position. Glycines are very
      flexible and can disturb the required rigidity of the protein at this
      position.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here.  Neither your mutant residue
      nor another residue type with similar properties was not observed at this
      position in other, homologous sequences. The mutation might be damaging
      to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Trypsin-Like
      Cysteine/serine Peptidase Domain ( IPR009003 ).  This residue is part of
      an interpro domain named Peptidase S1 ( IPR001254 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Serine-Type Endopeptidase Activity ( GO:0004252 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Hydrolase Activity ( GO:0016787 ) The mutated residue is located in a
      domain that is important for the activity of the protein and in contact
      with residues in another domain. It is possible that this interaction is
      important for the correct function of the protein. The mutation can
      affect this interaction and as such affect protein function.  The mutated
      residue is located in a domain that is important for the activity of the
      protein and in contact with another domain that is also important for the
      activity. The interaction between these domains could be disturbed by the
      mutation, which might affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Microphthalmia, isolated, 6 (MCOP6) [MIM:613517] .  See the
      ExPASy site about this variant: VAR_065076 .  The variant is annotated
      with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      mutant amino acids differ in size. The mutant residue is smaller than the
      wild-type residue. This will cause a possible loss of external
      interactions. The hydrophobicity of the wild-type and mutant residue
      differs.
      """

  @wip
  Scenario: Mutation W309S
    Given the mutation 'W309S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from
      WHAT IF Web services, the UniProt database, and a series of DAS-servers.
      As a possible modelling template, HOPE identified PDB: 3GYM. More
      information about your protein of interest can be found in UniProt entry:
      PRS56_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tryptophan into a serine at
      position 309. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The wild-type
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
    And the section 'Contacts' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue has
      interactions with a ligand annotated as: BEN The difference in properties
      between wild-type and mutation can easily cause loss of interactions with
      the ligand. Because ligand binding is often important for the protein's
      function, this function might be disturbed by this mutation.  The
      wild-type residue forms a hydrogen bond with: methionine at position 269,
      The size difference between wild-type and mutant residue makes that the
      new residue is not in the correct position to make the same hydrogen bond
      as the original wild-type residue did.  The difference in hydrophobicity
      will affect hydrogen bond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as:
      Peptidase S1 . The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here.  Neither your mutant residue
      nor another residue type with similar properties was not observed at this
      position in other, homologous sequences. The mutation might be damaging
      to the protein.  Your mutant residue is located near a highly conserved
      position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Trypsin-Like
      Cysteine/serine Peptidase Domain ( IPR009003 ).  This residue is part of
      an interpro domain named Peptidase S1 ( IPR001254 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Serine-Type Endopeptidase Activity ( GO:0004252 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Hydrolase Activity ( GO:0016787 ) The mutated residue is located in a
      domain that is important for the activity of the protein and in contact
      with residues in another domain. It is possible that this interaction is
      important for the correct function of the protein. The mutation can
      affect this interaction and as such affect protein function.  The
      mutated residue is located in a domain that is important for the
      activity of the protein and in contact with another domain that is also
      important for the activity. The interaction between these domains could
      be disturbed by the mutation, which might affect the function of the
      protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Microphthalmia, isolated, 6 (MCOP6) [MIM:613517] .  See the
      ExPASy site about this variant: VAR_065077 .  The variant is annotated
      with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein (or protein-complex). The hydrophobicity
      of the wild-type and mutant residue differs. The mutation will cause loss
      of hydrophobic interactions in the core of the protein (or
      protein-complex).
      """
