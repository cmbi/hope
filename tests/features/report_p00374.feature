Feature: Report for P00374
  Reports for the sequence P00374

  Background: Setup
    Given the uniprot id 'P00374'

  Scenario: Mutation L80F
    Given the mutation 'L80F'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 3FS6 . Annotations about this
      protein were obtained from UniProt entry: DYR_HUMAN . See the method page for
      more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a leucine into a phenylalinine at
      position 80. The figure below shows the schematic structures of the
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
      The mutated residue is not in direct contact with a ligand, however, the
      mutation could affect the local stability which in turn could affect the
      ligand-contacts made by one of the neighboring residues. The mutated
      residue did not make contacts with a nucleotide, however, one of its
      neighbor residues was found to interact with a nucleotide. This
      interaction might be affected by the mutation.
      """
    And the section 'Structure' should contain:
      """
      The mutation is located within a domain, annotated in Uniprot as: "DHFR".
      The mutation introduces an amino acid with different properties, which
      can disturb this domain and abolish its function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here. Your mutant residue is among
      the other residue types that have been observed at this position in
      homologous sequences. This means that this mutation can occur at this
      position and is probably not damaging to the protein.
      """
    And the section 'Domains' is not included
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein.
      """
