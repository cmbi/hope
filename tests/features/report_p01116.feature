Feature: Report for P01116
  Reports for the sequence P01116

  Background: Setup
    Given the uniprot id 'P01116'

  @wip
  Scenario: Mutation K5N
    Given the mutation 'K5N'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN. More
      information about your protein of interest can be found in Uniprot entry:
      RASK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a lysine into a asparagine at
      position 5. The figure below shows the schematic structures of the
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
      always. In case a 3D-structure/model is available you will also find
      images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue has
      interactions with a ligand annotated as: BZI . The difference in
      properties between wild-type and mutation can easily cause loss of
      interactions with the ligand. Because ligand binding is often important
      for the protein's function, this function might be disturbed by this
      mutation.  wild-type residue.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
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
    And the section 'Variants' is not included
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
  Scenario: Mutation V14I
    Given the mutation 'V14I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN. More
      information about your protein of interest can be found in Uniprot entry
      RASK_HUMAN .
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a isoleucine at
      position 14. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue has
      interactions with a ligand annotated as: GNP . The difference in
      properties between wild-type and mutation can easily cause loss of
      interactions with the ligand. Because ligand binding is often important
      for the protein's function, this function might be disturbed by this
      mutation. These differences in properties between wild-type and mutant
      residue can easily cause loss of interactions with the nucleotide
      ("GTP"). This can directly affect the function of the protein.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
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
      not fit.
      """

  @wip
  Scenario: Mutation Q22E
    Given the mutation 'Q22E'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN. More
      information about your protein of interest can be found in Uniprot entry:
      RASK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamine into a glutamic acid at
      position 22. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The wild-type residue was neutral, the mutant residue is negatively
      charged. The report will evaluate the effect of the mutation on the
      following features: Contacts made by the mutated residue, structural
      domains in which the residue is located, modifications on this residue
      and known variants for this residue. A feature will only be shown when
      information is available.  A short conclusion based on just the amino
      acid properties is shown always.  In case a 3D-structure/model is
      available you will also find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      Residue forms a hydrogen bond with the Alanine on position 146.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutant residue introduces a charge in a buried residue which
      can lead to protein folding problems.
      """

  @wip
  Scenario: Mutation Q22R
    Given the mutation 'Q22E'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN. More
      information about your protein of interest can be found in Uniprot entry:
      RASK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamine into a arginine at
      position 22. The figure below shows the schematic structures of the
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
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      Residue forms a hydrogen bond with the Alanine on position 146. The size
      difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Your mutant residue was among
      the residues at this position observed in other sequences. This means
      that homologous proteins exist with the same residue type as your mutant
      at this position and this mutation is possibly not damaging to the
      protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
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
  Scenario: Mutation P34L
    Given the mutation 'P34L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN. More
      information about your protein of interest can be found in Uniprot entry:
      RASK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a proline into a leucine at
      position 34. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      In the 3D-structure can be seen that the wild-type was involved in a
      metal-ion contact. The mutant residue is bigger than the wild-type
      residue. The size differences between the wild-type and mutant residue
      disturb the interaction with the metal-ion: "MG". In the 3D-structure can
      be seen that the wild-type residue has interactions with a ligand
      annotated as: GDP . The difference in properties between wild-type and
      mutation can easily cause loss of interactions with the ligand. Because
      ligand binding is often important for the protein's function, this
      function might be disturbed by this mutation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in Uniprot
      as a special motif: "Effector region". The differences in amino acid
      properties will disturb the motif and probably affect its function. The
      wild-type residue is a proline. Prolines are known to be very rigid and
      therefore induce a special backbone conformation which might be required
      at this position. The mutation can disturb this special conformation.
      """
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein. The mutant and
      wild-type residue are not very similar. Based on this conservation
      information this mutation is probably damaging to the protein. Your
      mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """

  @wip
  Scenario: Mutation P34R
    Given the mutation 'P34R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN. More
      information about your protein of interest can be found in Uniprot entry
      RASK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a proline into a arginine at
      position 34. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The
      wild-type residue is more hydrophobic than the mutant residue. The report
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
      In the 3D-structure can be seen that the wild-type was involved in a
      metal-ion contact. The mutant residue is bigger than the wild-type
      residue. The size differences between the wild-type and mutant residue
      disturb the interaction with the metal-ion: "MG". The wild-type residue
      was neutral, the mutant residue is positively charged. Because a positive
      charge is introduced very close to the positively charged metal "MG"
      there will be repulsion and destabilization of the domain. In the
      3D-structure can be seen that the wild-type residue has interactions with
      a ligand annotated as: GDP . The difference in properties between
      wild-type and mutation can easily cause loss of interactions with the
      ligand. Because ligand binding is often important for the protein's
      function, this function might be disturbed by this mutation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in Uniprot
      as a special motif: "Effector region". The differences in amino acid
      properties will disturb the motif and probably affect its function. The
      wild-type residue is a proline. Prolines are known to be very rigid and
      therefore induce a special backbone conformation which might be required
      at this position. The mutation can disturb this special conformation.
      """
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein. The mutant and
      wild-type residue are not very similar. Based on this conservation
      information this mutation is probably damaging to the protein. Your
      mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutation introduces a charge at this position, this can cause
      repulsion between the mutant residue and neighboring residues. The
      wild-type and mutant amino acids differ in size. The mutant residue is
      bigger than the wild-type residue. The residue is located on the surface
      of the protein, mutation of this residue can disturb interactions with
      other molecules or other parts of the protein. The hydrophobicity of the
      wild-type and mutant residue differs. The mutation might cause loss of
      hydrophobic interactions with other molecules on the surface of the
      protein.
      """

  @wip
  Scenario: Mutation T58I
    Given the mutation 'T58I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN . More
      information about your protein of interest can be found in Uniprot entry
      RASK_HUMAN .
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a isoleucine at
      position 58. The figure below shows the schematic structures of the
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
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The mutated residue is not in contact with a metal, however, one of the
      neighbouring residues does make a metal-contact that might be affected by
      the mutation in its vicinity. These differences in properties between
      wild-type and mutant residue can easily cause loss of interactions with
      the nucleotide ("GTP"). This can directly affect the function of the
      protein. The wildtype residue forms a hydrogen bond with the Valine on
      position 8. The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogenbond as the original wild-type residue did. The difference
      in hydrophobicity will affect hydrogenbond formation.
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
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit. The hydrophobicity of the wild-type and mutant residue differs.
      The mutation will cause loss of hydrogenbonds in the core of the protein
      (or protein-complex) and as a result disturb correct folding.
      """

  @wip
  Scenario: Mutation G60R
    Given the mutation 'G60R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN . More
      information about your protein of interest can be found in Uniprot entry:
      RASK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 60. The figure below shows the schematic structures of the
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
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The mutated residue is not in contact with a metal, however, one of the
      neighbouring residues does make a metal-contact that might be affected by
      the mutation in its vicinity. These differences in properties between
      wild-type and mutant residue can easily cause loss of interactions with
      the nucleotide ("GTP"). This can directly affect the function of the
      protein.
      """
    And the section 'Structure' should contain:
      """
      The wild-type residue is a glycine, the most flexible of all residues.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was 100% conserved. This indicates that the residue
      might have an important function. Mutation of this residue is likely to
      be damaging.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutation introduces a charge at this position, this can cause
      repulsion between the mutant residue and neighboring residues. The
      wild-type and mutant amino acids differ in size. The mutant residue is
      bigger than the wild-type residue. The residue is located on the surface
      of the protein, mutation of this residue can disturb interactions with
      other molecules or other parts of the protein. The torsion angles for
      this residue are unusual. Only glycine is flexible enough to make these
      torsion angles, mutation into another residue will force the local
      backbone into an incorrect conformation and will disturb the local
      structure.
      """

  @wip
  Scenario: Mutation D153V
    Given the mutation 'D153V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN . More
      information about your protein of interest can be found in Uniprot entry:
      RASK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a valine at
      position 153. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue was negatively charged, the mutant residue is neutral. The mutant
      residue is more hydrophobic than the wild-type residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wildtype residue occurs often at this position but is not conserved.
      The mutant residue was not among the residues observed at this position,
      however, residues with similar properties were observed. In some cases
      the mutation could be possible.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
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
  Scenario: Mutation F156L
    Given the mutation 'F156L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the Uniprot database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 4DSN. More
      information about your protein of interest can be found in Uniprot entry:
      RASK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a phenylalanine into a leucine at
      position 156. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein.
      """
