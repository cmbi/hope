Feature: Report for P00439
  Reports for the sequence P00439

  Background: Setup
    Given the uniprot id 'P00439'

  Scenario: Mutation F55L
    Given the mutation 'F55L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1PHZ. More
      information about your protein of interest can be found in UniProt entry:
      PH4H_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a phenylalanine into a leucine at
      position 55. The figure below shows the schematic structures of the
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
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as: ACT .
      The mutation introduces an amino acid with different properties, which
      can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein.  The mutant and
      wild-type residue are not very similar. Based on this conservation
      information this mutation is probably damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Act Domain ( IPR002912
      ).  This domain is annotated with the following Gene-Ontology (GO) terms
      to indicate its function: Amino Acid Binding ( GO:0016597 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Carboxylic Acid Binding ( GO:0031406 ) This residue is part of an
      interpro domain named Tyrosine 3-Monooxygenase-Like ( IPR019773 ).  This
      domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Oxidoreductase Activity, Acting On Paired Donors,
      With Incorporation Or Reduction Of Molecular Oxygen, Reduced Pteridine As
      One Donor, And Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Phenylalanine-4-Hydroxylase, Tetrameric Form (
      IPR005961 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Phenylalanine 4-Monooxygenase
      Activity ( GO:0004505 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) This residue is part of an interpro domain named Aromatic
      Amino Acid Hydroxylase ( IPR001273 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Monooxygenase Activity ( GO:0004497 ) Iron Ion Binding ( GO:0005506 )
      More broadly speaking, these GO annotations indicate the domain has a
      function in: Oxidoreductase Activity ( GO:0016491 ) Ion Binding (
      GO:0043167 ) The mutated residue is located in a domain that is important
      for binding of other molecules. The mutated residue is in contact with
      residues in another domain. It is possible that the mutation disturbs
      these contacts.  The mutated residue is located in a domain that is
      important for binding of other molecules and in contact with residues in
      a domain that is also important for binding. The mutation might disturb
      the interaction between these two domains and as such affect the function
      of the protein.  The mutated residue is located in a domain that is
      important for binding of other molecules and in contact with residues in
      a domain that is important for the activity of the protein. The mutation
      might affect this interaction and thereby disturb signal transfer from
      binding domain to the activity domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Hyperphenylalaninemia (HPA) [MIM:261600] . See the ExPASy
      site about this variant: VAR_000879 . The variant is annotated with
      severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein.
      """

  Scenario: Mutation I65S
    Given the mutation 'I65S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1PHZ. More
      information about your protein of interest can be found in UniProt entry:
      PH4H_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a isoleucine into a serine at
      position 65. The figure below shows the schematic structures of the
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
      The mutation is located within a domain, annotated in UniProt as: ACT .
      The mutation introduces an amino acid with different properties, which
      can disturb this domain and abolish its function.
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
      This residue is part of an interpro domain named Act Domain ( IPR002912
      ).  This domain is annotated with the following Gene-Ontology (GO) terms
      to indicate its function: Amino Acid Binding ( GO:0016597 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Carboxylic Acid Binding ( GO:0031406 ) This residue is part of an
      interpro domain named Tyrosine 3-Monooxygenase-Like ( IPR019773 ).  This
      domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Oxidoreductase Activity, Acting On Paired Donors,
      With Incorporation Or Reduction Of Molecular Oxygen, Reduced Pteridine As
      One Donor, And Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Phenylalanine-4-Hydroxylase, Tetrameric Form (
      IPR005961 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Phenylalanine 4-Monooxygenase
      Activity ( GO:0004505 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) This residue is part of an interpro domain named Aromatic
      Amino Acid Hydroxylase ( IPR001273 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Monooxygenase Activity ( GO:0004497 ) Iron Ion Binding ( GO:0005506 )
      More broadly speaking, these GO annotations indicate the domain has a
      function in: Oxidoreductase Activity ( GO:0016491 ) Ion Binding (
      GO:0043167 ) The mutated residue is located in a domain that is important
      for binding of other molecules. The mutated residue is in contact with
      residues in another domain. It is possible that the mutation disturbs
      these contacts.  The mutated residue is located in a domain that is
      important for binding of other molecules and in contact with residues in
      a domain that is also important for binding. The mutation might disturb
      the interaction between these two domains and as such affect the function
      of the protein.  The mutated residue is located in a domain that is
      important for binding of other molecules and in contact with residues in
      a domain that is important for the activity of the protein.  The mutation
      might affect this interaction and thereby disturb signal transfer from
      binding domain to the activity domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Phenylketonuria (PKU) [MIM:261600] . See the ExPASy site
      about this variant: VAR_067997 . The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is smaller than the wild-type residue.  The mutation will cause an empty
      space in the core of the protein.  The hydrophobicity of the wild-type
      and mutant residue differs.  The mutation will cause loss of hydrophobic
      interactions in the core of the protein.
      """

  Scenario: Mutation H170E
    Given the mutation 'H170E'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a histidine into a glutamic acid at
      position 170. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is negatively charged. The report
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
       The wild-type residue occurs often at this position in the sequence, but
       other residues have also been observed here.  Neither your mutant
       residue nor another residue type with similar properties was not
       observed at this position in other, homologous sequences. The mutation
       might be damaging to the protein.  Your mutant residue is located near a
       highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Tyrosine
      3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
      Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
      Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly speaking,
      these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
      IPR019774 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
      Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen (
      GO:0016714 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
      residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
      Tetrameric Form ( IPR005961 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Monooxygenase Activity ( GO:0004497 ) Iron Ion
      Binding ( GO:0005506 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) Ion Binding ( GO:0043167 ) The mutated residue is located in
      a domain that is important for binding of other molecules. The mutated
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
       A mutation to aspartic acid was found at this position. The variant
       differs from your mutation but can still be interesting. The effect of
       this variant is annotated as: Hyperphenylalaninemia (HPA) [MIM:261600] .
       A mutation to glutamine was found at this position. The variant differs
       from your mutation but can still be interesting. The effect of this
       variant is annotated as: Phenylketonuria (PKU) [MIM:261600] . A mutation
       to arginine was found at this position. The variant differs from your
       mutation but can still be interesting. The effect of this variant is
       annotated as: Phenylketonuria (PKU) [MIM:261600] .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutation introduces a charge at this position, this can cause
      repulsion between the mutant residue and neighboring residues. The
      wild-type and mutant amino acids differ in size. The mutant residue is
      smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """

  Scenario: Mutation P275L
    Given the mutation 'P275L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a proline into a leucine at
      position 275. The figure below shows the schematic structures of the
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
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The wild-type residue is a proline. Prolines are known to be very rigid
      and therefore induce a special backbone conformation which might be
      required at this position. The mutation can disturb this special
      conformation.
      """
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein. The mutant and
      wild-type residue are not very similar. Based on this conservation
      information this mutation is probably damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Tyrosine
      3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
      Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
      Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly speaking,
      these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
      IPR019774 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
      Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen (
      GO:0016714 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
      residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
      Tetrameric Form ( IPR005961 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Monooxygenase Activity ( GO:0004497 ) Iron Ion
      Binding ( GO:0005506 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) Ion Binding ( GO:0043167 ) The mutated residue is located in
      a domain that is important for binding of other molecules. The mutated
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
      description: Phenylketonuria (PKU) [MIM:261600] . See the ExPASy site
      about this variant: VAR_068004 . The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """

  Scenario: Mutation A300S
    Given the mutation 'A300S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a serine at
      position 300. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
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
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue is located in
      an α-helix. The mutation converts the wild-type residue in a residue that
      does not prefer α-helices as secondary structure.
      """
    And the section 'Conservation' should contain:
      """
       Only this residue type was found at this position. Mutation of a 100%
       conserved residue is usually damaging for the protein.  The mutant
       residue, however, has some properties in common with the wild-type
       residue. This mutation might occur in some rare cases, but it's more
       likely that the mutation is damaging to the protein.  Your mutant
       residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Tyrosine
      3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
      Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
      Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly speaking,
      these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
      IPR019774 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
      Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen (
      GO:0016714 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
      residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
      Tetrameric Form ( IPR005961 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Monooxygenase Activity ( GO:0004497 ) Iron Ion
      Binding ( GO:0005506 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) Ion Binding ( GO:0043167 ) The mutated residue is located in
      a domain that is important for binding of other molecules. The mutated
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
      description: Hyperphenylalaninemia (HPA) [MIM:261600] . See the ExPASy
      site about this variant: VAR_000988 . The variant is annotated with
      severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit. The hydrophobicity of the wild-type and mutant residue differs.
      The mutation will cause loss of hydrophobic interactions in the core of
      the protein.
      """

  Scenario: Mutation S310Y
    Given the mutation 'S310Y'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a serine into a tyrosine at
      position 310. The figure below shows the schematic structures of the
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
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wild-type residue forms a hydrogen bond with: glycine at position
      307, The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same hydrogen
      bond as the original wild-type residue did.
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
      This residue is part of an interpro domain named Tyrosine
      3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
      Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
      Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly speaking,
      these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
      IPR019774 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
      Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen (
      GO:0016714 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
      residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
      Tetrameric Form ( IPR005961 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Monooxygenase Activity ( GO:0004497 ) Iron Ion
      Binding ( GO:0005506 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) Ion Binding ( GO:0043167 ) The mutated residue is located in
      a domain that is important for binding of other molecules. The mutated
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
      description: Hyperphenylalaninemia (HPA) [MIM:261600] . See the ExPASy
      site about this variant: VAR_068005 . The variant is annotated with
      severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit.
      """

  @wip
  Scenario: Mutation P314S
    Given the mutation 'P314S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a proline into a serine at
      position 314. The figure below shows the schematic structures of the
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
      The wild-type residue is a proline. Prolines are known to be very rigid
      and therefore induce a special backbone conformation which might be
      required at this position. The mutation can disturb this special
      conformation.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue was observed more often at this position in other homologous
      sequences. This means that more proteins exist with that mutant residue
      than with the wild-type residue. It is probably unlikely that your
      mutation of interest will be damaging for the protein. Your mutant
      residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Tyrosine
      3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
      Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
      Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly speaking,
      these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
      IPR019774 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
      Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen (
      GO:0016714 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
      residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
      Tetrameric Form ( IPR005961 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Monooxygenase Activity ( GO:0004497 ) Iron Ion
      Binding ( GO:0005506 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) Ion Binding ( GO:0043167 ) The mutated residue is located in
      a domain that is important for binding of other molecules. The mutated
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
      description: Hyperphenylalaninemia (HPA) [MIM:261600] . See the ExPASy
      site about this variant: VAR_068006 . The variant is annotated with
      severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs. The mutation might cause loss of hydrophobic
      interactions with other molecules on the surface of the protein.
      """

  Scenario: Mutation R408W
    Given the mutation 'R408W'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a tryptophan at
      position 408. The figure below shows the schematic structures of the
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
      The wild-type residue forms a hydrogen bond with: leucine at position
      308, leucine at position 311, The size difference between wild-type and
      mutant residue makes that the new residue is not in the correct position
      to make the same hydrogen bond as the original wild-type residue did.
      The difference in hydrophobicity will affect hydrogen bond formation.
      The wild-type residue forms a salt bridge with: glutamic acid at position
      305, The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue.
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
      This residue is part of an interpro domain named Tyrosine
      3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
      Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
      Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly speaking,
      these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
      IPR019774 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
      Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen (
      GO:0016714 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
      residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
      Tetrameric Form ( IPR005961 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Iron Ion Binding ( GO:0005506 ) Monooxygenase
      Activity ( GO:0004497 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Ion Binding ( GO:0043167 )
      Oxidoreductase Activity ( GO:0016491 ) The mutated residue is located in
      a domain that is important for the activity of the protein and in contact
      with residues in another domain. It is possible that this interaction is
      important for the correct function of the protein. The mutation can
      affect this interaction and as such affect protein function.  The mutated
      residue is located in a domain that is important for the activity of the
      protein and in contact with another domain that is known the be involved
      in binding. The interaction between these domains could be disturbed by
      the mutation, which might affect the signal transduction between the
      domains.  The mutated residue is located in a domain that is important
      for the activity of the protein and in contact with another domain that
      is also important for the activity. The interaction between these domains
      could be disturbed by the mutation, which might affect the function of
      the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Hyperphenylalaninemia (HPA) [MIM:261600] . See the ExPASy
      site about this variant: VAR_001035 . The variant is annotated with
      severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      mutant amino acids differ in size. The mutant residue is bigger than the
      wild-type residue. The residue is located on the surface of the protein,
      mutation of this residue can disturb interactions with other molecules or
      other parts of the protein. The hydrophobicity of the wild-type and
      mutant residue differs.
      """

  Scenario: Mutation Y414C
    Given the mutation 'Y414C'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tyrosine into a cysteine at
      position 414. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The mutant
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
      In the 3D-structure can be seen that the wild-type residue is located in
      its preferred secondary structure, a β-strand. The mutant residue prefers
      to be in another secondary structure, therefore the local conformation
      will be slightly destabilized.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too.  Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Tyrosine
      3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
      Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
      Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly speaking,
      these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
      IPR019774 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
      Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen (
      GO:0016714 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
      residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
      Tetrameric Form ( IPR005961 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Iron Ion Binding ( GO:0005506 ) Monooxygenase
      Activity ( GO:0004497 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Ion Binding ( GO:0043167 )
      Oxidoreductase Activity ( GO:0016491 ) The mutated residue is located in
      a domain that is important for the activity of the protein and in contact
      with residues in another domain. It is possible that this interaction is
      important for the correct function of the protein. The mutation can
      affect this interaction and as such affect protein function.  The mutated
      residue is located in a domain that is important for the activity of the
      protein and in contact with another domain that is known the be involved
      in binding. The interaction between these domains could be disturbed by
      the mutation, which might affect the signal transduction between the
      domains.  The mutated residue is located in a domain that is important
      for the activity of the protein and in contact with another domain that
      is also important for the activity. The interaction between these domains
      could be disturbed by the mutation, which might affect the function of
      the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Hyperphenylalaninemia (HPA) [MIM:261600] .  See the ExPASy
      site about this variant: VAR_001038 .  The variant is annotated with
      severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs.
      """

  Scenario: Mutation Y417H
    Given the mutation 'Y417H'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tyrosine into a histidine at
      position 417. The figure below shows the schematic structures of the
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
    And the section 'Contacts' is not included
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
      This residue is part of an interpro domain named Tyrosine
      3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
      Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
      Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
      IPR019774 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
      Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen
      ( GO:0016714 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
      residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
      Tetrameric Form ( IPR005961 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function:
      Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
      interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Iron Ion Binding ( GO:0005506 ) Monooxygenase
      Activity ( GO:0004497 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Ion Binding ( GO:0043167 )
      Oxidoreductase Activity ( GO:0016491 ) The mutated residue is located in
      a domain that is important for the activity of the protein and in
      contact with residues in another domain. It is possible that this
      interaction is important for the correct function of the protein. The
      mutation can affect this interaction and as such affect protein
      function.  The mutated residue is located in a domain that is important
      for the activity of the protein and in contact with another domain that
      is known the be involved in binding. The interaction between these
      domains could be disturbed by the mutation, which might affect the
      signal transduction between the domains.  The mutated residue is located
      in a domain that is important for the activity of the protein and in
      contact with another domain that is also important for the activity. The
      interaction between these domains could be disturbed by the mutation,
      which might affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Phenylketonuria (PKU) [MIM:261600] . See the ExPASy site
      about this variant: VAR_068008 . The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs. The mutation might cause loss of hydrophobic
      interactions with other molecules on the surface of the protein.
      """

  Scenario: Mutation K274E
    Given the mutation 'K274E'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1DMW. Annotations about this
      protein were obtained from UniProt entry PH4H_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a lysine into a glutamic acid at
      position 274. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The wild-type
      residue was positively charged, the mutant residue is negatively charged.
      The report will evaluate the effect of the mutation on the following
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
       The wild-type residue forms a salt bridge with: aspartic acid at
       position 145, The difference in charge will disturb the ionic
       interaction made by the original, wild-type residue.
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
       This residue is part of an interpro domain named Tyrosine
       3-Monooxygenase-Like ( IPR019773 ).  This domain is annotated with the
       following Gene-Ontology (GO) terms to indicate its function:
       Oxidoreductase Activity, Acting On Paired Donors, With Incorporation Or
       Reduction Of Molecular Oxygen, Reduced Pteridine As One Donor, And
       Incorporation Of One Atom Of Oxygen ( GO:0016714 ) More broadly
       speaking, these GO annotations indicate the domain has a function in:
       Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
       interpro domain named Aromatic Amino Acid Hydroxylase, C-Terminal (
       IPR019774 ).  This domain is annotated with the following Gene-Ontology
       (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
       Paired Donors, With Incorporation Or Reduction Of Molecular Oxygen,
       Reduced Pteridine As One Donor, And Incorporation Of One Atom Of Oxygen
       ( GO:0016714 ) More broadly speaking, these GO annotations indicate the
       domain has a function in: Oxidoreductase Activity ( GO:0016491 ) This
       residue is part of an interpro domain named Phenylalanine-4-Hydroxylase,
       Tetrameric Form ( IPR005961 ).  This domain is annotated with the
       following Gene-Ontology (GO) terms to indicate its function:
       Phenylalanine 4-Monooxygenase Activity ( GO:0004505 ) More broadly
       speaking, these GO annotations indicate the domain has a function in:
       Oxidoreductase Activity ( GO:0016491 ) This residue is part of an
       interpro domain named Aromatic Amino Acid Hydroxylase ( IPR001273 ).
       This domain is annotated with the following Gene-Ontology (GO) terms to
       indicate its function: Iron Ion Binding ( GO:0005506 ) Monooxygenase
       Activity ( GO:0004497 ) More broadly speaking, these GO annotations
       indicate the domain has a function in: Ion Binding ( GO:0043167 )
       Oxidoreductase Activity ( GO:0016491 ) The mutated residue is located in
       a domain that is important for the activity of the protein and in
       contact with residues in another domain. It is possible that this
       interaction is important for the correct function of the protein. The
       mutation can affect this interaction and as such affect protein
       function.  The mutated residue is located in a domain that is important
       for the activity of the protein and in contact with another domain that
       is known the be involved in binding. The interaction between these
       domains could be disturbed by the mutation, which might affect the
       signal transduction between the domains.  The mutated residue is located
       in a domain that is important for the activity of the protein and in
       contact with another domain that is also important for the activity. The
       interaction between these domains could be disturbed by the mutation,
       which might affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs142934616. . See the ExPASy site about this
      variant: VAR_011573 . The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutation introduces the opposite charge at this position. This
      possibly disrupts contacts with other molecules. The wild-type and mutant
      amino acids differ in size. The mutant residue is smaller than the
      wild-type residue. This will cause a possible loss of external
      interactions.
      """
