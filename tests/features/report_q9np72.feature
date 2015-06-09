Feature: Report for Q9NP72
  Reports for the sequence Q9NP72

  Background: Setup
    Given the uniprot id 'Q9NP72'

  Scenario: Mutation L24Q
    Given the mutation 'L24Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1X3S. More information
      about your protein of interest can be found in UniProt entry:
      RAB18_MOUSE. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a asparagine into a serine at
      position 113.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The mutant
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
      In the 3D-structure can be seen that the wild-type residue is located in
      an α-helix. The mutation converts the wild-type residue in a residue that
      does not prefer α-helices as secondary structure.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here.  Your mutant residue is
      among the other residue types that have been observed at this position in
      homologous sequences. This means that this mutation can occur at this
      position and is probably not damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Sigma-54 Interaction
      Domain, Atp-Binding Site 1 ( IPR025662 ).  This residue is part of an
      interpro domain named P-Loop Containing Nucleoside Triphosphate Hydrolase
      ( IPR027417 ).  This residue is part of an interpro domain named Small
      Gtpase Superfamily ( IPR001806 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtp Binding
      ( GO:0005525 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named Small Gtpase
      Superfamily, Rab Type ( IPR003579 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtp Binding
      ( GO:0005525 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named Small Gtpase
      Superfamily, Rho Type ( IPR003578 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtp Binding
      ( GO:0005525 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named Small Gtpase
      Superfamily, Ras Type ( IPR020849 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtp Binding
      ( GO:0005525 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named Small Gtp-Binding
      Protein Domain ( IPR005225 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtp Binding
      ( GO:0005525 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named Ran Gtpase ( IPR002041
      ).  This domain is annotated with the following Gene-Ontology (GO) terms
      to indicate its function: Gtpase Activity ( GO:0003924 ) Gtp Binding (
      GO:0005525 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Hydrolase Activity ( GO:0016787 ) Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Small Gtpase Superfamily, Arf Type ( IPR024156 ).  This
      domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) The mutated residue is located in a
      domain that is important for binding of other molecules. The mutated
      residue is in contact with residues in another domain. It is possible
      that the mutation disturbs these contacts.  The mutated residue is
      located in a domain that is important for binding of other molecules and
      in contact with residues in a domain that is also important for binding.
      The mutation might disturb the interaction between these two domains and
      as such affect the function of the protein.  The mutated residue is
      located in a domain that is important for binding of other molecules and
      in contact with residues in a domain that is important for the activity
      of the protein. The mutation might affect this interaction and thereby
      disturb signal transfer from binding domain to the activity domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is bigger than the wild-type residue. The wild-type residue was buried in
      the core of the protein. The mutant residue is bigger and probably will
      not fit. The hydrophobicity of the wild-type and mutant residue differs.
      The mutation will cause loss of hydrophobic interactions in the core of
      the protein.
      """

  Scenario: Mutation N113S
    Given the mutation 'N113S'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1X3S. More information
      about your protein of interest can be found in UniProt entry:
      RAB18_MOUSE. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a asparagine into a serine at
      position 113.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The mutant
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
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue occurs often at this position in the sequence, but
      other residues have also been observed here.  Your mutant residue is
      among the other residue types that have been observed at this position in
      homologous sequences. This means that this mutation can occur at this
      position and is probably not damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Small Gtpase Superfamily
      ( IPR001806 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Gtp Binding ( GO:0005525 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Ion Binding ( GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding
      ( GO:0005488 ) Nucleoside Binding ( GO:0001882 ) This residue is part of
      an interpro domain named Small Gtpase Superfamily, Rab Type ( IPR003579
      ).  This domain is annotated with the following Gene-Ontology (GO) terms
      to indicate its function: Gtp Binding ( GO:0005525 ) More broadly
      speaking, these GO annotations indicate the domain has a function in: Ion
      Binding ( GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding (
      GO:0005488 ) Nucleoside Binding ( GO:0001882 ) This residue is part of an
      interpro domain named Small Gtpase Superfamily, Rho Type ( IPR003578 ).
      This domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Small Gtpase Superfamily, Ras Type ( IPR020849 ).  This
      domain is annotated with the following Gene-Ontology (GO) terms to
      indicate its function: Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Small Gtp-Binding Protein Domain ( IPR005225 ).  This domain
      is annotated with the following Gene-Ontology (GO) terms to indicate its
      function: Gtp Binding ( GO:0005525 ) More broadly speaking, these GO
      annotations indicate the domain has a function in: Ion Binding (
      GO:0043167 ) Nucleotide Binding ( GO:0000166 ) Binding ( GO:0005488 )
      Nucleoside Binding ( GO:0001882 ) This residue is part of an interpro
      domain named Ran Gtpase ( IPR002041 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtpase
      Activity ( GO:0003924 ) Gtp Binding ( GO:0005525 ) More broadly speaking,
      these GO annotations indicate the domain has a function in: Hydrolase
      Activity ( GO:0016787 ) Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named Small Gtpase
      Superfamily, Arf Type ( IPR024156 ).  This domain is annotated with the
      following Gene-Ontology (GO) terms to indicate its function: Gtp Binding
      ( GO:0005525 ) More broadly speaking, these GO annotations indicate the
      domain has a function in: Ion Binding ( GO:0043167 ) Nucleotide Binding (
      GO:0000166 ) Binding ( GO:0005488 ) Nucleoside Binding ( GO:0001882 )
      This residue is part of an interpro domain named P-Loop Containing
      Nucleoside Triphosphate Hydrolase ( IPR027417 ).  The mutated residue is
      located in a domain that is important for binding of other molecules. The
      mutated residue is in contact with residues in another domain. It is
      possible that the mutation disturbs these contacts.  The mutated residue
      is located in a domain that is important for binding of other molecules
      and in contact with residues in a domain that is also important for
      binding. The mutation might disturb the interaction between these two
      domains and as such affect the function of the protein.  The mutated
      residue is located in a domain that is important for binding of other
      molecules and in contact with residues in a domain that is important for
      the activity of the protein. The mutation might affect this interaction
      and thereby disturb signal transfer from binding domain to the activity
      domain.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' is not included
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size. The mutant residue
      is smaller than the wild-type residue. This will cause a possible loss of
      external interactions. The hydrophobicity of the wild-type and mutant
      residue differs.
      """
