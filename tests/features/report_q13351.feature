Feature: Report for Q13351
  Reports for the sequence Q13351

  Background: Setup
    Given the uniprot id 'Q13351'

  Scenario: Mutation E325K
    Given the mutation 'E325K'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 2WBS. More information
      about your protein of interest can be found in UniProt entry: KLF1_HUMAN.
      See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glutamic acid into a lysine at
      position 325.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The wild-type
      residue was negatively charged, the mutant residue is positively charged.
      The report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always. In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Contacts' should contain:
      """
      The mutated residue did not interact with DNA, however, one of its
      neighbor residues was found to interact with DNA. This interaction might
      be affected by the mutation.  The wild-type residue forms a hydrogen bond
      with: alanine at position 321, arginine at position 322, arginine at
      position 322, The size difference between wild-type and mutant residue
      makes that the new residue is not in the correct position to make the
      same hydrogen bond as the original wild-type residue did.  The wild-type
      residue forms a salt bridge with: arginine at position 301, lysine at
      position 307, arginine at position 322, The difference in charge will
      disturb the ionic interaction made by the original, wild-type residue.
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant.  The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions.
      """
    And the section 'Structure' should contain:
      """
      The differences in amino acid properties disturb a Zinc-finger domain.
      These type of domains are known to bind DNA which might be disturbed by
      this mutation.
      """
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein.  The mutant
      residue, however, has some properties in common with the wild-type
      residue. This mutation might occur in some rare cases, but it's more
      likely that the mutation is damaging to the protein.  Your mutant residue
      is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Zinc Finger, C2h2-Like (
      IPR015880 ).  This residue is part of an interpro domain named Zinc
      Finger C2h2-Type/integrase Dna-Binding Domain ( IPR013087 ).  This domain
      is annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Nucleic Acid Binding ( GO:0003676 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Binding (
      GO:0005488 ) This residue is part of an interpro domain named Zinc
      Finger, C2h2 ( IPR007087 ).  This domain is annotated with the following
      Gene-Ontology (GO) terms to indicate its function: Metal Ion Binding (
      GO:0046872 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Ion Binding ( GO:0043167 ) The mutated residue
      is located in a domain that is important for binding of other molecules.
      The mutated residue is in contact with residues in another domain. It is
      possible that the mutation disturbs these contacts.  The mutated residue
      is located in a domain that is important for binding of other molecules
      and in contact with residues in a domain that is also important for
      binding. The mutation might disturb the interaction between these two
      domains and as such affect the function of the protein.
      """
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Anemia, congenital dyserythropoietic, 4 (CDAN4) [MIM:613673]
      .  See the ExPASy site about this variant: VAR_064901 .  The variant is
      annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The mutation introduces the opposite charge at this position. This
      possibly disrupts contacts with other molecules.  The wild-type and
      mutant amino acids differ in size.  The mutant residue is bigger than the
      wild-type residue.  The residue is located on the surface of the protein,
      mutation of this residue can disturb interactions with other molecules or
      other parts of the protein.
      """
