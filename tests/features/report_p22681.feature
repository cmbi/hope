Feature: Report for P22681
  Reports for the sequence P22681

  Background: Setup
    Given the uniprot id 'P22681'

  Scenario: Mutation Q367P
    Given the mutation 'Q367P'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2Y1N. Annotations about this
      protein were obtained from UniProt entry CBL_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamine into a proline at
      position 367. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The mutant
      residue is more hydrophobic than the wild-type residue.  The report will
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
      The wild-type residue forms a hydrogen bond with: threonine at position
      364, The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same hydrogen
      bond as the original wild-type residue did.  The difference in
      hydrophobicity will affect hydrogen bond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in UniProt
      as a special region: Linker . The differences in amino acid properties can
      disturb this region and disturb its function.  In the 3D-structure can be
      seen that the wild-type residue is located in an α-helix.  Proline
      disrupts an α-helix when not located at one of the first 3 positions of
      that helix. In case of the mutation at hand, the helix will be disturbed
      and this can have severe effects on the structure of the protein.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Zinc Finger,
      Ring/fyve/phd-Type ( IPR013083 ).  This residue is part of an interpro
      domain named Adaptor Protein Cbl ( IPR024162 ).  This domain is annotated
      with the following Gene-Ontology (GO) terms to indicate its function:
      Ubiquitin-Protein Transferase Activity ( GO:0004842 ) More broadly
      speaking, these GO annotations indicate the domain has a function in:
      Transferase Activity ( GO:0016740 ) The mutated residue is located in a
      domain that is important for the activity of the protein and in contact
      with residues in another domain. It is possible that this interaction is
      important for the correct function of the protein. The mutation can
      affect this interaction and as such affect protein function.  The mutated
      residue is located in a domain that is important for the activity of the
      protein and in contact with another domain that is also important for the
      activity. The interaction between these domains could be disturbed by the
      mutation, which might affect the function of the protein.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome-like disorder with or without juvenile
      myelomonocytic leukemia (NSLL) [MIM:613563] .  See the ExPASy site about
      this variant: VAR_064332 .  The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is smaller than the wild-type residue.  This will cause a possible loss
      of external interactions.  The hydrophobicity of the wild-type and mutant
      residue differs.
      """

  Scenario: Mutation K382E
    Given the mutation 'K382E'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2Y1N. Annotations about this
      protein were obtained from UniProt entry CBL_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a lysine into a glutamic acid at
      position 382. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue was positively charged, the mutant residue is negatively charged.
      The report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always.  In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The mutated residue is not in contact with a metal, however, one of the
      neighbouring residues does make a metal-contact that might be affected by
      the mutation in its vicinity.  The wild-type residue forms a salt bridge
      with: glutamic acid at position 373, aspartic acid at position 432,
      aspartic acid at position 435, The difference in charge will disturb the
      ionic interaction made by the original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The differences in amino acid properties disturb a Zinc-finger domain.
      These type of domains are known to bind DNA which might be disturbed by
      this mutation.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Zinc Finger,
      Ring/fyve/phd-Type ( IPR013083 ).  This residue is part of an interpro
      domain named Zinc Finger, Ring-Type ( IPR001841 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Zinc Ion Binding ( GO:0008270 ) Protein Binding ( GO:0005515 )
      More broadly speaking, these GO annotations indicate the domain has a
      function in: Ion Binding ( GO:0043167 ) Binding ( GO:0005488 ) This
      residue is part of an interpro domain named Adaptor Protein Cbl (
      IPR024162 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Ubiquitin-Protein Transferase
      Activity ( GO:0004842 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Transferase Activity ( GO:0016740
      ) The mutated residue is located in a domain that is important for the
      activity of the protein and in contact with residues in another domain.
      It is possible that this interaction is important for the correct
      function of the protein. The mutation can affect this interaction and as
      such affect protein function.  The mutated residue is located in a domain
      that is important for the activity of the protein and in contact with
      another domain that is known the be involved in binding. The interaction
      between these domains could be disturbed by the mutation, which might
      affect the signal transduction between the domains.  The mutated residue
      is located in a domain that is important for the activity of the protein
      and in contact with another domain that is also important for the
      activity. The interaction between these domains could be disturbed by the
      mutation, which might affect the function of the protein.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome-like disorder with or without juvenile
      myelomonocytic leukemia (NSLL) [MIM:613563] .  See the ExPASy site about
      this variant: VAR_064333 .  The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The mutation introduces the opposite charge at this position. This
      possibly disrupts contacts with other molecules.  The wild-type and
      mutant amino acids differ in size.  The mutant residue is smaller than
      the wild-type residue.  This will cause a possible loss of external
      interactions.
      """

  Scenario: Mutation D390Y
    Given the mutation 'D390Y'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2Y1N. Annotations about this
      protein were obtained from UniProt entry CBL_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a tyrosine at
      position 390. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was negatively charged, the mutant residue is neutral. The mutant
      residue is more hydrophobic than the wild-type residue.  The report will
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
      The wild-type residue forms a hydrogen bond with: threonine at position
      402, The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same hydrogen
      bond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogen bond formation.
      """
    And the section 'Structure' should contain:
      """
      The differences in amino acid properties disturb a Zinc-finger domain.
      These type of domains are known to bind DNA which might be disturbed by
      this mutation.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
       This residue is part of an interpro domain named Zinc Finger,
       Ring/fyve/phd-Type ( IPR013083 ).  This residue is part of an interpro
       domain named Zinc Finger, Ring-Type ( IPR001841 ).  This domain is
       annotated with the following Gene-Ontology (GO) terms to indicate its
       function: Zinc Ion Binding ( GO:0008270 ) Protein Binding ( GO:0005515 )
       More broadly speaking, these GO annotations indicate the domain has a
       function in: Ion Binding ( GO:0043167 ) Binding ( GO:0005488 ) This
       residue is part of an interpro domain named Adaptor Protein Cbl (
       IPR024162 ).  This domain is annotated with the following Gene-Ontology
       (GO) terms to indicate its function: Ubiquitin-Protein Transferase
       Activity ( GO:0004842 ) More broadly speaking, these GO annotations
       indicate the domain has a function in: Transferase Activity ( GO:0016740
       ) The mutated residue is located in a domain that is important for the
       activity of the protein and in contact with residues in another domain.
       It is possible that this interaction is important for the correct
       function of the protein. The mutation can affect this interaction and as
       such affect protein function.  The mutated residue is located in a
       domain that is important for the activity of the protein and in contact
       with another domain that is known the be involved in binding. The
       interaction between these domains could be disturbed by the mutation,
       which might affect the signal transduction between the domains.  The
       mutated residue is located in a domain that is important for the
       activity of the protein and in contact with another domain that is also
       important for the activity. The interaction between these domains could
       be disturbed by the mutation, which might affect the function of the
       protein.
      """
    And the section 'Variants' should contain:
      """
       This mutation matches a previously described variant, with the following
       description: Noonan syndrome-like disorder with or without juvenile
       myelomonocytic leukemia (NSLL) [MIM:613563] . See the ExPASy site about
       this variant: VAR_064334 . The variant is annotated with severity:
       DISEASE .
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

  Scenario: Mutation R420Q
    Given the mutation 'R420Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2Y1N. Annotations about this
      protein were obtained from UniProt entry CBL_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a glutamine at
      position 420. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The wild-type
      residue was positively charged, the mutant residue is neutral.  The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always. In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The mutated residue is not in contact with a metal, however, one of the
      neighbouring residues does make a metal-contact that might be affected by
      the mutation in its vicinity.
      """
    And the section 'Structure' should contain:
      """
      The differences in amino acid properties disturb a Zinc-finger domain.
      These type of domains are known to bind DNA which might be disturbed by
      this mutation.
      """
    And the section 'Conservation' should contain:
      """
      Your mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Zinc Finger,
      Ring/fyve/phd-Type ( IPR013083 ).  This residue is part of an interpro
      domain named Zinc Finger, Ring-Type ( IPR001841 ).  This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Zinc Ion Binding ( GO:0008270 ) Protein Binding ( GO:0005515 )
      More broadly speaking, these GO annotations indicate the domain has a
      function in: Ion Binding ( GO:0043167 ) Binding ( GO:0005488 ) This
      residue is part of an interpro domain named Adaptor Protein Cbl (
      IPR024162 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Ubiquitin-Protein Transferase
      Activity ( GO:0004842 ) More broadly speaking, these GO annotations
      indicate the domain has a function in: Transferase Activity ( GO:0016740
      ) The mutated residue is located in a domain that is important for the
      activity of the protein and in contact with residues in another domain.
      It is possible that this interaction is important for the correct
      function of the protein. The mutation can affect this interaction and as
      such affect protein function.  The mutated residue is located in a domain
      that is important for the activity of the protein and in contact with
      another domain that is known the be involved in binding. The interaction
      between these domains could be disturbed by the mutation, which might
      affect the signal transduction between the domains.  The mutated residue
      is located in a domain that is important for the activity of the protein
      and in contact with another domain that is also important for the
      activity. The interaction between these domains could be disturbed by the
      mutation, which might affect the function of the protein.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome-like disorder with or without juvenile
      myelomonocytic leukemia (NSLL) [MIM:613563] .  See the ExPASy site about
      this variant: VAR_064335 .  The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules.  The wild-type and
      mutant amino acids differ in size.  The mutant residue is smaller than
      the wild-type residue.  This will cause a possible loss of external
      interactions.
      """

  Scenario: Mutation V904I
    Given the mutation 'V904I'
    When the report is created
    Then the section 'Method' should contain:
      """
       The 3D-structure of your protein of interest is known. Information from
       this 3D-structure will be obtained using WHAT IF Web services, the
       UniProt database and a series of DAS-servers. The structural information
       was obtained from the analysis of PDB: 2JUJ. Annotations about this
       protein were obtained from UniProt entry CBL_HUMAN. See the method page
       for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a isoleucine at
      position 904. The figure below shows the schematic structures of the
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
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in UniProt
      as a special region: Interaction with CD2AP . The differences in amino
      acid properties can disturb this region and disturb its function.
      """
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
       This residue is part of an interpro domain named Adaptor Protein Cbl (
       IPR024162 ).  This domain is annotated with the following Gene-Ontology
       (GO) terms to indicate its function: Ubiquitin-Protein Transferase
       Activity ( GO:0004842 ) More broadly speaking, these GO annotations
       indicate the domain has a function in: Transferase Activity ( GO:0016740
       ) The mutated residue is located in a domain that is important for the
       activity of the protein and in contact with residues in another domain.
       It is possible that this interaction is important for the correct
       function of the protein. The mutation can affect this interaction and as
       such affect protein function.  The mutated residue is located in a
       domain that is important for the activity of the protein and in contact
       with another domain that is also important for the activity. The
       interaction between these domains could be disturbed by the mutation,
       which might affect the function of the protein.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs17122769. . See the ExPASy site about this
      variant: VAR_057213 . The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """
