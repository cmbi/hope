Feature: Report for P0CW18
  Reports for the sequence P0CW18

  Background: Setup
    Given the uniprot id 'P0CW18'

  @wip
  Scenario: Mutation R176G
    Given the mutation 'R176G'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinsetrg. Structural information was collected using information from
      WHAT IF Web services, the Uniprot database, and a series of DAS-servers.
      As a possible modelling template, HOPE identified PDB: 1Z8G. More
      information about your protein of interest can be found in Uniprot entry:
      PRS56_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a glycine at
      position 176. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue was positively charged, the mutant residue is neutral. The report
      will evaluate the effect of the mutation on the following features:
      Contacts made by the mutated residue, structural domains in which the
      residue is located, modifications on this residue and known variants for
      this residue. A feature will only be shown when information is available.
      A short conclusion based on just the amino acid properties is shown
      always.  In case a 3D-structure/model is available you will also find
      images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      Residue forms a hydrogen bond with the Glutamine on position 196. The
      size difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The difference in hydrophobicity will
      affect hydrogenbond formation. Residue forms a hydrogen bond with the
      Asparagine on position 175. The size difference between wild-type and
      mutant residue makes that the new residue is not in the correct position
      to make the same hydrogenbond as the original wild-type residue did. The
      difference in hydrophobicity will affect hydrogenbond formation. The
      difference in charge will disturb the ionic interaction made by the
      original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Peptidase S1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function. The
      mutation introduces a glycine at this position. Glycines are very
      flexible and can disturb the required rigidity of the protein at this
      position.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was not conserved at all, the mutant residue was
      among the residues observed here in other homologues sequences. This
      indicates that the mutation is not likely to be damaging.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Microphthalmia isolated type 6 (MCOP6) [MIM:613517]. See the
      ExPASy site about this variant: VAR_065076 . The variant is annotated
      with severity: DISEASE.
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
      Twinsetrg. Structural information was collected using information from
      WHAT IF Web services, the Uniprot database, and a series of DAS-servers.
      As a possible modelling template, HOPE identified PDB: 1Z8G. More
      information about your protein of interest can be found in Uniprot entry:
      PRS56_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tryptophan into a serine at
      position 309. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue is more hydrophobic than the mutant residue.  Contacts. The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available.  A short conclusion based on just the amino acid properties
      is shown always.  In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue has
      interactions with a ligand annotated as: CCZ . The difference in
      properties between wild-type and mutation can easily cause loss of
      interactions with the ligand. Because ligand binding is often important
      for the protein's function, this function might be disturbed by this
      mutation. Residue forms a hydrogen bond with the Methionine on position
      269. The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Peptidase S1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was conserved here, however the mutant residue was
      also observed here in other homologous sequences. This indicates that in
      some cases the mutation might be not damaging.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Microphthalmia isolated type 6 (MCOP6) [MIM:613517]. See the
      ExPASy site about this variant: VAR_065077 . The variant is annotated
      with severity: DISEASE.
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
