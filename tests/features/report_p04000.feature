Feature: Report for P04000
  Reports for the sequence P04000

  Background: Setup
    Given the uniprot id 'P04000'

  @wip
  Scenario: Mutation W177R
    Given the mutation 'W177R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1F88. More information
      about your protein of interest can be found in UniProt entry: OPSR_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a tryptophan into a arginine at
      position 177. The figure below shows the schematic structures of the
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
      is shown always. In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Asparagine at
      position 94. The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogen bond as the original wild-type residue did. The difference
      in hydrophobicity will affect hydrogen bond formation.
      """
    And the section 'Structure' should contain:
      """
      The residue is located in a region annotated in the UniProt database as a
      transmembrane domain. The wild-type residue was neutral, the mutant
      residue is positively charged. This can disturb the (ionic) interactions
      with the other transmembrane helices. The mutant residue is smaller than
      the wild-type residue. This can disturb either the contacts with the
      other transmembrane domains or with the lipid-membrane. The wild-type
      residue was more hydrophobic than the mutant residue. This can affect the
      hydrophobic interactions within the core of the protein or with the
      membrane lipids.
      """
    And the section 'Conservation' should contain:
      """
      The wildtype residue is 100% conserved at this position. That means that
      mutation into another residue is probably damaging to the structure.
      """
    And the section 'Domains' should contain:
      """
      The mutated residue is located on the surface of a domain with unknown
      function. The residue was not found to be in contact with other domains
      of which the function is known within the used structure. However,
      contact with other molecules or domains is still possible and might be
      affected by this mutation.
      """
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The mutation introduces a charge at this position, this can cause
      repulsion between the mutant residue and neighboring residues. The
      wild-type and new mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and new mutant
      residue differs. The mutation might cause loss of hydrophobic
      interactions with other molecules on the surface of the protein.
      """
