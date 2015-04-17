Feature: Report for Q13651
  Reports for the sequence Q13651

  Background: Setup
    Given the uniprot id 'Q13651'

  @wip
  Scenario: Mutation T84I
    Given the mutation 'T84I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in Uniprot entry:
      I10R1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a isoleucine at
      position 84. The figure below shows the schematic structures of the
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
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      Residue forms a hydrogen bond with the Histidine on position 41. The size
      difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The difference in hydrophobicity will
      affect hydrogenbond formation. Residue forms a hydrogen bond with the
      Aspartic acid on position 82. The size difference between wild-type and
      mutant residue makes that the new residue is not in the correct position
      to make the same hydrogenbond as the original wild-type residue did. The
      difference in hydrophobicity will affect hydrogenbond formation.
      """
    And the section 'Structure' is not included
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
      The residue is buried in the core of a domain. The differences between
      the wild-type and mutant residue might disturb the core structure of this
      domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit. The hydrophobicity of the wild-type and mutant residue differs.
      The mutation will cause loss of hydrogenbonds in the core of the protein
      and as a result disturb correct folding.
      """

  @wip
  Scenario: Mutation G141R
    Given the mutation 'G141R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in Uniprot entry:
      I10R1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 141. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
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
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      The residue is buried in the core of a domain. The differences between
      the wild-type and mutant residue might disturb the core structure of this
      domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Inflammatory bowel disease type 28 (IBD28) [MIM:613148]. See
      the ExPASy site about this variant: VAR_063543 . The variant is annotated
      with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutant residue introduces a charge in a buried residue which
      can lead to protein folding problems. The wild-type and mutant amino
      acids differ in size. The mutant residue is bigger than the wild-type
      residue. The wild-type residue was buried in the core of the protein. The
      mutant residue is bigger and probably will not fit.
      """

  @wip
  Scenario: Mutation L61V
    Given the mutation 'L61V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in Uniprot entry:
      I10R1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a leucine into a valine at
      position 61. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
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
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Your mutant residue was not
      among the other residue types observed at this position in other,
      homologous sequences. However, residues with similar properties have been
      observed, so it is possible that your mutant residue is accepted here
      too.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_016294 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """

  @wip
  Scenario: Mutation V113I
    Given the mutation 'V113I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in Uniprot entry:
      I10R1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a isoleucine at
      position 113. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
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
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant. The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions.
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
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_016295 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """

  @wip
  Scenario: Mutation S159G
    Given the mutation 'S159G'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in Uniprot entry:
      I10R1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a serine into a glycine at
      position 159. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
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
      The wildtype residue forms a hydrogen bond with the Asparagine on
      position 154. The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogenbond as the original wild-type residue did. The wildtype
      residue forms a hydrogen bond with the Threonine on position 156. The
      size difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did.
      """
    And the section 'Structure' should contain:
      """
      The mutation introduces a glycine at this position. Glycines are very
      flexible and can disturb the required rigidity of the protein at this
      position.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Your mutant residue is among
      the other residue types that have been observed at this position in
      homologous sequences. This means that this mutation can occur at this
      position and is probably not damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_016296 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """

  @wip
  Scenario: Mutation R212Q
    Given the mutation 'R212Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in Uniprot entry:
      I10R1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a glutamine at
      position 212. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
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
      The wildtype residue forms a salt bridge with the Aspartic acid on
      position 121. The difference in charge will disturb the ionic interaction
      made by the original, wild-type residue. According to the PISA-database,
      the mutated residue is involved in a multimer contact. The PISA-database
      contains protein assemblies that are highly likely to be biologically
      relevant. The mutation introduces a smaller residue at this position. The
      new residue might be too small to make multimer contacts. This residue is
      involved in an ionic interaction, which might be important for
      multimerisation. This interaction is lost by this mutation.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Your mutant residue was among
      the residues at this position observed in other sequences. This means
      that homologous proteins exist with the same residue type as your mutant
      at this position and this mutation is possibly not damaging to the
      protein. Your mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_016297 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      mutant amino acids differ in size. The mutant residue is smaller than the
      wild-type residue. This will cause a possible loss of external
      interactions.
      """

  @wip
  Scenario: Mutation I224V
    Given the mutation 'I224V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in Uniprot entry:
      I10R1_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a isoleucine into a valine at
      position 224. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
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
      The mutated residue is located very close to a residue that makes a
      cysteine bond. This cysteine bond itself is not mutated but could be
      affected by the mutation located in its vicinity.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue is among the observed residue types at this position in other,
      homologous sequences. This sometimes suggests that this variant is not
      damaging for the protein's structure and function, but in this case you
      have already established that the mutation is deleterious. Your mutant
      residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_020004 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """
