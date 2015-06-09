Feature: Report for P46527
  Reports for the sequence P46527

  Background: Setup
    Given the uniprot id 'P46527'

  @wip
  Scenario: Mutation P69L
    Given the mutation 'P69L'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1JSU. Annotations about this
      protein were obtained from UniProt entry CDN1B_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a proline into a leucine at
      position 69. The figure below shows the schematic structures of the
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
      In the PDB file used for this analysis the mutated residue is involved in
      a multimer contact. (Note that PDB files sometimes contain
      crystallographic contacts that are not biolgically relevant.) The
      mutation introduces a bigger residue at this position, this can disturb
      the multimeric interactions.
      """
    And the section 'Structure' should contain:
      """
      The wild-type residue is a proline. Prolines are known to be very rigid
      and therefore induce a special backbone conformation which might be
      required at this position. The mutation can disturb this special
      conformation.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue is very conserved at this position. The mutant
      residue was not observed. This indicates that the mutation can be
      damaging to the structure.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Cyclin-dependent kinase
      inhibitor ( IPR003175 ). This domain is annotated with the following
      Gene-Ontology (GO) terms to indicate its function: cyclin-dependent
      protein kinase inhibitor activity ( GO:0004861 ). More broadly speaking,
      these GO annotations indicate the domain has a function in enzyme
      inhibitor activity ( GO:0004857 ). kinase regulator activity ( GO:0019207
      ). The mutated residue is located in a domain that is important for the
      main activity of the protein. The residue is located on the surface and
      was not found to be in contact with other domains of which the function
      is known. However, contacts with other molecules or domains is possible
      and might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Undefined effect." See the ExPASy site about this variant:
      VAR_064429 . The severity of this variant is unknown.
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """
