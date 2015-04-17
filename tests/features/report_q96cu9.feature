Feature: Report for Q96CU9
  Reports for the sequence Q96CU9

  Background: Setup
    Given the uniprot id 'Q96CU9'

  @wip
  Scenario: Mutation R352W
    Given the mutation 'R352W'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database and a series of DAS-servers. The
      amount of sequence identity between your sequence and a possible
      modelling template is very low. This means that a model will be built and
      used for analysis but that the conclusions are not guaranteed to be
      correct. As a possible modelling template, HOPE identified PDB: 3NYC
      . More information about your protein of interest can be found in
      Uniprot entry: FXRD1_HUMAN .
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a tryptophan at
      position 352. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was positively charged, the mutant residue is neutral. The mutant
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
      The mutated residue is not in direct contact with a ligand, however, the
      mutation could affect the local stability which in turn could affect the
      ligand-contacts made by one of the neighboring residues. Residue forms a
      hydrogen bond with the Serine on position 357. The size difference
      between wild-type and mutant residue makes that the new residue is not in
      the correct position to make the same hydrogenbond as the original
      wild-type residue did. The difference in hydrophobicity will affect
      hydrogenbond formation. Residue forms a hydrogen bond with the Glutamic
      acid on position 338. The size difference between wild-type and mutant
      residue makes that the new residue is not in the correct position to make
      the same hydrogenbond as the original wild-type residue did. The
      difference in hydrophobicity will affect hydrogenbond formation.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Another residue
      type was observed more often at this position in other homologous
      sequences. This means that other homologous proteins exist with that
      other residue type than with the wild-type residue in your protein
      sequence. The other residue type is not similar to your mutant residue.
      Therefore, the mutation is possibly damaging. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue (either in the protein
      or in the protein-complex) is lost by this mutation. The wild-type and
      mutant amino acids differ in size. The mutant residue is bigger than the
      wild-type residue. The wild-type residue was buried in the core of the
      protein (or protein-complex). The mutant residue is bigger and probably
      will not fit. The hydrophobicity of the wild-type and mutant residue
      differs. The mutation will cause loss of hydrogenbonds in the core of the
      protein (or protein-complex) and as a result disturb correct folding.
      """

  @wip
  Scenario: Mutation V145I
    Given the mutation 'V145I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database and a series of DAS-servers. The
      amount of sequence identity between your sequence and a possible
      modelling template is very low. This means that a model will be built and
      used for analysis but that the conclusions are not guaranteed to be
      correct. As a possible modelling template, HOPE identified PDB: 3NYC
      . More information about your protein of interest can be found in
      Uniprot entry: FXRD1_HUMAN .
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a isoleucine at
      position 145. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was positively charged, the mutant residue is neutral. The mutant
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
      The wild-type residue is not conserved at this position. Your mutant
      residue is among the observed residue types at this position in other,
      homologous sequences. This sometimes suggests that this variant is not
      damaging for the protein's structure and function, but in this case you
      have already established that the mutation is deleterious.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "FAD dependent
      oxidoreductase" ( IPR006076 ). This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      oxidoreductase activity ( GO:0016491 ). More broadly speaking, these GO
      annotations indicate the domain has a function in catalytic activity (
      GO:0003824 ). The mutated residue is located in a domain that is
      important for the main activity of the protein. The residue is located on
      the surface and was not found to be in contact with other domains of
      which the function is known. However, contacts with other molecules or
      domains is possible and might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_033856 . The variant is annotated with severity: POLYMORPHISM. The
      mutation is located in a region with known splice variants, described as:
      In isoform 2..
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """

  @wip
  Scenario: Mutation A343P
    Given the mutation 'A343P'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database and a series of DAS-servers. The
      amount of sequence identity between your sequence and a possible
      modelling template is very low. This means that a model will be built and
      used for analysis but that the conclusions are not guaranteed to be
      correct. As a possible modelling template, HOPE identified PDB: 3NYC
      . More information about your protein of interest can be found in
      Uniprot entry: FXRD1_HUMAN .
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a proline at
      position 343. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was positively charged, the mutant residue is neutral. The mutant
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
      The proline that is introduced by this mutation is a very rigid residue.
      The mutation might abolish the required flexibility of the protein at
      this position.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Another residue
      type was observed more often at this position in other homologous
      sequences. This means that other homologous proteins exist with that
      other residue type than with the wild-type residue in your protein
      sequence. The other residue type is not similar to your mutant residue.
      Therefore, the mutation is possibly damaging. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "FAD dependent
      oxidoreductase" ( IPR006076 ). This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      oxidoreductase activity ( GO:0016491 ). More broadly speaking, these GO
      annotations indicate the domain has a function in catalytic activity (
      GO:0003824 ). The mutated residue is located in a domain that is
      important for the main activity of the protein. The differences between
      the wild-type and mutant residue can disturb the core structure of this
      important domain and thereby affect the catalytic activity.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_030192 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein (or protein-complex). The mutant residue is
      bigger and probably will not fit.
      """

  @wip
  Scenario: Mutation H380R
    Given the mutation 'H380R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database and a series of DAS-servers. The
      amount of sequence identity between your sequence and a possible
      modelling template is very low. This means that a model will be built and
      used for analysis but that the conclusions are not guaranteed to be
      correct. As a possible modelling template, HOPE identified PDB: 3NYC
      . More information about your protein of interest can be found in
      Uniprot entry: FXRD1_HUMAN .
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a histidine into a arginine at
      position 380. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was positively charged, the mutant residue is neutral. The mutant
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
      The wildtype residue forms a hydrogen bond with the Glutamic acid on
      position 377. The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogenbond as the original wild-type residue did.
      """
    And the section 'Structure' is not included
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
      This residue is part of an interpro domain named "FAD dependent
      oxidoreductase" ( IPR006076 ). This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      oxidoreductase activity ( GO:0016491 ). More broadly speaking, these GO
      annotations indicate the domain has a function in catalytic activity (
      GO:0003824 ). The mutated residue is located in a domain that is
      important for the main activity of the protein. The residue is located on
      the surface and was not found to be in contact with other domains of
      which the function is known. However, contacts with other molecules or
      domains is possible and might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_051003 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutation introduces a charge at this position, this can cause
      repulsion between the mutant residue and neighboring residues. The
      wild-type and mutant amino acids differ in size. The mutant residue is
      bigger than the wild-type residue. The residue is located on the surface
      of the protein, mutation of this residue can disturb interactions with
      other molecules or other parts of the protein.
      """
