Feature: Report for P00797
  Reports for the sequence P00797

  Background: Setup
    Given the uniprot id 'P00797'

  Scenario: Mutation D104N
    Given the mutation 'D104N'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 4AMT. Annotations about this
      protein were obtained from UniProt entry RENI_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a asparagine
      at position 104. The figure below shows the schematic structures of the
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
    And the section 'Active Site' should contain:
      """
      This residue is located in the active site, a mutation here will always
      disable the function of the protein.
      """
    And the section 'Contacts' is not included
    And the section 'Structure' is not included
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' is not included

  @wip
  Scenario: Mutation S135Y
    Given the mutation 'S135Y'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 4AMT. Annotations about this
      protein were obtained from UniProt entry RENI_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a serine into a tyrosine
      at position 135. The figure below shows the schematic structures of the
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
    And the section 'Active Site' is not included
    And the section 'Contacts' should contain:
      """
      The wild-type residue forms a hydrogen bond with: threonine at position
      94, serine at position 137, serine at position 137, aspartic acid at
      position 161, aspartic acid at position 161, The size difference between
      wild-type and mutant residue makes that the new residue is not in the
      correct position to make the same hydrogen bond as the original wild-type
      residue did.
      """
    And the section 'Structure' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue is located in
      its preferred secondary structure, a turn. The mutant residue prefers to
      be in another secondary structure, therefore the local conformation will
      be slightly destabilized.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Your mutant residue was not
      among the other residue types observed at this position in other,
      homologous sequences. However, residues with similar properties have been
      observed, so it is possible that your mutant residue is accepted here
      too.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "Peptidase A1"
      (IPR001461).This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: aspartic-type endopeptidase activity
      (GO:0004190).More broadly speaking, these GO annotations indicate the
      domain has a function in hydrolase activity (GO:0016787).This residue is
      part of an interpro domain named "Peptidase aspartic, catalytic"
      (IPR009007).This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: aspartic-type endopeptidase activity
      (GO:0004190). More broadly speaking, these GO annotations indicate the
      domain has a function in hydrolase activity (GO:0016787). This residue is
      part of an interpro domain named "Peptidase aspartic" (IPR021109).The
      mutated residue is located in a domain that is important for the main
      activity of the protein. The residue is located on the surface and was
      not found to be in contact with other domains of which the function is
      known. However, contacts with other molecules or domains is possible and
      might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' is not included
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """

  @wip
  Scenario: Mutation R33W
    Given the mutation 'R33W'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 4AMT. Annotations about this
      protein were obtained from UniProt entry RENI_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a tryptophan at
      position 33. The figure below shows the schematic structures of the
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
    And the section 'Active Site' is not included
    And the section 'Contacts' should contain:
      """
       The wild-type residue forms a hydrogen bond with: glutamine at position
       241, aspartic acid at position 248, The size difference between
       wild-type and mutant residue makes that the new residue is not in the
       correct position to make the same hydrogen bond as the original
       wild-type residue did.  The difference in hydrophobicity will affect
       hydrogen bond formation.  The wild-type residue forms a salt bridge
       with: aspartic acid at position 248, The difference in charge will
       disturb the ionic interaction made by the original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within the signal peptide. This sequence of this
      peptide is important because it is recognized by other proteins and often
      cleaved of to generate the mature protein. The new residue that is
      introduced in the signal peptide differs in its properties from the
      original one. It is possible that this mutation disturbs recognition of
      the signal peptide.
      """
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
      This residue is part of an interpro domain named "Propeptide, peptidase
      A1" (IPR012848).This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: aspartic-type endopeptidase activity
      (GO:0004190).More broadly speaking, these GO annotations indicate the
      domain has a function in hydrolase activity (GO:0016787).This residue is
      part of an interpro domain named "Peptidase aspartic" (IPR021109).The
      mutated residue is located in a domain that is important for the main
      activity of the protein. The residue is located on the surface and was
      not found to be in contact with other domains of which the function is
      known. However, contacts with other molecules or domains is possibl e and
      might be affected by this mutation. (Note: a DAS-server was used to
      predict whether this residue is buried or not)
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' is not included
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. (Note: a DAS-server
      was used to predict whether this residue is buried or not) The wild-type
      and mutant amino acids differ in size. The mutant residue is bigger than
      the wild-type residue. The residue is located on the surface of the
      protein, mutation of this residue can disturb interactions with other
      molecules or other parts of the protein. (Note: a DAS-server was used to
      predict whether this residue is buried or not) The hydrophobicity of the
      wild-type and mutant residue differs. (Note: a DAS-server was used to
      predict whether this residue is buried or not)
      """

  Scenario: Mutation Q160K
    Given the mutation 'Q160K'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 4AMT. Annotations about this
      protein were obtained from UniProt entry RENI_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamine into a lysine at
      position 160. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The wild-type
      residue was neutral, the mutant residue is positively charged.  The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always. In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Active Site' is not included
    And the section 'Contacts' should contain:
      """
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant.  The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position.  Your mutant
      residue is among the observed residue types at this position in other,
      homologous sequences. This sometimes suggests that this variant is not
      damaging for the protein's structure and function, but in this case you
      have already established that the mutation is deleterious.  Your mutant
      residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Aspartic Peptidase (
      IPR001461 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Aspartic-Type Endopeptidase Activity
      ( GO:0004190 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Hydrolase Activity ( GO:0016787 ) This residue
      is part of an interpro domain named Aspartic Peptidase Domain ( IPR021109
      ).  The mutated residue is located in a domain that is important for the
      activity of the protein and in contact with residues in another domain.
      It is possible that this interaction is important for the correct
      function of the protein. The mutation can affect this interaction and as
      such affect protein function.  The mutated residue is located in a domain
      that is important for the activity of the protein and in contact with
      another domain that is also important for the activity. The interaction
      between these domains could be disturbed by the mutation, which might
      affect the function of the protein. 
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs11571083. .  See the ExPASy site about this
      variant: VAR_029171 .  The variant is annotated with severity:
      POLYMORPHISM .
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

  Scenario: Mutation G217R
    Given the mutation 'G217R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 4AMT. Annotations about this
      protein were obtained from UniProt entry RENI_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 217. The figure below shows the schematic structures of the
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
    And the section 'Active Site' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The wild-type residue is a glycine, the most flexible of all residues.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position.  Your mutant
      residue is among the observed residue types at this position in other,
      homologous sequences. This sometimes suggests that this variant is not
      damaging for the protein's structure and function, but in this case you
      have already established that the mutation is deleterious.  Your mutant
      residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Aspartic Peptidase (
      IPR001461 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Aspartic-Type Endopeptidase Activity
      ( GO:0004190 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Hydrolase Activity ( GO:0016787 ) This residue
      is part of an interpro domain named Aspartic Peptidase Domain ( IPR021109
      ).  The mutated residue is located in a domain that is important for the
      main activity of the protein. The residue is located on the surface and
      was not found to be in contact with other domains of which the function
      is known. However, contacts with other molecules or domains is possible
      and might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs11571117. .  See the ExPASy site about this
      variant: VAR_020376 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The mutation introduces a charge at this position, this can cause
      repulsion between the mutant residue and neighboring residues.  The
      wild-type and mutant amino acids differ in size.  The mutant residue is
      bigger than the wild-type residue.  The residue is located on the surface
      of the protein, mutation of this residue can disturb interactions with
      other molecules or other parts of the protein.  The torsion angles for
      this residue are unusual. Only glycine is flexible enough to make these
      torsion angles, mutation into another residue will force the local
      backbone into an incorrect conformation and will disturb the local
      structure.
      """
