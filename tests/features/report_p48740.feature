Feature: Report for P48740
  Reports for the sequence P48740

  Background: Setup
    Given the uniprot id 'P48740'

  @wip
  Scenario: Mutation G687R
    Given the mutation 'G687R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZJK. More
      information about your protein of interest can be found in UniProt entry:
      P48740.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 687. The figure below shows the schematic structures of the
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
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as:
      Peptidase S1. The mutation introduces an amino acid with different
      properties here which can disturb this domain and abolish its function.
      The wild-type residue was a glycine, the most flexible residue of all.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The residue was very conserved at this position. The mutant residue was
      not observed here. This indicates that the mutation can be probably
      damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      The mutation is located in a region with known splice variants, described
      as: In isoform 2 and isoform 4. , In isoform 3. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutation introduces a charge at this position, this can cause
      repulsion between the mutant residue and neighboring residues. The
      wild-type and new mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein. The torsion angles
      for this residue are unusual. Only glycine is flexible enough to make
      these torsion angles, mutation into another residue will force the local
      backbone into an incorrect conformation and will disturb the local
      structure.
      """

  @wip
  Scenario: Mutation T21I
    Given the mutation 'T21I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB-file: 1ZJK . More
      information about your protein of interest can be found in UniProt entry
      P48740.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a isoleucine at
      position 21. The figure below shows the schematic structures of the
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
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as: "CUB
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function. The mutation is
      located within a stretch of residues annotated in UniProt as a special
      region: "Interaction with FCN2 ; Homodimerization ; Interaction with
      MBL2". The differences in amino acid properties can disturb this region
      and disturb its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was observed often at this position, but the mutant
      residue was found too. This indicates that the mutation can occur without
      damaging the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_051831 . The variant is annotated with severity: POLYMORPHISM. The
      mutation is located in a region with known splice variants, described as:
      In isoform 4. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger, this might lead to bumps. The hydrophobicity of the wild-type
      and mutant residue differs. The mutation introduces a more hydrophobic
      residue at this position. This can result in loss of hydrogenbonds and/or
      disturb correct folding.
      """

  @wip
  Scenario: Mutation V568A
    Given the mutation 'V568A'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZJK . More
      information about your protein of interest can be found in UniProt entry:
      P48740.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a alanine at
      position 568. The figure below shows the schematic structures of the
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
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as:
      "Peptidase S1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was observed often at this position. The mutant
      residue was not found here but residue types with similar properties have
      been found here incidating that the mutation could occur without damaging
      the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named: Peptidase S1/S6,
      chymotrypsin/Hap (IPR001254), which has function GO-annotations
      hydrolase activity, proteolysis.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect . See the ExPASy site about this variant:
      VAR_051832 . The variant is annotated with severity: POLYMORPHISM. The
      mutation is located in a region with known splice variants, described as:
      In isoform 2 and isoform 4. , "In isoform 3. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein (or protein-complex).
      """

  @wip
  Scenario: Mutation G679R
    Given the mutation 'G679R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1ZJK. More
      information about your protein of interest can be found in UniProt entry:
      P48740.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 679. The figure below shows the schematic structures of the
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
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as:
      "Peptidase S1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function. The
      wild-type residue is a glycine, the most flexible of all residues. This
      flexibility might be necessary for the protein's function. Mutation of
      this glycine can abolish this function.
      """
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
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Undefined effect. See the ExPASy site about this variant:
      VAR_051833 . The variant is annotated with severity: POLYMORPHISM. The
      mutation is located in a region with known splice variants, described as:
      In isoform 2 and isoform 4. , In isoform 3. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutant residue introduces a charge in a buried residue (in the
      core of the protein or protein-complex) which can lead to protein folding
      problems. The wild-type and mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein (or protein-complex). The mutant
      residue is bigger and probably will not fit.
      """
