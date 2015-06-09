Feature: Report for Q14203
  Reports for the sequence Q14203

  Background: Setup
    Given the uniprot id 'Q14203'

  Scenario: Mutation G71A
    Given the mutation 'G71A'
    When the report is created
    Then the section 'Method' should contain:
      """
      The 3D-structure of your protein of interest is known. Information from
      this 3D-structure will be obtained using WHAT IF Web services, the
      UniProt database and a series of DAS-servers. The structural information
      was obtained from the analysis of PDB: 1TXQ. Annotations about this
      protein were obtained from UniProt entry DCTN1_HUMAN. See the method page
      for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a alanine at
      position 71.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The mutant
      residue is more hydrophobic than the wild-type residue.  The report will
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
      The mutation is located within a domain, annotated in UniProt as:
      CAP-Gly . The mutation introduces an amino acid with different
      properties, which can disturb this domain and abolish its function.  The
      wild-type residue is a glycine, the most flexible of all residues. This
      flexibility might be necessary for the protein's function. Mutation of
      this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too.  Your mutant residue was among
      the residues at this position observed in other sequences. This means
      that homologous proteins exist with the same residue type as your mutant
      at this position and this mutation is possibly not damaging to the
      protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Dynactin Subunit 1 (
      IPR027663 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Dynein Binding ( GO:0045502 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Protein Binding ( GO:0005515 ) This residue is part of an interpro
      domain named Cap Gly-Rich Domain ( IPR000938 ).  The mutated residue is
      located in a domain that is important for binding of other molecules. The
      mutated residue is in contact with residues in another domain. It is
      possible that the mutation disturbs these contacts.  The mutated residue
      is located in a domain that is important for binding of other molecules
      and in contact with residues in a domain that is also important for
      binding. The mutation might disturb the interaction between these two
      domains and as such affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Perry syndrome (PERRYS) [MIM:168605] .  See the ExPASy site
      about this variant: VAR_063867 .  The variant is annotated with severity:
      DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is bigger than the wild-type residue.  The wild-type residue was buried
      in the core of the protein. The mutant residue is bigger and probably
      will not fit.  The torsion angles for this residue are unusual. Only
      glycine is flexible enough to make these torsion angles, mutation into
      another residue will force the local backbone into an incorrect
      conformation and will disturb the local structure.
      """
