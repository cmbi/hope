Feature: Report for Q96NY8
  Reports for the sequence Q96NY8

  Background: Setup
    Given the uniprot id 'Q96NY8'

  @wip
  Scenario: Mutation T185M
    Given the mutation 'T185M'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB-file 4frw. Annotations about this
      protein were obtained from UniProt entry Q96NY8.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a methionine at
      position 185. The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Valine on position
      187. The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogenbond formation. The wildtype residue
      forms a hydrogen bond with the Proline on position 220. The size
      difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogenbond as
      the original wild-type residue did. The difference in hydrophobicity will
      affect hydrogenbond formation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Ig-like C2-type 1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was conserved but other residue types have been
      observed here too. The mutant residue or another residue with similar
      properties was not found at this position. The mutation will therefore
      probably be damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "Immunoglobulin-like" (
      IPR007110 ). Immunoglobulin(-like) domains are involved in a wide variety
      of functions which usually requires interaction of the intact domain with
      another protein/molecule. A mutation in such a domain could disturb this
      interaction. This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: protein binding ( GO:0005515 ). More
      broadly speaking, these GO annotations indicate the domain has a function
      in binding ( GO:0005488 ). This residue is part of an interpro domain
      named "CD80-like, immunoglobulin C2-set" ( IPR013162 ). This residue is
      part of an interpro domain named "Immunoglobulin-like fold" ( IPR013783
      ). Immunoglobulin(-like) domains are involved in a wide variety of
      functions which usually requires interaction of the intact domain with
      another protein/molecule. A mutation in such a domain could disturb this
      interaction. The mutated residue is located on the surface of a domain
      that is important for binding of other molecules. The differences between
      the wild-type and mutant residue might disturb the interaction with these
      other molecules.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Ectodermal dysplasia-syndactyly syndrome type 1 (EDSS1)
      [MIM:613573]" See the ExPASy site about this variant: VAR_064189 . The
      variant is annotated with severity: "DISEASE".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and new mutant amino acids differ in size. The mutant
      residue is bigger than the wild-type residue. The residue is located on
      the surface of the protein, mutation of this residue can disturb
      interactions with other molecules or other parts of the protein. The
      hydrophobicity of the wild-type and new mutant residue differs.
      """

  @wip
  Scenario: Mutation R284Q
    Given the mutation 'R284Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      Uniprot database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB-file 4FOM. Annotations about this
      protein were obtained from UniProt entry Q96NY8.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a methionine at
      position 185. The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Aspartic acid on
      position 286. The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogenbond as the original wild-type residue did. The wildtype
      residue forms a salt bridge with the Aspartic acid on position 286. The
      difference in charge will disturb the ionic interaction made by the
      original, wild-type residue. According to the PISA-database, the mutated
      residue is involved in a multimer contact. The PISA-database contains
      protein assemblies that are highly likely to be biologically relevant.
      The mutation introduces a smaller residue at this position. The new
      residue might be too small to make multimer contacts. This residue is
      involved in an ionic interaction, which might be important for
      multimerisation. This interaction is lost by this mutation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Ig-like C2-type 2". The mutation introduces an amino acid with different
      properties here which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue was conserved but other residue types have been
      observed here too. The mutant residue or another residue with similar
      properties was not found at this position. The mutation will therefore
      probably be damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      new mutant amino acids differ in size. The mutant residue is smaller than
      the wild-type residue. This will cause a possible loss of external
      interactions.
      """

  @wip
  Scenario: Mutation F53L
    Given the mutation 'F53L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a phenylalanine into a leucine at
      position 53. The figure below shows the schematic structures of the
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
      The mutated residue is located very close to a residue that makes a
      cysteine bond. This cysteine bond itself is not mutated but could be
      affected by the mutation located in its vicinity.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as:
      "Ig-like V-type 1". The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue occurs often at this position but is not conserved.
      The mutant residue was also found at this position. This indicates that
      the mutation can occur without damaging the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named "Immunoglobulin subtype
      2" ( IPR003598 ). Immunoglobulin(-like) domains are involved in a wide
      variety of functions which usually requires interaction of the intact
      domain with another protein/molecule. A mutation in such a domain could
      disturb this interaction. This residue is part of an interpro domain
      named "Immunoglobulin subtype" ( IPR003599 ). Immunoglobulin(-like)
      domains are involved in a wide variety of functions which usually
      requires interaction of the intact domain with another protein/molecule.
      A mutation in s uch a domain could disturb this interaction. This residue
      is part of an interpro domain named "Immunoglobulin-like" ( IPR007110 ).
      Immunoglobulin(-like) domains are involved in a wide variety of functions
      which usually requires interaction of the intact domain with another
      protein/molecule. A mutation in such a domain could disturb this
      interaction. This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: protein binding ( GO:0005515 ). More
      broadly speaking, these GO annotations indicate the domain has a function
      in binding ( GO:0005488 ). This residue is part of an interpro domain
      named "Immunoglobulin V-set" ( IPR013106 ). Immunoglobulin(-like) domains
      are involved in a wide variety of functions which usually requires
      interaction of the intact domain with another protein/molecule. A
      mutation in such a domain could disturb this interaction. This residue is
      part of an interpro domain named "Immunoglobulin-like fold" ( IPR013783
      ). Immunoglobulin(-like) domains are involved in a wide variety of
      functions which usually requires interaction of the intact domain with
      another protein/molecule. A mutation in such a domain could disturb this
      interaction. The mutated residue is located on the surface of a domain
      that is important for binding of other molecules. The differences between
      the wild-type and mutant residue might disturb the interaction with these
      other molecules.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Undefined effect." See the ExPASy site about this variant:
      VAR_034669 . The variant is annotated with severity: "POLYMORPHISM".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions.
      """
