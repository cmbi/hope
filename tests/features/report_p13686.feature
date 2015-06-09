Feature: Report for P13686
  Reports for the sequence P13686

  Background: Setup
    Given the uniprot id 'P13686'

  Scenario: Mutation T89I
    Given the mutation 'T89I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2BQ8. Annotations about this
      protein were obtained from UniProt entry PPA5_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a isoleucine at
      position 89. The figure below shows the schematic structures of the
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
      The mutated residue is not in contact with a metal, however, one of the
      neighbouring residues does make a metal-contact that might be affected by
      the mutation in its vicinity.  The wild-type residue forms a hydrogen
      bond with: phenylalanine at position 42, arginine at position 85, The
      size difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogen bond as
      the original wild-type residue did.  The difference in hydrophobicity
      will affect hydrogen bond formation.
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
      This residue is part of an interpro domain named Calcineurin-Like
      Phosphoesterase Domain, Apah Type ( IPR004843 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Hydrolase Activity ( GO:0016787 ) More broadly speaking, these
      GO annotations indicate the domain has a function in: Catalytic Activity
      ( GO:0003824 ) This residue is part of an interpro domain named Acid
      Phosphatase, Type 5 ( IPR024927 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Acid
      Phosphatase Activity ( GO:0003993 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Hydrolase Activity (
      GO:0016787 ) This residue is part of an interpro domain named
      Metallo-Dependent Phosphatase-Like ( IPR029052 ).  The mutated residue is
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
      description: Spondyloenchondrodysplasia with immune dysregulation
      (SPENCDI) [MIM:607944] . See the ExPASy site about this variant:
      VAR_065921 . The variant is annotated with severity: DISEASE .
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

  Scenario: Mutation G215R
    Given the mutation 'G215R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2BQ8. Annotations about this
      protein were obtained from UniProt entry PPA5_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 215. The figure below shows the schematic structures of the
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
      have been observed at this position too. Your mutant residue was among
      the residues at this position observed in other sequences. This means
      that homologous proteins exist with the same residue type as your mutant
      at this position and this mutation is possibly not damaging to the
      protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Calcineurin-Like
      Phosphoesterase Domain, Apah Type ( IPR004843 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Hydrolase Activity ( GO:0016787 ) More broadly speaking, these
      GO annotations indicate the domain has a function in: Catalytic Activity
      ( GO:0003824 ) This residue is part of an interpro domain named Acid
      Phosphatase, Type 5 ( IPR024927 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Acid
      Phosphatase Activity ( GO:0003993 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Hydrolase Activity (
      GO:0016787 ) This residue is part of an interpro domain named
      Metallo-Dependent Phosphatase-Like ( IPR029052 ).  The mutated residue is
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
      description: Spondyloenchondrodysplasia with immune dysregulation
      (SPENCDI) [MIM:607944] . See the ExPASy site about this variant:
      VAR_065924 . The variant is annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The mutant residue introduces a charge in a buried residue which
      can lead to protein folding problems.  The wild-type and mutant amino
      acids differ in size.  The mutant residue is bigger than the wild-type
      residue.  The wild-type residue was buried in the core of the protein.
      The mutant residue is bigger and probably will not fit.  The torsion
      angles for this residue are unusual. Only glycine is flexible enough to
      make these torsion angles, mutation into another residue will force the
      local backbone into an incorrect conformation and will disturb the local
      structure.
      """

  Scenario: Mutation D241N
    Given the mutation 'D241N'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2BQ8. Annotations about this
      protein were obtained from UniProt entry PPA5_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a asparagine
      at position 241. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The wild-type residue was negatively charged, the mutant residue is
      neutral.  The report will evaluate the effect of the mutation on the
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
      The mutated residue is not in contact with a metal, however, one of the
      neighbouring residues does make a metal-contact that might be affected by
      the mutation in its vicinity.  The wild-type residue forms a hydrogen
      bond with: serine at position 210, histidine at position 214, glycine at
      position 215,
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
      This residue is part of an interpro domain named Calcineurin-Like
      Phosphoesterase Domain, Apah Type ( IPR004843 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Hydrolase Activity ( GO:0016787 ) More broadly speaking, these
      GO annotations indicate the domain has a function in: Catalytic Activity
      ( GO:0003824 ) This residue is part of an interpro domain named Acid
      Phosphatase, Type 5 ( IPR024927 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Acid
      Phosphatase Activity ( GO:0003993 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Hydrolase Activity (
      GO:0016787 ) This residue is part of an interpro domain named
      Metallo-Dependent Phosphatase-Like ( IPR029052 ).  The mutated residue is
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
      description: Spondyloenchondrodysplasia with immune dysregulation
      (SPENCDI) [MIM:607944] .  See the ExPASy site about this variant:
      VAR_065925 .  The variant is annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation.
      """

  Scenario: Mutation M264K
    Given the mutation 'M264K'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2BQ8. Annotations about this
      protein were obtained from UniProt entry PPA5_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a methionine into a lysine at
      position 264. The figure below shows the schematic structures of the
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
      the mutation in its vicinity.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position.  Your mutant
      residue was not among the residue types observed at this position in
      other, homologous sequences which might indicate that the mutation is
      possibly damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Acid Phosphatase, Type 5
      ( IPR024927 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Acid Phosphatase Activity (
      GO:0003993 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Hydrolase Activity ( GO:0016787 ) This residue
      is part of an interpro domain named Metallo-Dependent Phosphatase-Like (
      IPR029052 ).  The mutated residue is located in a domain that is
      important for the activity of the protein and in contact with residues in
      another domain. It is possible that this interaction is important for the
      correct function of the protein. The mutation can affect this interaction
      and as such affect protein function.  The mutated residue is located in a
      domain that is important for the activity of the protein and in contact
      with another domain that is also important for the activity. The
      interaction between these domains could be disturbed by the mutation,
      which might affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Spondyloenchondrodysplasia with immune dysregulation
      (SPENCDI) [MIM:607944] .  See the ExPASy site about this variant:
      VAR_065927 .  The variant is annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The mutant residue introduces a charge in a buried residue which
      can lead to protein folding problems.  The wild-type and mutant amino
      acids differ in size.  The mutant residue is bigger than the wild-type
      residue.  The wild-type residue was buried in the core of the protein.
      The mutant residue is bigger and probably will not fit.  The
      hydrophobicity of the wild-type and mutant residue differs.  The mutation
      will cause loss of hydrophobic interactions in the core of the protein.
      """

  Scenario: Mutation V148M
    Given the mutation 'V148M'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2BQ8. Annotations about this
      protein were obtained from UniProt entry PPA5_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a methionine at
      position 148. The figure below shows the schematic structures of the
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
    And the section 'Structure' should contain:
      """
      The wild-type residue is predicted (by the PHDsec DAS-server) to be
      located in its preferred secondary structure, a β-strand. The mutant
      residue prefers to be in another secondary structure, therefore the local
      conformation will be slightly destabilized.
      """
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
      This residue is part of an interpro domain named Calcineurin-Like
      Phosphoesterase Domain, Apah Type ( IPR004843 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Hydrolase Activity ( GO:0016787 ) More broadly speaking, these
      GO annotations indicate the domain has a function in: Catalytic Activity
      ( GO:0003824 ) This residue is part of an interpro domain named Acid
      Phosphatase, Type 5 ( IPR024927 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Acid
      Phosphatase Activity ( GO:0003993 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Hydrolase Activity (
      GO:0016787 ) This residue is part of an interpro domain named
      Metallo-Dependent Phosphatase-Like ( IPR029052 ).  The mutated residue is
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
      description: In dbSNP:rs2305799. .  See the ExPASy site about this
      variant: VAR_020602 . The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit.
      """

  Scenario: Mutation V200M
    Given the mutation 'V200M'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2BQ8. Annotations about this
      protein were obtained from UniProt entry PPA5_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a methionine at
      position 200. The figure below shows the schematic structures of the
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
    And the section 'Structure' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue is located in
      its preferred secondary structure, a β-strand. The mutant residue prefers
      to be in another secondary structure, therefore the local conformation
      will be slightly destabilized.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position.  Your mutant
      residue was not among the residue types observed at this position in
      other, homologous sequences which might indicate that the mutation is
      possibly damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Calcineurin-Like
      Phosphoesterase Domain, Apah Type ( IPR004843 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Hydrolase Activity ( GO:0016787 ) More broadly speaking, these
      GO annotations indicate the domain has a function in: Catalytic Activity
      ( GO:0003824 ) This residue is part of an interpro domain named Acid
      Phosphatase, Type 5 ( IPR024927 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Acid
      Phosphatase Activity ( GO:0003993 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Hydrolase Activity (
      GO:0016787 ) This residue is part of an interpro domain named
      Metallo-Dependent Phosphatase-Like ( IPR029052 ).  The mutated residue is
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
      description: In dbSNP:rs2229531. .  See the ExPASy site about this
      variant: VAR_020603 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit.
      """

  Scenario: Mutation V221I
    Given the mutation 'V221I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2BQ8. Annotations about this
      protein were obtained from UniProt entry PPA5_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a isoleucine at
      position 221. The figure below shows the schematic structures of the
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
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Your mutant residue is among
      the other residue types that have been observed at this position in
      homologous sequences. This means that this mutation can occur at this
      position and is probably not damaging to the protein. Your mutant residue
      is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Calcineurin-Like
      Phosphoesterase Domain, Apah Type ( IPR004843 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Hydrolase Activity ( GO:0016787 ) More broadly speaking, these
      GO annotations indicate the domain has a function in: Catalytic Activity
      ( GO:0003824 ) This residue is part of an interpro domain named Acid
      Phosphatase, Type 5 ( IPR024927 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Acid
      Phosphatase Activity ( GO:0003993 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Hydrolase Activity (
      GO:0016787 ) This residue is part of an interpro domain named
      Metallo-Dependent Phosphatase-Like ( IPR029052 ).  The mutated residue is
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
      description: In dbSNP:rs2229532. .  See the ExPASy site about this
      variant: VAR_029288 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit.
      """
