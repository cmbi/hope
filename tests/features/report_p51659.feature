Feature: Report for P51659
  Reports for the sequence P51659

  Background: Setup
    Given the uniprot id 'P51659'

  Scenario: Mutation Y217C
    Given the mutation 'Y217C'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1ZBQ. Annotations about this
      protein were obtained from UniProt entry DHB4_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a methionine at
      position 2303. The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      The size difference between wild-type and mutant residue makes that the
      new residue is not in the correct position to make the same hydrogenbond
      as the original wild-type residue did. The difference in hydrophobicity
      will affect hydrogenbond formation. In both the PDB-file and in the
      PISA-assembly, this residue was found to be involved in a multimer
      contact. The PISA-database contains protein assemblies that are highly
      likely to be biologically relevant. This is a strong indication that the
      residue is indeed in contact with other proteins. The mutation introduces
      a smaller residue at this position. The new residue might be too small to
      make multimer contacts. A more hydrophobic residue is introduced here.
      Any hydrogenbonds that could be made by the wildtype residue to other
      monomers will be lost now and affect the multimeric contacts.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotatedd in
      UniProt as a special region: "(3R)-hydroxyacyl-CoA dehydrogenase". The
      differences in amino acid properties can disturb this region and disturb
      its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue is not conserved. The mutant residue was not
      observed at this position, but residues with properties similar to the
      mutant residue were observed here and therefore the mutation might be not
      damaging.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Modifications' should contain:
      """
      The wild-type residue is predicted (by the NetPhos-DAS server) to be a
      phosphorylation site. Only serine, threonine and tyrosine residues can be
      phosphorylated, mutation into another residue type will disturb this
      modification.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is smaller than the wild-type residue. This will cause a possible
      loss of external interactions. The hydrophobicity of the wild-type and
      new mutant residue differs.
      """

  Scenario: Mutation F90L
    Given the mutation 'F90L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1ZBQ. Annotations about this
      protein were obtained from UniProt entry DHB4_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a phenylalanine into a leucine at
      position 90. The figure below shows the schematic structures of the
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
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in UniProt
      as a special region: (3R)-hydroxyacyl-CoA dehydrogenase . The differences
      in amino acid properties can disturb this region and disturb its
      function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was observed often at this location, but the mutant
      residue was also found here. Therefore, the mutation might occur without
      damaging the protein.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs28943588. . See the ExPASy site about this variant:
      VAR_052309 . The variant is annotated with severity: POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """

  Scenario: Mutation R106H
    Given the mutation 'R106H'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1ZBQ . Annotations about this
      protein were obtained from UniProt entry P51659. See the method page for
      more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arganine into a histidine at
      position 106. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue was positively charged, the mutant residue is neutral. The report
      will evaluate the effect of the mutation on the following features:
      Contacts made by the mutated residue, structural domains in which the
      residue is located, modifications on this residue and known variants for
      this residue. A feature will only be shown when information is available.
      A short conclusion based on just the amino acid properties is shown
      always.  In case a 3D-structure/model is available you will also find
      images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a salt bridge with the Aspartic acid on
      position 115. The difference in charge will disturb the ionic interaction
      made by the original, wild-type residue. According to the PISA-database,
      the mutated residue is involved in a multimer contact. The PISA-database
      contains protein assemblies that are highly likely to be biologically
      relevant. The mutation introduces a smaller residue at this position. The
      new residue might be too small to make multimer contacts. This residue is
      involved in an ionic interaction, which might be important for
      multimerisation. This interaction is lost by this mutation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in UniProt
      as a special region: "(3R)-hydroxyacyl-CoA dehydrogenase". The
      differences in amino acid properties can disturb this region and disturb
      its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was not conserved at all. Mutation of this residue
      might occur without damaging the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Undefined effect." See the ExPASy site about this variant:
      VAR_014872 . The variant is annotated with severity: "POLYMORPHISM".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue will be lost, this can cause
      loss of interactions with other molecules or residues. The wild-type and
      mutant amino acids differ in size. The mutant residue is smaller, this
      might lead to loss of interactions.
      """

  Scenario: Mutation K140N
    Given the mutation 'K140N'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1ZBQ . Annotations about this
      protein were obtained from UniProt entry P51659. See the method page for
      more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a lysine into a asparagine at
      position 140. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue was positively charged, the mutant residue is neutral. The report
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
      The mutation is located within a stretch of residues annotated in UniProt
      as a special region: "(3R)-hydroxyacyl-CoA dehydrogenase". The
      differences in amino acid properties can disturb this region and disturb
      its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was not conserved and the mutant residue was
      observed at this position too. This indicates that the mutation can occur
      without damaging the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Undefined effect." See the ExPASy site about this variant:
      VAR_052310 . The variant is annotated with severity: "POLYMORPHISM".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue will be lost, this can cause
      loss of interactions with other molecules or residues. The wild-type and
      mutant amino acids differ in size. The mutant residue is smaller, this
      might lead to loss of interactions.
      """

  Scenario: Mutation T292S
    Given the mutation 'T292S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1ZBQ . Annotations about this
      protein were obtained from UniProt entry P51659. See the method page for
      more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a serine at
      position 292. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The report
      will evaluate the effect of the mutation on the following features:
      Contacts made by the mutated residue, structural domains in which the
      residue is located, modifications on this residue and known variants for
      this residue. A feature will only be shown when information is available.
      A short conclusion based on just the amino acid properties is shown
      always.  In case a 3D-structure/model is available you will also find
      images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant. The mutation introduces a
      smaller residue at this position. The new residue might be too small to
      make multimer contacts.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a stretch of residues annotated in UniProt
      as a special region: "(3R)-hydroxyacyl- CoA dehydrogenase". The
      differences in amino acid properties can disturb this region and disturb
      its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was not conserved and the mutant residue was
      observed at this position too. This indicates that the mutation can occur
      without damaging the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' should contain:
      """
      The original wild-type residue is annotated in UniProt as being modified
      into a "Phosphothreonine". This modification can be important for protein
      function, mutation into another residue type might disturb the
      modification and consequently the function of the residue.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Undefined effect." See the ExPASy site about this variant:
      VAR_024625 . The variant is annotated with severity: "POLYMORPHISM".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """
