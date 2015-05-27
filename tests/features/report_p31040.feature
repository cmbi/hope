Feature: Report for P31040
  Reports for the sequence P31040

  Background: Setup
    Given the uniprot id 'P31040'

  Scenario: Mutation R589W
    Given the mutation 'R589W'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZOY. More information
      about your protein of interest can be found in UniProt entry: SDHA_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a tryptophan at
      position 589.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The wild-type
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
    And the section 'Contacts' should contain:
      """
      The wild-type residue forms a hydrogen bond with: aspartic acid at
      position 131, aspartic acid at position 602, The size difference between
      wild-type and mutant residue makes that the new residue is not in the
      correct position to make the same hydrogen bond as the original wild-type
      residue did.  The difference in hydrophobicity will affect hydrogen bond
      formation.  The wild-type residue forms a salt bridge with: aspartic acid
      at position 131, glutamic acid at position 587, aspartic acid at position
      602, The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein.  The mutant and
      wild-type residue are not very similar. Based on this conservation
      information this mutation is probably damaging to the protein.  Your
      mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Fumarate
      Reductase/succinate Dehydrogenase Flavoprotein-Like, C-Terminal (
      IPR015939 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity ( GO:0016491
      ) More broadly speaking, these GO annotations indicate the domain has a
      function in: Catalytic Activity ( GO:0003824 ) This residue is part of an
      interpro domain named Succinate Dehydrogenase/fumarate Reductase,
      Flavoprotein Subunit ( IPR014006 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Flavin
      Adenine Dinucleotide Binding ( GO:0050660 ) Oxidoreductase Activity,
      Acting On The Ch-Ch Group Of Donors ( GO:0016627 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Cofactor Binding ( GO:0048037 ) Nucleotide Binding (
      GO:0000166 ) Oxidoreductase Activity ( GO:0016491 ) This residue is part
      of an interpro domain named Succinate Dehydrogenase, Flavoprotein Subunit
      ( IPR011281 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      The Ch-Ch Group Of Donors ( GO:0016627 ) Flavin Adenine Dinucleotide
      Binding ( GO:0050660 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) Ion Binding ( GO:0043167 ) Cofactor Binding ( GO:0048037 )
      Nucleotide Binding ( GO:0000166 ) The mutated residue is located in a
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
      description: Paragangliomas 5 (PGL5) [MIM:614165] .  See the ExPASy site
      about this variant: VAR_065975 .  The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The charge of the buried wild-type residue is lost by this
      mutation.  The wild-type and mutant amino acids differ in size.  The
      mutant residue is bigger than the wild-type residue.  The wild-type
      residue was buried in the core of the protein. The mutant residue is
      bigger and probably will not fit.  The hydrophobicity of the wild-type
      and mutant residue differs.  The mutation will cause loss of hydrogen
      bonds in the core of the protein and as a result disturb correct folding.
      """

  Scenario: Mutation F33V
    Given the mutation 'F33V'
    When the report is created
    Then the section 'Method' should contain:
      """
      There is no structural information known for this protein. No solved
      3D-structure or modelling template was found. Therefore, HOPE will use
      annotations from the UniProt-database and predictions from a series of
      DAS-servers for mutational analysis. More information about your protein
      of interest can be found in UniProt entry SDHA_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a phenylalanine into a valine at
      position 33.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The report
      will evaluate the effect of the mutation on the following features:
      Contacts made by the mutated residue, structural domains in which the
      residue is located, modifications on this residue and known variants for
      this residue. A feature will only be shown when information is available.
      A short conclusion based on just the amino acid properties is shown
      always. In case a 3D-structure/model is available you will also find
      images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within the transit peptide. This peptide forms a
      special signal that is required to find the correct location of the
      protein. The location for this protein is annotated as uniprot . A
      mutation in this peptide might change the recognition signal and affect
      the correct localization of the protein.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs1061518. .  See the ExPASy site about this
      variant: VAR_049214 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is smaller, this might lead to loss of interactions.
      """

  Scenario: Mutation D38V
    Given the mutation 'D38V'
    When the report is created
    Then the section 'Method' should contain:
      """
      There is no structural information known for this protein. No solved
      3D-structure or modelling template was found. Therefore, HOPE will use
      annotations from the UniProt-database and predictions from a series of
      DAS-servers for mutational analysis. More information about your protein
      of interest can be found in UniProt entry SDHA_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a valine at
      position 38.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The wild-type
      residue was negatively charged, the mutant residue is neutral.  The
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
      The mutation is located within the transit peptide. This peptide forms a
      special signal that is required to find the correct location of the
      protein. The location for this protein is annotated as uniprot . A
      mutation in this peptide might change the recognition signal and affect
      the correct localization of the protein.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs34635677. .  See the ExPASy site about this
      variant: VAR_049215 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The charge of the wild-type residue will be lost, this can cause
      loss of interactions with other molecules or residues.  The wild-type and
      mutant amino acids differ in size.  The mutant residue is smaller, this
      might lead to loss of interactions.  The hydrophobicity of the wild-type
      and mutant residue differs.  The mutation introduces a more hydrophobic
      residue at this position. This can result in loss of hydrogen bonds
      and/or disturb correct folding.
      """

  Scenario: Mutation E240Q
    Given the mutation 'E240Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZOY. More information
      about your protein of interest can be found in UniProt entry: SDHA_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic acid into a glutamine at
      position 240.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The wild-type residue was negatively charged, the mutant residue is
      neutral.  The report will evaluate the effect of the mutation on the
      following features: Contacts made by the mutated residue, structural
      domains in which the residue is located, modifications on this residue
      and known variants for this residue. A feature will only be shown when
      information is available. A short conclusion based on just the amino acid
      properties is shown always. In case a 3D-structure/model is available you
      will also find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too.  Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein.  Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Succinate
      Dehydrogenase/fumarate Reductase, Flavoprotein Subunit ( IPR014006 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Flavin Adenine Dinucleotide Binding ( GO:0050660 )
      Oxidoreductase Activity, Acting On The Ch-Ch Group Of Donors ( GO:0016627
      ) More broadly speaking, these GO annotations indicate the domain has a
      function in: Ion Binding ( GO:0043167 ) Cofactor Binding ( GO:0048037 )
      Nucleotide Binding ( GO:0000166 ) Oxidoreductase Activity ( GO:0016491 )
      This residue is part of an interpro domain named Fad Binding Domain (
      IPR003953 ).  This residue is part of an interpro domain named Succinate
      Dehydrogenase, Flavoprotein Subunit ( IPR011281 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Oxidoreductase Activity, Acting On The Ch-Ch Group Of Donors (
      GO:0016627 ) Flavin Adenine Dinucleotide Binding ( GO:0050660 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Oxidoreductase Activity ( GO:0016491 ) Ion Binding ( GO:0043167 )
      Cofactor Binding ( GO:0048037 ) Nucleotide Binding ( GO:0000166 ) The
      mutated residue is located in a domain that is important for binding of
      other molecules. The mutated residue is in contact with residues in
      another domain. It is possible that the mutation disturbs these contacts.
      The mutated residue is located in a domain that is important for binding
      of other molecules and in contact with residues in a domain that is also
      important for binding. The mutation might disturb the interaction between
      these two domains and as such affect the function of the protein.  The
      mutated residue is located in a domain that is important for binding of
      other molecules and in contact with residues in a domain that is
      important for the activity of the protein. The mutation might affect this
      interaction and thereby disturb signal transfer from binding domain to
      the activity domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs1041946. .  See the ExPASy site about this
      variant: VAR_049216 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules.
      """

  Scenario: Mutation V657I
    Given the mutation 'V657I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZOY. More information
      about your protein of interest can be found in UniProt entry: SDHA_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a isoleucine at
      position 657.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The report will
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
      have been observed at this position too.  Your mutant residue was among
      the residues at this position observed in other sequences. This means
      that homologous proteins exist with the same residue type as your mutant
      at this position and this mutation is possibly not damaging to the
      protein.  Your mutant residue is located near a highly conserved
      position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Fumarate
      Reductase/succinate Dehydrogenase Flavoprotein-Like, C-Terminal (
      IPR015939 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity ( GO:0016491
      ) More broadly speaking, these GO annotations indicate the domain has a
      function in: Catalytic Activity ( GO:0003824 ) This residue is part of an
      interpro domain named Succinate Dehydrogenase, Flavoprotein Subunit (
      IPR011281 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Oxidoreductase Activity, Acting On
      The Ch-Ch Group Of Donors ( GO:0016627 ) Flavin Adenine Dinucleotide
      Binding ( GO:0050660 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Oxidoreductase Activity (
      GO:0016491 ) Ion Binding ( GO:0043167 ) Cofactor Binding ( GO:0048037 )
      Nucleotide Binding ( GO:0000166 ) The mutated residue is located in a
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
      description: In dbSNP:rs6962. .  See the ExPASy site about this variant:
      VAR_049217 .  The variant is annotated with severity: POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is bigger than the wild-type residue.  The wild-type residue was buried
      in the core of the protein. The mutant residue is bigger and probably
      will not fit.
      """
