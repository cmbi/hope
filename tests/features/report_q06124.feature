Feature: Report for Q06124
  Reports for the sequence Q06124

  Background: Setup
    Given the uniprot id 'Q06124'

  @wip
  Scenario: Mutation D61Y
    Given the mutation 'D61Y'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a tryptophan
      at position 61. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was negatively charged, the mutant residue is neutral. The mutant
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
      The wildtype residue forms a hydrogen bond with the Lysine on position
      366. The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogenbond formation. The wildtype residue
      forms a salt bridge with the Arginine on position 362. The wildtype
      residue forms a salt bridge with the Lysine on position 366. The wildtype
      residue forms a salt bridge with the Arginine on position 469. The
      difference in charge will disturb the ionic interaction made by the
      original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Juvenile myelomonocytic leukemia (JMML) [MIM:607785]. See
      the ExPASy site about this variant: VAR_015992 . The variant is annotated
      with severity: DISEASE.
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

  @wip
  Scenario: Mutation D51G
    Given the mutation 'D51G'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a glycine
      at position 61. The figure below shows the schematic structures of the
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
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Lysine on position
      366. The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogenbond formation. The wildtype residue
      forms a salt bridge with the Arginine on position 362. The wildtype
      residue forms a salt bridge with the Lysine on position 366. The wildtype
      residue forms a salt bridge with the Arginine on position 469. The
      difference in charge will disturb the ionic interaction made by the
      original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function. The mutation
      introduces a glycine at this position. Glycines are very flexible and can
      disturb the required rigidity of the protein at this position.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Noonan syndrome type 1 (NS1) [MIM:163950]" See the ExPASy
      site about this variant: VAR_015603 . The variant is annotated with
      severity: "DISEASE".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation. The wild-type and mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. The mutation will cause an
      empty space in the core of the protein. The hydrophobicity of the
      wild-type and mutant residue differs. The mutation will cause loss of
      hydrogenbonds in the core of the protein and as a result disturb correct
      folding.
      """

  @wip
  Scenario: Mutation D61V
    Given the mutation 'D61V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a valine
      at position 61. The figure below shows the schematic structures of the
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
      residue. A feature will only be shown when information is available. A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Lysine on position
      366. The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogenbond formation. The wildtype residue
      forms a salt bridge with the Arginine on position 362. The wildtype
      residue forms a salt bridge with the Lysine on position 366. The wildtype
      residue forms a salt bridge with the Arginine on position 469. The
      difference in charge will disturb the ionic interaction made by the
      original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Juvenile myelomonocytic leukemia (JMML) [MIM:607785]" See
      the ExPASy site about this variant: VAR_015991 . The variant is annotated
      with severity: "DISEASE".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation. The wild-type and mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. The mutation will cause an
      empty space in the core of the protein. The hydrophobicity of the
      wild-type and mutant residue differs. The mutation will cause loss of
      hydrogenbonds in the core of the protein and as a result disturb correct
      folding.
      """

  @wip
  Scenario: Mutation D61N
    Given the mutation 'D61N'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a aspartic acid into a asparagine
      at position 61. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The wild-type residue was negatively charged, the mutant residue is
      neutral. The report will evaluate the effect of the mutation on the
      following features: Contacts made by the mutated residue, structural
      domains in which the residue is located, modifications on this residue
      and known variants for this residue. A feature will only be shown when
      information is available. A short conclusion based on just the amino acid
      properties is shown always.  In case a 3D-structure/model is available
      you will also find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Lysine on position
      366. The wildtype residue forms a salt bridge with the Arginine on
      position 362. The wildtype residue forms a salt bridge with the Lysine on
      position 366. The wildtype residue forms a salt bridge with the Arginine
      on position 469. The difference in charge will disturb the ionic
      interaction made by the original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome type 1 (NS1) [MIM:163950]. See the ExPASy
      site about this variant: VAR_015604 . The variant is annotated with
      severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation.
      """

  @wip
  Scenario: Mutation A72T
    Given the mutation 'A72T'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a threonine at
      position 72. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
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
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Juvenile myelomonocytic leukemia (JMML) [MIM:607785]. See
      the ExPASy site about this variant: VAR_015996 . The variant is annotated
      with severity: DISEASE.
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

  @wip
  Scenario: Mutation A72V
    Given the mutation 'A72V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a valine at
      position 72. The figure below shows the schematic structures of the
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
       The mutation is located within a domain, annotated in Uniprot as: "SH2
       1". The mutation introduces an amino acid with different properties,
       which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Juvenile myelomonocytic leukemia (JMML) [MIM:607785]. See
      the ExPASy site about this variant: VAR_015997 . The variant is annotated
      with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit.
      """

  @wip
  Scenario: Mutation A72S
    Given the mutation 'A72S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a serine at
      position 72. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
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
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome type 1 (NS1) [MIM:163950]. See the ExPASy
      site about this variant: VAR_015608 . The variant is annotated with
      severity: DISEASE.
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

  @wip
  Scenario: Mutation A72G
    Given the mutation 'A72G'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a alanine into a glycine at
      position 72. The figure below shows the schematic structures of the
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
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function. The mutation
      introduces a glycine at this position. Glycines are very flexible and can
      disturb the required rigidity of the protein at this position.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome type 1 (NS1) [MIM:163950]. See the ExPASy
      site about this variant: VAR_015607 . The variant is annotated with
      severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein. The hydrophobicity of the wild-type and
      mutant residue differs. The mutation will cause loss of hydrophobic
      interactions in the core of the protein.
      """

  @wip
  Scenario: Mutation T73I
    Given the mutation 'T73I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a isoleucine at
      position 73. The figure below shows the schematic structures of the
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
      Residue forms a hydrogen bond with the Glutamic acid on position 76. The
      size difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The difference in hydrophobicity will
      affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome type 1 (NS1) [MIM:163950]. See the ExPASy
      site about this variant: VAR_015609 . The variant is annotated with
      severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit. The hydrophobicity of the wild-type and mutant residue differs.
      The mutation will cause loss of hydrogenbonds in the core of the protein
      and as a result disturb correct folding.
      """

  @wip
  Scenario: Mutation E76K
    Given the mutation 'E76K'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic into a lysine at
      position 76. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue. The wild-type
      residue was negatively charged, the mutant residue is positively charged.
      The mutant residue is more hydrophobic than the wild-type residue. The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always.  In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a salt bridge with the Arginine on position
      265. The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Your mutant residue was not
      among the other residue types observed at this position in other,
      homologous proteins. However, residues that have some properties in
      common with your mutated residue were observed. This means that in some
      rare cases your mutation might occur without damaging the protein. Your
      mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Juvenile myelomonocytic leukemia (JMML) [MIM:607785]. See
      the ExPASy site about this variant: VAR_016000 . The variant is annotated
      with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is reversed by this
      mutation, this can cause repulsion between residues in the protein core.
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit.
      """

  @wip
  Scenario: Mutation E76Q
    Given the mutation 'E76Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic into a glutamic acid at
      position 76. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The wild-type residue was negatively charged, the mutant residue is
      positively charged.  The report will evaluate the effect of the mutation
      on the following features: Contacts made by the mutated residue,
      structural domains in which the residue is located, modifications on this
      residue and known variants for this residue. A feature will only be shown
      when information is available. A short conclusion based on just the amino
      acid properties is shown always.  In case a 3D-structure/model is
      available you will also find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a salt bridge with the Arginine on position
      265. The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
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
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      A mutation to "Valine" was found at this position. This variant differs
      from your mutation but can still be interesting. See the ExPASy site
      about this variant: VAR_016001 . A mutation to "Lysine" was found at this
      position. This variant differs from your mutation but can still be
      interesting. See the ExPASy site about this variant: VAR_016000 . A
      mutation to "Glycine" was found at this position. This variant differs
      from your mutation but can still be interesting. See the ExPASy site
      about this variant: VAR_015999 . A mutation to "Alanine" was found at
      this position. This variant differs from your mutation but can still be
      interesting. See the ExPASy site about this variant: VAR_015998 . A
      mutation to "Aspartic acid" was found at this position. This variant
      differs from your mutation but can still be interesting. See the ExPASy
      site about this variant: VAR_015610 .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation.
      """

  @wip
  Scenario: Mutation E76G
    Given the mutation 'E76G'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic into a glycine at
      position 76. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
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
      The wildtype residue forms a salt bridge with the Arginine on position
      265. The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function. The mutation
      introduces a glycine at this position. Glycines are very flexible and can
      disturb the required rigidity of the protein at this position.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Juvenile myelomonocytic leukemia (JMML) [MIM:607785]" See
      the ExPASy site about this variant: VAR_015999 . The variant is annotated
      with severity: "DISEASE".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation. The wild-type and mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. The mutation will cause an
      empty space in the core of the protein. The hydrophobicity of the
      wild-type and mutant residue differs. The mutation will cause loss of
      hydrogenbonds in the core of the protein and as a result disturb correct
      folding.
      """

  @wip
  Scenario: Mutation E76A
    Given the mutation 'E76A'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic into a alanine at
      position 76. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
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
      The wildtype residue forms a salt bridge with the Arginine on position
      265. The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Juvenile myelomonocytic leukemia (JMML) [MIM:607785]. See
      the ExPASy site about this variant: VAR_015998 . The variant is annotated
      with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation. The wild-type and mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. The mutation will cause an
      empty space in the core of the protein. The hydrophobicity of the
      wild-type and mutant residue differs. The mutation will cause loss of
      hydrogenbonds in the core of the protein and as a result disturb correct
      folding.
      """

  @wip
  Scenario: Mutation E76V
    Given the mutation 'E76V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic into a valine at
      position 76. The figure below shows the schematic structures of the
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
      The wildtype residue forms a salt bridge with the Arginine on position
      265. The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Juvenile myelomonocytic leukemia (JMML) [MIM:607785]. See
      the ExPASy site about this variant: VAR_016001 . The variant is annotated
      with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the buried wild-type residue is lost by this
      mutation. The wild-type and mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. The mutation will cause an
      empty space in the core of the protein. The hydrophobicity of the
      wild-type and mutant residue differs. The mutation will cause loss of
      hydrogenbonds in the core of the protein and as a result disturb correct
      folding.
      """

  @wip
  Scenario: Mutation E76D
    Given the mutation 'E76D'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic into a aspartic acid at
      position 76. The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a salt bridge with the Arginine on position
      265.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome type 1 (NS1) [MIM:163950]. See the ExPASy
      site about this variant: VAR_015610 . The variant is annotated with
      severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein.
      """

  @wip
  Scenario: Mutation L77V
    Given the mutation 'L77V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a leucine into a valine at
      position 77. The figure below shows the schematic structures of the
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
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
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

  @wip
  Scenario: Mutation Y63C
    Given the mutation 'Y63C'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tryptophan into a cysteine at
      position 63. The figure below shows the schematic structures of the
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
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The size difference between wild-type and mutant residue makes that the
      new residue is not in the correct position to make the same hydrogenbond
      as the original wild-type residue did. The difference in hydrophobicity
      will affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "SH2
      1". The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein. Your mutant residue is
      located near a highly conserved position.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' should contain:
      """
      The original wild-type residue is annotated in Uniprot as being modified
      into a "Phosphotyrosine". This modification can be important for protein
      function, mutation into another residue type might disturb the
      modification and consequently the function of the residue.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome type 1 (NS1) [MIM:163950]. See the ExPASy
      site about this variant: VAR_015606 . The variant is annotated with
      severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein. The hydrophobicity of the wild-type and
      mutant residue differs. The mutation will cause loss of hydrogenbonds in
      the core of the protein and as a result disturb correct folding.
      """

  @wip
  Scenario: Mutation Y279C
    Given the mutation 'Y279C'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tryptophan into a cysteine at
      position 279. The figure below shows the schematic structures of the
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
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The residue forms a hydrogen bond with the Serine on position 464. The
      size difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The difference in hydrophobicity will
      affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Tyrosine-protein phosphatase". The mutation introduces an amino acid
      with different properties here which can disturb this domain and abolish
      its function.
      """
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
      This residue is part of an interpro domain named "Protein-tyrosine
      phosphatase, receptor/non-receptor type" ( IPR000242 ). This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: protein tyrosine phosphatase activity ( GO:0004725 ). More
      broadly speaking, these GO annotations indicate the domain has a function
      in hydrolase activity ( GO:0016787 ). This residue is part of an interpro
      domain named "Protein-tyrosine phosphatase, non-receptor type-6, -11" (
      IPR012152 ). This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: protein tyrosine phosphatase
      activity ( GO:0004725 ). More broadly speaking, these GO annotations
      indicate the domain has a function in hydrolase activity ( GO:0016787 ).
      The mutated residue is located in a domain that is important for the main
      activity of the protein. The residue is located on the surface and was
      not found to be in contact with other domains of which the function is
      known. However, contacts with other molecules or domains is possible and
      might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: LEOPARD syndrome type 1 (LEOPARD1) [MIM:151100] ; Noonan
      syndrome type 1 (NS1) [MIM:163950]. See the ExPASy site about this
      variant: VAR_015614 . The variant is annotated with severity: DISEASE.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs.
      """

  @wip
  Scenario: Mutation S502T
    Given the mutation 'S502T'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a serine into a threonine at
      position 279. The figure below shows the schematic structures of the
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
      The residue forms a hydrogen bond with the Glutamic acid on position 76.
      The size difference between wild-type and mutant residue makes that the
      new residue is not in the correct position to make the same hydrogenbond
      as the original wild-type residue did.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Tyrosine-protein phosphatase". The mutation introduces an amino acid
      with different properties, which can disturb this domain and abolish its
      function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Noonan syndrome type 1 (NS1) [MIM:163950]. See the ExPASy
      site about this variant: VAR_015623 . The variant is annotated with
      severity: DISEASE. The mutation is located in a region with known
      splice variants, described as: In isoform 3..
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein (or protein-complex). The mutant residue is
      bigger and probably will not fit.
      """

  @wip
  Scenario: Mutation S502A
    Given the mutation 'S502A'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a serine into a threonine at
      position 279. The figure below shows the schematic structures of the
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
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      Residue forms a hydrogen bond with the Glutamic acid on position 76. The
      size difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The difference in hydrophobicity will
      affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Tyrosine-protein phosphatase". The mutation introduces an amino acid
      with different properties, which can disturb this domain and abolish its
      function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      A mutation to "Threonine" was found at this position. This variant
      differs from your mutation but can still be interesting. See the ExPASy
      site about this variant: VAR_015623 . The mutation is located in a region
      with known splice variants, described as: "In isoform 3.".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. The mutation will cause an empty
      space in the core of the protein (or protein-complex). The hydrophobicity
      of the wild-type and mutant residue differs. The mutation will cause loss
      of hydrogenbonds in the core of the protein (or protein-complex) and as a
      result disturb correct folding.
      """

  @wip
  Scenario: Mutation S502L
    Given the mutation 'S502L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a serine into a threonine at
      position 279. The figure below shows the schematic structures of the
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
      residue. A feature will only be shown when information is available.  A
      short conclusion based on just the amino acid properties is shown always.
      In case a 3D-structure/model is available you will also find images and
      animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The residue forms a hydrogen bond with the Glutamic acid on position 76.
      The size difference between wild-type and mutant residue makes that the
      new residue is not in the correct position to make the same hydrogenbond
      as the original wild-type residue did. The difference in hydrophobicity
      will affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Tyrosine-protein phosphatase". The mutation introduces an amino acid
      with different properties, which can disturb this domain and abolish its
      function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      A mutation to "Threonine" was found at this position. This variant
      differs from your mutation but can still be interesting. See the ExPASy
      site about this variant: VAR_015623 . The mutation is located in a region
      with known splice variants, described as: "In isoform 3.".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein (or protein-complex). The mutant residue is
      bigger and probably will not fit. The hydrophobicity of the wild-type and
      mutant residue differs. The mutation will cause loss of hydrogenbonds in
      the core of the protein (or protein-complex) and as a result disturb
      correct folding.
      """

  @wip
  Scenario: Mutation G503R
    Given the mutation 'G503R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 503. The figure below shows the schematic structures of the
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
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Tyrosine-protein phosphatase". The mutation introduces an amino acid
      with different properties, which can disturb this domain and abolish its
      function. The wild-type residue is a glycine, the most flexible of all
      residues. This flexibility might be necessary for the protein's function.
      Mutation of this glycine can abolish this function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Juvenile myelomonocytic leukemia (JMML) [MIM:607785]. See
      the ExPASy site about this variant: VAR_016003 . The variant is annotated
      with severity: DISEASE. The mutation is located in a region with known
      splice variants, described as: In isoform 3..
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutant residue introduces a charge in a buried residue (in the
      core of the protein or protein-complex) which can lead to protein folding
      problems. The wild-type and mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein (or protein-complex). The mutant
      residue is bigger and probably will not fit. The torsion angles for this
      residue are unusual. Only glycine is flexible enough to make these
      torsion angles, mutation into another residue will force the local
      backbone into an incorrect conformation and will disturb the local
      structure.
      """

  @wip
  Scenario: Mutation G503L
    Given the mutation 'G503L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a leucine at
      position 503. The figure below shows the schematic structures of the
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
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Tyrosine-protein phosphatase". The mutation introduces an amino acid
      with different properties, which can disturb this domain and abolish its
      function. The wild-type residue is a glycine, the most flexible of all
      residues. This flexibility might be necessary for the protein's function.
      Mutation of this glycine can abolish this function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      A mutation to "Arginine" was found at this position. This variant differs
      from your mutation but can still be interesting. See the ExPASy site
      about this variant: VAR_016003 . A mutation to "Alanine" was found at
      this position. This variant differs from your mutation but can still be
      interesting. See the ExPASy site about this variant: VAR_016002 . The
      mutation is located in a region with known splice variants, described as:
      "In isoform 3.".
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

  @wip
  Scenario: Mutation G503E
    Given the mutation 'G503E'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a glutamic acid at
      position 503. The figure below shows the schematic structures of the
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
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Tyrosine-protein phosphatase". The mutation introduces an amino acid
      with different properties, which can disturb this domain and abolish its
      function. The wild-type residue is a glycine, the most flexible of all
      residues. This flexibility might be necessary for the protein's function.
      Mutation of this glycine can abolish this function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      A mutation to "Arginine" was found at this position. This variant differs
      from your mutation but can still be interesting. See the ExPASy site
      about this variant: VAR_016003 . A mutation to "Alanine" was found at
      this position. This variant differs from your mutation but can still be
      interesting. See the ExPASy site about this variant: VAR_016002 . The
      mutation is located in a region with known splice variants, described as:
      "In isoform 3.".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutant residue introduces a charge in a buried residue (in the
      core of the protein or protein-complex) which can lead to protein folding
      problems. The wild-type and mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The wild-type residue was
      buried in the core of the protein (or protein-complex). The mutant
      residue is bigger and probably will not fit. The torsion angles for this
      residue are unusual. Only glycine is flexible enough to make these
      torsion angles, mutation into another residue will force the local
      backbone into an incorrect conformation and will disturb the local
      structure.
      """

  @wip
  Scenario: Mutation T468M
    Given the mutation 'T468M'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 2SHP. Annotations about this
      protein were obtained from Uniprot entry PTN11_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a methionine at
      position 468. The figure below shows the schematic structures of the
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
      In the 3D-structure can be seen that the wild-type residue has
      interactions with a ligand annotated as: CAT . The difference in
      properties between wild-type and mutation can easily cause loss of
      interactions with the ligand. Because ligand binding is often important
      for the protein's function, this function might be disturbed by this
      mutation. Residue forms a hydrogen bond with the Glycine on position 468
      The size difference between wild-type and mutant residue makes that the
      new residue is not in the correct position to make the same hydrogenbond
      as the original wild-type residue did. The difference in hydrophobicity
      will affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Tyrosine-protein phosphatase". The mutation introduces an amino acid
      with different properties, which can disturb this domain and abolish its
      function.
      """
    And the section 'Conservation' is not included
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "LEOPARD syndrome type 1 (LEOPARD1) [MIM:151100]" See the
      ExPASy site about this variant: VAR_015621 . The variant is annotated
      with severity: "DISEASE". The mutation is located in a region with known
      splice variants, described as: "In isoform 3.".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein (or protein-complex). The mutant residue is
      bigger and probably will not fit. The hydrophobicity of the wild-type and
      mutant residue differs. The mutation will cause loss of hydrogenbonds in
      the core of the protein (or protein-complex) and as a result disturb
      correct folding.
      """
