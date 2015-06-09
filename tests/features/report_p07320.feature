Feature: Report for P07320
  Reports for the sequence P07320

  Background: Setup
    Given the uniprot id 'P07320'

  Scenario: Mutation W43R
    Given the mutation 'W43R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1HK0. Annotations about this
      protein were obtained from UniProt entry CRGD_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tryptophan into a arginine at
      position 43. The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black. Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue. The wild-type
      residue was neutral, the mutant residue is positively charged. The
      wild-type residue is more hydrophobic than the mutant residue. The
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
      The wild-type residue forms a hydrogen bond with: glycine at position
      2, The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogen bond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogen bond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as:
      Beta/gamma crystallin 'Greek key' 2 . The mutation introduces an amino
      acid with different properties, which can disturb this domain and
      abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Gamma-Crystallin-Related
      ( IPR011024 ).  This residue is part of an interpro domain named
      Beta/gamma Crystallin ( IPR001064 ).  The residue is buried in the core
      of a domain. The differences between the wild-type and mutant residue
      might disturb the core structure of this domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Cataract 4, multiple types (CTRCT4) [MIM:115700] .  See the
      ExPASy site about this variant: VAR_064829 .  The variant is annotated
      with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The mutant residue introduces a charge in a buried residue which
      can lead to protein folding problems.  The wild-type and mutant amino
      acids differ in size.  The mutant residue is smaller than the wild-type
      residue.  The mutation will cause an empty space in the core of the
      protein.  The hydrophobicity of the wild-type and mutant residue differs.
      The mutation will cause loss of hydrophobic interactions in the core of
      the protein.
      """

  Scenario: Mutation M102V
    Given the mutation 'M102V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1HK0. Annotations about this
      protein were obtained from UniProt entry CRGD_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a methionine into a valine at
      position 102. The figure below shows the schematic structures of the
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
      The mutation is located within a domain, annotated in UniProt as:
      Beta/gamma crystallin 'Greek key' 3 . The mutation introduces an amino
      acid with different properties, which can disturb this domain and abolish
      its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Your mutant residue is among
      the other residue types that have been observed at this position in
      homologous sequences. This means that this mutation can occur at this
      position and is probably not damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Gamma-Crystallin-Related
      ( IPR011024 ).  This residue is part of an interpro domain named
      Beta/gamma Crystallin ( IPR001064 ).  The mutated residue is located on
      the surface of a domain with unknown function. The residue was not found
      to be in contact with other domains of which the function is known within
      the used structure. However, contact with other molecules or domains is
      still possible and might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: None . See the ExPASy site about this variant: VAR_021146 .
      The variant is annotated with severity: POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """
