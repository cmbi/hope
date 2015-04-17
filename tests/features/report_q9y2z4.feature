Feature: Report for Q9Y2Z4
  Reports for the sequence Q9Y2Z4

  Background: Setup
    Given the uniprot id 'Q9Y2Z4'

  @wip
  Scenario: Mutation F52L
    Given the mutation 'F52L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown.
      However, HOPE is able to build a model of your protein of interest
      based on a homologous structure. The model will be built using the
      Yasara & WHAT IF Twinset. Structural information was collected using
      information from WHAT IF Web services, the UniProt database, and a
      series of DAS-servers. As a possible modelling template, HOPE identified
      PDB: 2PID. More information about your protein of interest can be
      found in UniProt entry: SYYM_HUMAN. See the method page for more
      information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a phenylalanine into a leucine at
      position 52. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The report will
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
      its preferred secondary structure, a β-strand. The mutant residue
      prefers to be in another secondary structure, therefore the local
      conformation will be slightly destabilized.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at all, another residue occurs more
      often at this position. The mutant residue, or anothe residue with
      similar properties, was not observed here. This indicates that the
      mutation might be damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Myopathy with lactic acidosis and sideroblastic anemia 2
      (MLASA2) [MIM:613561] . See the ExPASy site about this variant:
      VAR_064188 . The variant is annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """

  @wip
  Scenario: Mutation Q191V
    Given the mutation 'Q191V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown.
      However, HOPE is able to build a model of your protein of interest
      based on a homologous structure. The model will be built using the
      Yasara & WHAT IF Twinset. Structural information was collected using
      information from WHAT IF Web services, the UniProt database, and a
      series of DAS-servers. As a possible modelling template, HOPE identified
      PDB: 2PID. More information about your protein of interest can be
      found in UniProt entry: SYYM_HUMAN. See the method page for more
      information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a valine at
      position 191. The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant. The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions. A more hydrophobic residue is introduced here. Any
      hydrogenbonds that could be made by the wildtype residue to other
      monomers will be lost now and affect the multimeric contacts.
      """
    And the section 'Structure' should contain:
      """
      The wild-type residue is a glycine, the most flexible of all residues.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was not conserved at all. Another residue occurs
      more often at this position. The mutant residue was also observed here,
      indicating that the mutation might be not damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Undefined effect." See the ExPASy site about this variant:
      VAR_034534 . The variant is annotated with severity: "POLYMORPHISM".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein. The torsion angles
      for this residue are unusual. Only glycine is flexible enough to make
      these torsion angles, mutation into another residue will force the local
      backbone into an incorrect conformation and will disturb the local
      structure.
      """
