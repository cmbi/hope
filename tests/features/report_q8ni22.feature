Feature: Report for Q8NI22
  Reports for the sequence Q8NI22

  Background: Setup
    Given the uniprot id 'Q8NI22'

  @wip
  Scenario: Mutation D89N
    Given the mutation 'D89N'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3A4U . Annotations about this
      protein were obtained from Uniprot entry MCFD2_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a asparaginine
      at position 89. The figure below shows the schematic structures of the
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
      In the 3D-structure can be seen that the wild-type was involved in a
      metal-ion contact. The wild-type residue was negatively charged, the
      mutant residue is neutral. Because the negative charge is lost the
      interaction with the metal "Calcium" will be less stable, this can
      disturb the domain. Residue forms a hydrogen bond with the Glutamic acid
      on position 92 Residue forms a hydrogen bond with the Lysine on position
      13 The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue. In both the PDB-file and in the
      PISA-assembly, this residue was found to be involved in a multimer
      contact. The PISA-database contains protein assemblies that are highly
      likely to be biologically relevant. This is a strong indication that the
      residue is indeed in contact with other proteins. This residue is
      involved in an ionic interaction, which might be important for
      multimerisation. This interaction is lost by this mutation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "EF-hand 1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein. The mutant
      residue, however, has some properties in common with the wild-type
      residue. This mutation might occur in some rare cases, but it's more
      likely that the mutation is damaging to the protein. Your mutant residue
      is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "EF-hand-like domain" (
      IPR011992 ). This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: calcium ion binding ( GO:0005509 ).
      More broadly speaking, these GO annotations indicate the domain has a
      function in ion binding ( GO:0043167 ). This residue is part of an
      interpro domain named "EF-Hand 1, calcium- binding site" ( IPR018247 ).
      This residue is part of an interpro domain named "EF-HAND 2" ( IPR018249
      ). The mutated residue is located on the surface of a domain that is
      important for binding of other molecules. The differences between the
      wild-type and mutant residue might disturb the interaction with these
      other molecules.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules.
      """

  @wip
  Scenario: Mutation D81H
    Given the mutation 'D81H'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3A4U . Annotations about this
      protein were obtained from Uniprot entry MCFD2_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a histidine
      at position 81. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was negatively charged, the mutant residue is neutral. The report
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
      disturb the interaction with the metal-ion: "Calcium". The wild-type
      residue was negatively charged, the mutant residue is neutral. Because
      the negative charge is lost the interaction with the metal "Calcium" will
      be less stable, this can disturb the domain. Residue forms a hydrogen
      bond with the Asparagine on position 85 The size difference between
      wild-type and mutant residue makes that the new residue is not in the
      correct position to make the same hydrogenbond as the original wild-type
      residue did. Residue forms a hydrogen bond with the Asparagine on
      position 86 The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogenbond as the original wild-type residue did. According to the
      PISA- database, the mutated residue is involved in a multimer contact.
      The PISA-database contains protein assemblies that are highly likely to
      be biologically relevant. The mutation introduces a bigger residue at
      this position, this can disturb the multimeric interactions.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "EF-hand 1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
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
      This residue is part of an interpro domain named "EF-hand-like domain" (
      IPR011992 ). This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: calcium ion binding ( GO:0005509 ).
      More broadly speaking, these GO annotations indicate the domain has a
      function in ion binding ( GO:0043167 ). This residue is part of an
      interpro domain named "EF-Hand 1, calcium-binding site" ( IPR018247 ).
      This residue is part of an interpro domain named "EF-HAND 2" ( IPR018249
      ). The mutated residue is located on the surface of a domain that is
      important for binding of other molecules. The differences between the
      wild-type and mutant residue might disturb the interaction with these
      other molecules.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      mutant amino acids differ in size. The mutant residue is bigger than the
      wild-type residue. The residue is located on the surface of the protein,
      mutation of this residue can disturb interactions with other molecules or
      other parts of the protein.
      """

  @wip
  Scenario: Mutation V100D
    Given the mutation 'V100D'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3A4U . Annotations about this
      protein were obtained from Uniprot entry MCFD2_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a glutamic acid
      at position 100. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was negatively charged, the mutant residue is neutral. The report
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
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "EF-hand 1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "EF-hand-like domain" (
      IPR011992 ). This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: calcium ion binding ( GO:0005509 ).
      More broadly speaking, these GO annotations indicate the domain has a
      function in ion binding ( GO:0043167 ). This residue is part of an
      interpro domain named "EF-HAND 2" ( IPR018249 ). The mutated residue is
      buried in a domain that is important for binding of other molecules. The
      differences between the wild-type and mutant residue might disturb the
      core structure of this domain and thereby affect the binding properties.
      (Note: a DAS-server was used to predict whether this residue is buried or
      not)
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. (Note: a DAS-server was used to predict whether this residue is
      buried or not) The mutant residue introduces a charge in a buried residue
      (in the core of the protein or protein-complex) which can lead to protein
      folding problems. The wild-type and mutant amino acids differ in size.
      The mutant residue is bigger than the wild-type residue. (Note: a
      DAS-server was used to predict whether this residue is buried or not) The
      wild-type residue was buried in the core of the protein (or
      protein-complex). The mutant residue is bigger and probably will not fit.
      The hydrophobicity of the wild-type and mutant residue differs. (Note: a
      DAS-server was used to predict whether this residue is buried or not) The
      mutation will cause loss of hydrophobic interactions in the core of the
      protein (or protein-complex).
      """
