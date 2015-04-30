Feature: Report for P60891
  Reports for the sequence P60891

  Background: Setup
    Given the uniprot id 'P60891'

  @wip
  Scenario: Mutation E43D
    Given the mutation 'E43D'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB-file 3S5J. Annotations about this
      protein were obtained from UniProt-entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic acid into a aspartic
      acid at position 52. The figure below shows the schematic structures of
      the original (left) and the mutant (right) amino acid. The backbone,
      which is the same for each amino acid, is colored red. The side chain,
      unique for each amino acid, is colored black. Each amino acid has its own
      specific size, charge, and hydrophobicity-value. The original wild-type
      residue and newly introduced mutant residue often differ in these
      properties.  The mutant residue is smaller than the wild-type residue.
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
      In both the PDB-file and in the PISA-assembly, this residue was found to
      be involved in a multimer contact. The PISA-database contains protein
      assemblies that are highly likely to be biologically relevant. This is a
      strong indication that the residue is indeed in contact with other
      proteins. The mutation introduces a smaller residue at this position. The
      new residue might be too small to make multimer contacts.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue is among the observed residue types at this position in other
      homologous sequences. Therefore, this mutation is possibly not damaging
      to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "Ribose-phosphate
      diphosphokinase" ( IPR005946 ). This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: magnesium
      ion binding ( GO:0000287 ). ribose phosphate diphosphokinase activity (
      GO:0004749 ). More broadly speaking, these GO annotations indicate the
      domain has a function in ion binding ( GO:0043167 ). transferase activity
      ( GO:0016740 ). The mutated residue is located in a domain that is
      important for the main activity of the protein. The residue is located on
      the surface and was not found to be in contact with other domains with a
      known function. However, contacts with other molecules is possible and
      might be affected by this mutation.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. This will cause a possible
      loss of external interactions.
      """

  @wip
  Scenario: Mutation D52H
    Given the mutation 'D52H'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a histidine at
      position 52. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The wild-type
      residue was negatively charged, the mutant residue is neutral.  The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always.  In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with: tyrosine at position
      54, arginine at position 84 and the histidine on position 304. The
      size difference between wild-type and new mutant residue makes that the
      new residue is not in the correct position to make the same hydrogen bond
      as the original wild-type residue did. The wildtype residue forms a
      saltbridge with the arginine on position 84. The difference in charge
      will disturb the ionic interaction made by the original wild-type
      residue. This residue is involved in an ionic interaction, which might be
      important for multimerisation. This interaction is lost by this mutation.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Ribose-Phosphate
      Pyrophosphokinase, N-Terminal Domain ( IPR029099 ).  This residue is part
      of an interpro domain named Phosphoribosyltransferase-Like ( IPR029057 ).
      This residue is part of an interpro domain named Ribose-Phosphate
      Diphosphokinase ( IPR005946 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Magnesium
      Ion Binding ( GO:0000287 ) Ribose Phosphate Diphosphokinase Activity (
      GO:0004749 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Ion Binding ( GO:0043167 ) Transferase Activity
      ( GO:0016740 ) The mutated residue is located in a domain that is
      important for the activity of the protein and in contact with residues in
      another domain. It is possible that this interaction is important for the
      correct function of the protein. The mutation can affect this interaction
      and as such affect protein function.  The mutated residue is located in a
      domain that is important for the activity of the protein and in contact
      with another domain that is known the be involved in binding. The
      interaction between these domains could be disturbed by the mutation,
      which might affect the signal transduction between the domains.  The
      mutated residue is located in a domain that is important for the activity
      of the protein and in contact with another domain that is also important
      for the activity. The interaction between these domains could be
      disturbed by the mutation, which might affect the function of the
      protein. 
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation. The wild-type and mutant amino acids differ in size. The
      mutant residue is bigger than the wild-type residue. The wild-type
      residue was buried in the core of the protein. The mutant residue is
      bigger and probably will not fit.
      """

  @wip
  Scenario: Mutation D65N
    Given the mutation 'D65N'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic acid into a aspartic
      acid at position 65. The figure below shows the schematic structures of
      the original (left) and the mutant (right) amino acid. The backbone,
      which is the same for each amino acid, is colored red. The side chain,
      unique for each amino acid, is colored black. Each amino acid has its own
      specific size, charge, and hydrophobicity-value. The original wild-type
      residue and newly introduced mutant residue often differ in these
      properties.  The original wild-type residue and newly introduced mutant
      residue often differ in these properties. The wild-type residue was
      negatively charged, the mutant residue is neutral. The report will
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
      The wildtype residue forms a hydrogen bond with the Lysine on position
      34. The wildtype residue forms a hydrogen bond with the Glutamic acid on
      position 60. The wildtype residue forms a salt bridge with the Lysine on
      position 34. The wildtype residue forms a salt bridge with the Lysine on
      position 32. The difference in charge will disturb the ionic interaction
      made by the original, wild-type residue. In both the PDB-file and in the
      PISA-assembly, this residue was found to be involved in a multimer
      contact. The PISA-database contains protein assemblies that are highly
      likely to be biologically relevant. This is a strong indication that the
      residue is indeed in contact with other proteins. This residue is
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
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules.
      """

  @wip
  Scenario: Mutation A87T
    Given the mutation 'A87T'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a threonine at
      position 87. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is bigger than the wild-type residue. The wild-type
      residue is more hydrophobic than the mutant residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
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
      The residue is buried in the core of a domain. The differences between
      the wild-type and mutant residue might disturb the core structure of this
      domain.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein. The mutant residue is bigger and
      probably will not fit. The hydrophobicity of the wild-type and mutant
      residue differs. The mutation will cause loss of hydrophobic interactions
      in the core of the protein.
      """

  @wip
  Scenario: Mutation N114S
    Given the mutation 'N114S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a asparagine into a serine at
      position 114. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is smaller than the wild-type residue. The mutant residue
      is more hydrophobic than the wild-type residue. The report will evaluate
      the effect of the mutation on the following features: Contacts made by
      the mutated residue, structural domains in which the residue is located,
      modifications on this residue and known variants for this residue. A
      feature will only be shown when information is available. A short
      conclusion based on just the amino acid properties is shown always.  In
      case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The size difference between wild-type and mutant residue makes that the
      new residue is not in the correct position to make the same hydrogen bond
      as the original wild-type residue did. The difference in hydrophobicity
      will affect hydrogen bond formation. In both the PDB-file and in the
      PISA-assembly, this residue was found to be involved in a multimer
      contact. The PISA-database contains protein assemblies that are highly
      likely to be biologically relevant. This is a strong indication that the
      residue is indeed in contact with other proteins. The mutation introduces
      a smaller residue at this position. The new residue might be too small to
      make multimer contacts. A more hydrophobic residue is introduced here.
      Any hydrogen bonds that could be made by the wildtype residue to other
      monomers will be lost now and affect the multimeric contacts.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Neither your mutant residue
      nor another residue type with similar properties was not observed at this
      position in other homologous sequences. The mutation might be damaging to
      the protein. Your mutant residue is located near a highly conserved
      position.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. This will cause a possible
      loss of external interactions. The hydrophobicity of the wild-type and
      mutant residue differs.
      """

  @wip
  Scenario: Mutation M115T
    Given the mutation 'M115T'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a methionine into a threonine at
      position 115. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is smaller than the wild-type residue. The wild-type
      residue is more hydrophobic than the mutant residue. The report will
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
      In both the PDB-file and in the PISA-assembly, this residue was found to
      be involved in a multimer contact. The PISA-database contains protein
      assemblies that are highly likely to be biologically relevant. This is a
      strong indication that the residue is indeed in contact with other
      proteins. The mutation introduces a smaller residue at this position. The
      new residue might be too small to make multimer contacts. The mutation
      introduces a less hydrophobic residue. Sometimes, hydrophobicity is
      important for multimerisation and therefore this mutation could affect
      the multimer contacts.
      """
    And the section 'Structure' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue is located in
      an α-helix. The mutation converts the wild-type residue in a residue
      that does not prefer α-helices as secondary structure.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue was not among the residue types observed at this position in
      other homologous sequences which might indicate that the mutation is
      possibly damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs. The mutation might cause loss of hydrophobic
      interactions with other molecules on the surface of the protein.
      """

  @wip
  Scenario: Mutation L129I
    Given the mutation 'L129I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a methionine into a threonine at
      position 115. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is bigger than the wild-type residue. The wild-type
      residue was more hydrophobic than the mutant residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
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
    And the section 'Domains' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There are no differences in the amino acid properties and no structural
      information was found using the databases and web services. HOPE cannot
      find a structural effect for this mutation. It is possible that there is
      simply not enough information about the protein yet, or this mutation is
      not important at all.
      """

  @wip
  Scenario: Mutation Q133P
    Given the mutation 'Q133P'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a methionine into a threonine at
      position 115. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is bigger than the wild-type residue. The wild-type
      residue was more hydrophobic than the mutant residue. The report will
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
      smaller residue at this position. The new residue might be too small to
      make multimer contacts. A more hydrophobic residue is introduced here.
      Any hydrogen bonds that could be made by the wildtype residue to other
      monomers will be lost now and affect the multimeric contacts.
      """
    And the section 'Structure' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue is located in
      an α-helix. Proline disrupts an alpha-helix when not located at one of
      the first two positions. In case of the mutation at hand, the helix will
      be disturbed and this can have severe effects on the structure of the
      protein.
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
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. The mutation will cause an
      empty space in the core of the protein (or protein-complex). The
      hydrophobicity of the wild-type and new mutant residue differs. The
      mutation will cause loss of hydrogen bonds in the core of the protein (or
      protein-complex) and as a result disturb correct folding.
      """

  @wip
  Scenario: Mutation L152P
    Given the mutation 'L152P'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a methionine into a threonine at
      position 115. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is smaller than the wild-type residue. The report will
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
      an alpa-helix. Proline disrupts an alpha-helix when not located at one of
      the first two positions. In case of the mutation at hand, the helix will
      be disturbed and this can have severe effects on the structure of the
      protein.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue was not among the residue types observed at this position in
      other homologous sequences which might indicate that the mutation is
      possibly damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """

  @wip
  Scenario: Mutation D183H
    Given the mutation 'D183H'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a histidine at
      position 183. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is bigger than the wild-type residue. The wild-type
      residue was negatively charged, the mutant residue is neutral.  The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always.  In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a salt bridge with the Arginine on position
      184. The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue. According to the PISA-database, the
      mutated residue is involved in a multimer contact. The PISA-database
      contains protein assemblies that are highly likely to be biologically
      relevant. The mutation introduces a bigger residue at this position, this
      can disturb the multimeric interactions. This residue is involved in an
      ionic interaction, which might be important for multimerisation. This
      interaction is lost by this mutation.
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
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      new mutant amino acids differ in size. The mutant residue is bigger than
      the wild-type residue. The residue is located on the surface of the
      protein, mutation of this residue can disturb interactions with other
      molecules or other parts of the protein.
      """

  @wip
  Scenario: Mutation A190V
    Given the mutation 'A190V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a valine at
      position 190. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is bigger than the wild-type residue. The report will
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
      multimer contact. The PISA-database contains protei n assemblies that are
      highly likely to be biologically relevant. The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions.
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
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein. The mutant residue is bigger and
      probably will not fit.
      """

  @wip
  Scenario: Mutation H193L
    Given the mutation 'H193L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a histidine into a leucine at
      position 193. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is smaller than the wild-type residue. The mutant residue
      is more hydrophobic than the wild-type residue. The report will evaluate
      the effect of the mutation on the following features: Contacts made by
      the mutated residue, structural domains in which the residue is located,
      modifications on this residue and known variants for this residue. A
      feature will only be shown when information is available. A short
      conclusion based on just the amino acid properties is shown always.  In
      case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The size difference between wild-type and mutant residue makes that the
      new residue is not in the correct position to make the same hydrogen bond
      as the original wild-type residue did. The difference in hydrophobicity
      will affect hydrogen bond formation. According to the PISA-database, the
      mutated residue is involved in a multimer contact. The PISA-database
      contains protein assemblies that are highly likely to be biologically
      relevant. The mutation introduces a smaller residue at this position. The
      new residue might be too small to make multimer contacts. A more
      hydrophobic residue is introduced here. Any hydrogen bonds that could be
      made by the wildtype residue to other monomers will be lost now and
      affect the multimeric contacts.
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
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs.
      """

  Scenario: Mutation H193Q
    Given the mutation 'H193Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a histidine into a glutamine at
      position 193. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is smaller than the wild-type residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Contacts' is not included
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
       The wild-type residue is very conserved, but a few other residue types
       have been observed at this position too.  Neither your mutant residue
       nor another residue type with similar properties was observed at this
       position in other homologous sequences. Based on conservation scores
       this mutation is probably damaging to the protein.  Your mutant residue
       is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named
      Phosphoribosyltransferase-Like ( IPR029057 ).  This residue is part of an
      interpro domain named Ribose-Phosphate Diphosphokinase ( IPR005946 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Magnesium Ion Binding ( GO:0000287 ) Ribose
      Phosphate Diphosphokinase Activity ( GO:0004749 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Transferase Activity ( GO:0016740 ) The mutated residue is
      located in a domain that is important for the activity of the protein and
      in contact with residues in another domain. It is possible that this
      interaction is important for the correct function of the protein. The
      mutation can affect this interaction and as such affect protein function.
      The mutated residue is located in a domain that is important for the
      activity of the protein and in contact with another domain that is known
      the be involved in binding. The interaction between these domains could
      be disturbed by the mutation, which might affect the signal transduction
      between the domains.  The mutated residue is located in a domain that is
      important for the activity of the protein and in contact with another
      domain that is also important for the activity. The interaction between
      these domains could be disturbed by the mutation, which might affect the
      function of the protein. 
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """

  @wip
  Scenario: Mutation I290T
    Given the mutation 'I290T'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a isoleucine into a threonine at
      position 290. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is smaller than the wild-type residue. The wild-type
      residue is more hydrophobic than the mutant residue. The report will
      evaluate the effect of the mutation on the following features: Contacts
      made by the mutated residue, structural domains in which the residue is
      located, modifications on this residue and known variants for this
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Contacts' is not included
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Another residue
      type was observed more often at this position in other homologous
      sequences. This means that other homologous proteins exist with that
      other residue type than with the wild-type residue in your protein
      sequence. The other residue type is not similar to your mutant residue.
      Therefore, the mutation is possibly damaging.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named
      Phosphoribosyltransferase-Like ( IPR029057 ).  This residue is part of an
      interpro domain named Ribose-Phosphate Diphosphokinase ( IPR005946 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Magnesium Ion Binding ( GO:0000287 ) Ribose
      Phosphate Diphosphokinase Activity ( GO:0004749 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Transferase Activity ( GO:0016740 ) The mutated residue is
      located in a domain that is important for the activity of the protein and
      in contact with residues in another domain. It is possible that this
      interaction is important for the correct function of the protein. The
      mutation can affect this interaction and as such affect protein function.
      The mutated residue is located in a domain that is important for the
      activity of the protein and in contact with another domain that is known
      the be involved in binding. The interaction between these domains could
      be disturbed by the mutation, which might affect the signal transduction
      between the domains.  The mutated residue is located in a domain that is
      important for the activity of the protein and in contact with another
      domain that is also important for the activity. The interaction between
      these domains could be disturbed by the mutation, which might affect the
      function of the protein.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs. The mutation will cause loss of hydrophobic interactions
      with other molecules on the surface of the protein.
      """

  @wip
  Scenario: Mutation G306R
    Given the mutation 'G306R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3S5J. Annotations about this
      protein were obtained from UniProt entry PRPS1_BOVIN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arganine at
      position 306. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties. The
      mutant residue is bigger than the wild-type residue. The wild-type
      residue is more hydrophobic than the mutant residue. The report will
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
      interactions. The mutation introduces a less hydrophobic residue.
      Sometimes, hydrophobicity is important for multimerisation and therefore
      this mutation could affect the multimer contacts.
      """
    And the section 'Structure' should contain:
      """
      The wild-type residue was a glycine, the most flexible residue of all.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue is among the observed residue types at this position in other
      homologous sequences. Therefore, this mutation is possibly not damaging
      to the protein.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutation introduces a charge at this position, this can cause
      repulsion between the mutant residue and neighboring residues. The
      wild-type and new mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """
