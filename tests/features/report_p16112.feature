Feature: Report for P16112
  Reports for the sequence P16112

  Background: Setup
    Given the uniprot id 'P16112'

  @wip
  Scenario: Mutation V2303M
    Given the mutation 'V2303M'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown.
      However, HOPE is able to build a model of your protein of interest
      based on a homologous structure. The model will be built using the
      Yasara & WHAT IF Twinset. Structural information was collected using
      information from WHAT IF Web services, the UniProt database, and a
      series of DAS-servers. As a possible modelling template, HOPE identified
      PDB: 1TDQ. More information about your protein of interest can be
      found in UniProt entry: PGCA_HUMAN. See the method page for more
      information.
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
      interactions.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in UniProt as: C-type
      lectin . The mutation introduces an amino acid with different properties,
      which can disturb this domain and abolish its function. The mutation is
      located within a stretch of residues annotated in UniProt as a special
      region: G3 . The differences in amino acid properties can disturb this
      region and disturb its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue was not among the residue types observed at this position in
      other, homologous sequences which might indicate that the mutation is
      possibly damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named C-Type Lectin-Like (
      IPR016186 ). This residue is part of an interpro domain named C-Type
      Lectin Fold ( IPR016187 ). This residue is part of an interpro domain
      named C-Type Lectin, Conserved Site ( IPR018378 ). This residue is part
      of an interpro domain named C-Type Lectin ( IPR001304 ).

      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Osteochondritis dissecans short stature and early-onset
      osteoarthritis (OD) [MIM:165800] . See the ExPASy site about this
      variant: VAR_063765 . The variant is annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """
