Feature: Report for Q15046
  Reports for the sequence Q15046

  Background: Setup
    Given the uniprot id 'Q15046'

  @wip
  Scenario: Mutation L133H
    Given the mutation 'L133H'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3BJU. More
      information about your protein of interest can be found in UniProt entry:
      SYK_HUMAN .
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a lysine into a histidine at
      position 133. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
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
    And the section 'Structure' should contain:
      """
      In the 3D-structure can be seen that the wild-type residue is located in
      an α-helix. The mutation converts the wild-type residue in a residue that
      does not prefer α-helices as secondary structure.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue is not conserved, however, the mutant residue was
      not found at this position in other homologous sequences. This indicates
      that the mutation might be damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Charcot-Marie-Tooth disease recessive intermediate type B
      (CMTRIB) [MIM:613641]. See the ExPASy site about this variant:
      VAR_064911. The variant is annotated with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein. The mutant residue is bigger and
      probably will not fit. The hydrophobicity of the wild-type and new mutant
      residue differs. The mutation will cause loss of hydrophobic interactions
      in the core of the protein.
      """

  @wip
  Scenario: Mutation I302M
    Given the mutation 'I302M'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3BJU. More
      information about your protein of interest can be found in UniProt entry:
      SYK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a isoleucine into a methionine at
      position 302. The figure below shows the schematic structures of the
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
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wildtype was found very often at this position, whereas the mutant
      residue was not observed here. Other residue types with properties
      similar to the mutant residue were found here. This indicates that the
      mutation might occur without damaging the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Charcot-Marie-Tooth disease recessive intermediate type B
      (CMTRIB) [MIM:613641]. See the ExPASy site about this variant: VAR_064912
      . The variant is annotated with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The residue is located on
      the surface of the protein, mutation of this residue can disturb
      interactions with other molecules or other parts of the protein.
      """

  @wip
  Scenario: Mutation G179A
    Given the mutation 'G179A'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3BJU. More
      information about your protein of interest can be found in UniProt entry:
      SYK_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a alanine at
      position 179. The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant. The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions. A more hydrophobic residue is introduced here. Any
      hydrogenbonds that could be made by the wildtype residue to other
      monomers will be lost now and affect the multimeric contacts.
      """
    And the section 'Structure' should contain:
      """
      The wild-type residue is a glycine, the most flexible of all residues.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The residue was 100% conserved here. Mutation into another residue type
      might be damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "Nucleic acid binding,
      OB-fold, tRNA/helicase-type" (IPR004365), which has function
      GO-annotations binding. This residue is part of an interpro domain named
      "Aminoacyl-tRNA synthetase, class II (D/K/N)-like" (IPR018150), which has
      function GO-annotations binding, ligase activity, nucleotide binding,
      cytoplasm, tRNA aminoacylation for protein translation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_052640 . The variant is annotated with severity: POLYMORPHISM.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein (or protein-complex). The mutant residue is
      bigger and probably will not fit. The torsion angles for this residue are
      unusual. Only glycine is flexible enough to make these torsion angles,
      mutation into another residue will force the local backbone into an
      incorrect conformation and will disturb the local structure.
      """
