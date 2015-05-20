Feature: Report for P01116
  Reports for the sequence P01116

  Background: Setup
    Given the uniprot id 'P01116'

  Scenario: Mutation K5N
    Given the mutation 'K5N'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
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
      interactions with a ligand annotated as: 2XE The difference in properties
      between wild-type and mutation can easily cause loss of interactions with
      the ligand. Because ligand binding is often important for the protein's
      function, this function might be disturbed by this mutation.  The
      wild-type residue forms a salt bridge with: glutamic acid at position 3,
      aspartic acid at position 54, glutamic acid at position 76, glycine at
      position 179, The difference in charge will disturb the ionic interaction
      made by the original, wild-type residue.  According to the PISA-database,
      the mutated residue is involved in a multimer contact. The PISA-database
      contains protein assemblies that are highly likely to be biologically
      relevant.  The mutation introduces a smaller residue at this position.
      The new residue might be too small to make multimer contacts.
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
      This residue is part of an interpro domain named Small Gtpase Superfamily
      ( IPR001806 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Gtp Binding ( GO:0005525 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Ion Binding ( GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding
      ( GO:0005488 ) Nucleoside Binding ( GO:0001882 ) This residue is part of
      an interpro domain named Small Gtpase Superfamily, Rab Type ( IPR003579
      ).  This domain is annotated with the following Gene-Ontology (GO) terms
      to indicate its function: Gtp Binding ( GO:0005525 ) More broadly
      speaking, these GO annotations indicate the domain has a function in: Ion
      Binding ( GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding (
      GO:0005488 ) Nucleoside Binding ( GO:0001882 ) This residue is part of an
      interpro domain named Small Gtpase Superfamily, Ras Type ( IPR020849 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Small Gtp-Binding Protein Domain ( IPR005225 ).  This domain
      is annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Gtp Binding ( GO:0005525 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named P-Loop Containing Nucleoside Triphosphate Hydrolase (
      IPR027417 ).  The mutated residue is located in a domain that is
      important for binding of other molecules. The mutated residue is in
      contact with residues in another domain. It is possible that the mutation
      disturbs these contacts.  The mutated residue is located in a domain that
      is important for binding of other molecules and in contact with residues
      in a domain that is also important for binding. The mutation might
      disturb the interaction between these two domains and as such affect the
      function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Gastric cancer (GASC) [MIM:613659] .  See the ExPASy site
      about this variant: VAR_064849 .  The variant is annotated with severity:
      DISEASE .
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
  Scenario: Mutation V14I
    Given the mutation 'V14I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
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

  Scenario: Mutation Q22E
    Given the mutation 'Q22E'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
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
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Small Gtpase Superfamily
      ( IPR001806 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Gtp Binding ( GO:0005525 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Ion Binding ( GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding
      ( GO:0005488 ) Nucleoside Binding ( GO:0001882 ) This residue is part of
      an interpro domain named Small Gtpase Superfamily, Rab Type ( IPR003579
      ).  This domain is annotated with the following Gene-Ontology (GO) terms
      to indicate its function: Gtp Binding ( GO:0005525 ) More broadly
      speaking, these GO annotations indicate the domain has a function in: Ion
      Binding ( GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding (
      GO:0005488 ) Nucleoside Binding ( GO:0001882 ) This residue is part of an
      interpro domain named Small Gtpase Superfamily, Rho Type ( IPR003578 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Small Gtpase Superfamily, Ras Type ( IPR020849 ).  This
      domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Small Gtp-Binding Protein Domain ( IPR005225 ).  This domain
      is annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Gtp Binding ( GO:0005525 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Ran Gtpase ( IPR002041 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtpase
      Activity ( GO:0003924 ) Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Hydrolase
      Activity ( GO:0016787 ) Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named P-Loop Containing
      Nucleoside Triphosphate Hydrolase ( IPR027417 ).  The mutated residue is
      located in a domain that is important for binding of other molecules. The
      mutated residue is in contact with residues in another domain. It is
      possible that the mutation disturbs these contacts.  The mutated residue
      is located in a domain that is important for binding of other molecules
      and in contact with residues in a domain that is also important for
      binding. The mutation might disturb the interaction between these two
      domains and as such affect the function of the protein.  The mutated
      residue is located in a domain that is important for binding of other
      molecules and in contact with residues in a domain that is important for
      the activity of the protein. The mutation might affect this interaction
      and thereby disturb signal transfer from binding domain to the activity
      domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Cardiofaciocutaneous syndrome 2 (CFC2) [MIM:615278] .  See
      the ExPASy site about this variant: VAR_064850 .  The variant is
      annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutant residue introduces a charge in a buried residue which
      can lead to protein folding problems.
      """

  @wip
  Scenario: Mutation Q22R
    Given the mutation 'Q22R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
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
    And the section 'Contacts' is not included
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
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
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
      The mutation is located within a stretch of residues annotated in UniProt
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
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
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
      The mutation is located within a stretch of residues annotated in UniProt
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

  Scenario: Mutation T58I
    Given the mutation 'T58I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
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
      the mutation in its vicinity.  The mutated residue did not make contacts
      with a nucleotide, however, one of its neighbor residues was found to
      interact with a nucleotide. This interaction might be affected by the
      mutation.  The wild-type residue forms a hydrogen bond with: valine at
      position 8, lysine at position 16, The size difference between wild-type
      and mutant residue makes that the new residue is not in the correct
      position to make the same hydrogen bond as the original wild-type residue
      did.  The difference in hydrophobicity will affect hydrogen bond
      formation.  According to the PISA-database, the mutated residue is
      involved in a multimer contact. The PISA-database contains protein
      assemblies that are highly likely to be biologically relevant.  The
      mutation introduces a bigger residue at this position, this can disturb
      the multimeric interactions.  A more hydrophobic residue is introduced
      here. Any hydrogen bond that could be made by the wild-type residue to
      other monomers will be lost now and affect the multimeric contacts.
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
      This residue is part of an interpro domain named Small Gtpase Superfamily
      ( IPR001806 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Gtp Binding ( GO:0005525 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Ion Binding ( GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding
      ( GO:0005488 ) Nucleoside Binding ( GO:0001882 ) This residue is part of
      an interpro domain named Small Gtpase Superfamily, Rab Type ( IPR003579
      ).  This domain is annotated with the following Gene-Ontology (GO) terms
      to indicate its function: Gtp Binding ( GO:0005525 ) More broadly
      speaking, these GO annotations indicate the domain has a function in: Ion
      Binding ( GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding (
      GO:0005488 ) Nucleoside Binding ( GO:0001882 ) This residue is part of an
      interpro domain named Small Gtpase Superfamily, Rho Type ( IPR003578 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Small Gtpase Superfamily, Ras Type ( IPR020849 ).  This
      domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Small Gtp-Binding Protein Domain ( IPR005225 ).  This domain
      is annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Gtp Binding ( GO:0005525 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Ran Gtpase ( IPR002041 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtpase
      Activity ( GO:0003924 ) Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Hydrolase
      Activity ( GO:0016787 ) Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named P-Loop Containing
      Nucleoside Triphosphate Hydrolase ( IPR027417 ).  The mutated residue is
      located in a domain that is important for binding of other molecules. The
      mutated residue is in contact with residues in another domain. It is
      possible that the mutation disturbs these contacts.  The mutated residue
      is located in a domain that is important for binding of other molecules
      and in contact with residues in a domain that is also important for
      binding. The mutation might disturb the interaction between these two
      domains and as such affect the function of the protein.  The mutated
      residue is located in a domain that is important for binding of other
      molecules and in contact with residues in a domain that is important for
      the activity of the protein. The mutation might affect this interaction
      and thereby disturb signal transfer from binding domain to the activity
      domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome 3 (NS3) [MIM:609942] .  See the ExPASy site
      about this variant: VAR_026111 .  The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is bigger than the wild-type residue.  The wild-type residue was buried
      in the core of the protein. The mutant residue is bigger and probably
      will not fit.  The hydrophobicity of the wild-type and mutant residue
      differs.  The mutation will cause loss of hydrogen bonds in the core of
      the protein and as a result disturb correct folding.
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
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 60. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The wild-type
      residue was neutral, the mutant residue is positively charged.  The
      wild-type residue is more hydrophobic than the mutant residue.  The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always. In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The mutated residue is not in contact with a metal, however, one of the
      neighbouring residues does make a metal-contact that might be affected by
      the mutation in its vicinity. These differences in properties between
      wild-type and mutant residue can easily cause loss of interactions with
      the nucleotide ("GTP"). This can directly affect the function of the
      protein.  According to the PISA-database, the mutated residue is involved
      in a multimer contact. The PISA-database contains protein assemblies that
      are highly likely to be biologically relevant.  The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions.  The mutation introduces a less hydrophobic residue.
      Sometimes, hydrophobicity is important for multimerisation and therefore
      this mutation could affect the multimer contacts.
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
  Scenario: Mutation D154V
    Given the mutation 'D154V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a valine at
      position 154. The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      The wild-type residue forms a salt bridge with: arginine at position 151,
      arginine at position 161, The difference in charge will disturb the ionic
      interaction made by the original, wild-type residue.  According to the
      PISA-database, the mutated residue is involved in a multimer contact. The
      PISA-database contains protein assemblies that are highly likely to be
      biologically relevant.  The mutation introduces a smaller residue at this
      position. The new residue might be too small to make multimer contacts.
      A more hydrophobic residue is introduced here. Any hydrogen bond that
      could be made by the wild-type residue to other monomers will be lost now
      and affect the multimeric contacts.
      """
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
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3CON. More
      information about your protein of interest can be found in UniProt entry:
      RASK_HUMAN. See the method page for more information.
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
