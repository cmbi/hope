Feature: Report for Q13651
  Reports for the sequence Q13651

  Background: Setup
    Given the UniProt id 'Q13651'

  Scenario: Mutation T84I
    Given the mutation 'T84I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in UniProt entry:
      I10R1_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a threonine into a isoleucine at
      position 84. The figure below shows the schematic structures of the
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
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wild-type residue forms a hydrogen bond with: histidine at position
      41, aspartic acid at position 82, aspartic acid at position 82, The size
      difference between wild-type and mutant residue makes that the new
      residue is not in the correct position to make the same hydrogen bond as
      the original wild-type residue did.  The difference in hydrophobicity
      will affect hydrogen bond formation.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      Only this residue type was found at this position. Mutation of a 100%
      conserved residue is usually damaging for the protein.  The mutant and
      wild-type residue are not very similar. Based on this conservation
      information this mutation is probably damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Fibronectin Type Iii (
      IPR003961 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Protein Binding ( GO:0005515 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Binding ( GO:0005488 ) This residue is part of an interpro domain
      named Immunoglobulin-Like Fold ( IPR013783 ).  Immunoglobulin(-like)
      domains are involved in a wide variety of functions which usually
      requires interaction of the intact domain with another protein/molecule.
      A mutation in such a domain could disturb this interaction.  The mutated
      residue is located in a domain that is important for binding of other
      molecules. The mutated residue is in contact with residues in another
      domain. It is possible that the mutation disturbs these contacts.  The
      mutated residue is located in a domain that is important for binding of
      other molecules and in contact with residues in a domain that is also
      important for binding. The mutation might disturb the interaction between
      these two domains and as such affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Inflammatory bowel disease 28 (IBD28) [MIM:613148] .  See
      the ExPASy site about this variant: VAR_063542 .  The variant is
      annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is bigger than the wild-type residue.  The wild-type residue was buried
      in the core of the protein. The mutant residue is bigger and probably
      will not fit.  The hydrophobicity of the wild-type and mutant residue
      differs.  The mutation will cause loss of hydrogen bonds in the core of
      the protein and as a result disturb correct folding.
      """

  Scenario: Mutation G141R
    Given the mutation 'G141R'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in UniProt entry:
      I10R1_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a glycine into a arginine at
      position 141.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The wild-type
      residue was neutral, the mutant residue is positively charged.  The
      wild-type residue is more hydrophobic than the mutant residue.  The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always. In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' is not included
    And the section 'Structure' should contain:
      """
      The wild-type residue is a glycine, the most flexible of all residues.
      This flexibility might be necessary for the protein's function. Mutation
      of this glycine can abolish this function.
      """
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too.  Neither your mutant residue nor
      another residue type with similar properties was observed at this
      position in other homologous sequences. Based on conservation scores this
      mutation is probably damaging to the protein.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Fibronectin Type Iii (
      IPR003961 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Protein Binding ( GO:0005515 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Binding ( GO:0005488 ) This residue is part of an interpro domain
      named Immunoglobulin-Like Fold ( IPR013783 ).  Immunoglobulin(-like)
      domains are involved in a wide variety of functions which usually
      requires interaction of the intact domain with another protein/molecule.
      A mutation in such a domain could disturb this interaction.  The mutated
      residue is located in a domain that is important for binding of other
      molecules. The mutated residue is in contact with residues in another
      domain. It is possible that the mutation disturbs these contacts.  The
      mutated residue is located in a domain that is important for binding of
      other molecules and in contact with residues in a domain that is also
      important for binding. The mutation might disturb the interaction between
      these two domains and as such affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Inflammatory bowel disease 28 (IBD28) [MIM:613148] .  See
      the ExPASy site about this variant: VAR_063543 .  The variant is
      annotated with severity: DISEASE .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid.  The mutant residue introduces a charge in a buried residue which
      can lead to protein folding problems.  The wild-type and mutant amino
      acids differ in size.  The mutant residue is bigger than the wild-type
      residue.  The wild-type residue was buried in the core of the protein.
      The mutant residue is bigger and probably will not fit.
      """

  Scenario: Mutation L61V
    Given the mutation 'L61V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in UniProt entry:
      I10R1_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a leucine into a valine at position
      61.  The figure below shows the schematic structures of the original
      (left) and the mutant (right) amino acid. The backbone, which is the same
      for each amino acid, is colored red. The side chain, unique for each
      amino acid, is colored black.  Each amino acid has its own specific size,
      charge, and hydrophobicity-value. The original wild-type residue and
      newly introduced mutant residue often differ in these properties.  The
      mutant residue is smaller than the wild-type residue.  The report will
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
       This residue is part of an interpro domain named Fibronectin Type Iii (
       IPR003961 ).  This domain is annotated with the following Gene-Ontology
       (GO) terms to indicate its function: Protein Binding ( GO:0005515 ) More
       broadly speaking, these GO annotations indicate the domain has a
       function in: Binding ( GO:0005488 ) This residue is part of an interpro
       domain named Immunoglobulin-Like Fold ( IPR013783 ).
       Immunoglobulin(-like) domains are involved in a wide variety of
       functions which usually requires interaction of the intact domain with
       another protein/molecule. A mutation in such a domain could disturb this
       interaction.  The mutated residue is located in a domain that is
       important for binding of other molecules. The mutated residue is in
       contact with residues in another domain. It is possible that the
       mutation disturbs these contacts.  The mutated residue is located in a
       domain that is important for binding of other molecules and in contact
       with residues in a domain that is also important for binding. The
       mutation might disturb the interaction between these two domains and as
       such affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs4252250. .  See the ExPASy site about this
      variant: VAR_016294 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is smaller than the wild-type residue.  The mutation will cause an empty
      space in the core of the protein.
      """

  Scenario: Mutation V113I
    Given the mutation 'V113I'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in UniProt entry:
      I10R1_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a valine into a isoleucine at
      position 113.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is bigger than the wild-type residue.  The report will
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
      According to the PISA-database, the mutated residue is involved in a
      multimer contact. The PISA-database contains protein assemblies that are
      highly likely to be biologically relevant.  The mutation introduces a
      bigger residue at this position, this can disturb the multimeric
      interactions.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue is among the observed residue types at this position in other,
      homologous sequences. This sometimes suggests that this variant is not
      damaging for the protein's structure and function, but in this case you
      have already established that the mutation is deleterious.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Fibronectin Type Iii (
      IPR003961 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Protein Binding ( GO:0005515 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Binding ( GO:0005488 ) This residue is part of an interpro domain
      named Immunoglobulin-Like Fold ( IPR013783 ).  Immunoglobulin(-like)
      domains are involved in a wide variety of functions which usually
      requires interaction of the intact domain with another protein/molecule.
      A mutation in such a domain could disturb this interaction.  The mutated
      residue is located in a domain that is important for binding of other
      molecules. The mutated residue is in contact with residues in another
      domain. It is possible that the mutation disturbs these contacts.  The
      mutated residue is located in a domain that is important for binding of
      other molecules and in contact with residues in a domain that is also
      important for binding. The mutation might disturb the interaction between
      these two domains and as such affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs4252303. .  See the ExPASy site about this
      variant: VAR_016295 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is bigger than the wild-type residue.  The residue is located on the
      surface of the protein, mutation of this residue can disturb interactions
      with other molecules or other parts of the protein. 
      """

  Scenario: Mutation S159G
    Given the mutation 'S159G'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in UniProt entry:
      I10R1_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a serine into a glycine at position
      159.  The figure below shows the schematic structures of the original
      (left) and the mutant (right) amino acid. The backbone, which is the same
      for each amino acid, is colored red. The side chain, unique for each
      amino acid, is colored black.  Each amino acid has its own specific size,
      charge, and hydrophobicity-value. The original wild-type residue and
      newly introduced mutant residue often differ in these properties.  The
      mutant residue is smaller than the wild-type residue.  The report will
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
      The wild-type residue forms a hydrogen bond with: asparagine at position
      154, The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same hydrogen
      bond as the original wild-type residue did.
      """
    And the section 'Structure' should contain:
      """
      The mutation introduces a glycine at this position. Glycines are very
      flexible and can disturb the required rigidity of the protein at this
      position.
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
      This residue is part of an interpro domain named Fibronectin Type Iii (
      IPR003961 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Protein Binding ( GO:0005515 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Binding ( GO:0005488 ) This residue is part of an interpro domain
      named Immunoglobulin-Like Fold ( IPR013783 ).  Immunoglobulin(-like)
      domains are involved in a wide variety of functions which usually
      requires interaction of the intact domain with another protein/molecule.
      A mutation in such a domain could disturb this interaction.  The mutated
      residue is located in a domain that is important for binding of other
      molecules. The mutated residue is in contact with residues in another
      domain. It is possible that the mutation disturbs these contacts.  The
      mutated residue is located in a domain that is important for binding of
      other molecules and in contact with residues in a domain that is also
      important for binding. The mutation might disturb the interaction between
      these two domains and as such affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs3135932. .  See the ExPASy site about this
      variant: VAR_016296 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is smaller than the wild-type residue.  This will cause a possible loss
      of external interactions.
      """

  Scenario: Mutation R212Q
    Given the mutation 'R212Q'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in UniProt entry:
      I10R1_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a arginine into a glutamine at
      position 212.  The figure below shows the schematic structures of the
      original (left) and the mutant (right) amino acid. The backbone, which is
      the same for each amino acid, is colored red. The side chain, unique for
      each amino acid, is colored black.  Each amino acid has its own specific
      size, charge, and hydrophobicity-value. The original wild-type residue
      and newly introduced mutant residue often differ in these properties.
      The mutant residue is smaller than the wild-type residue.  The wild-type
      residue was positively charged, the mutant residue is neutral.  The
      report will evaluate the effect of the mutation on the following
      features: Contacts made by the mutated residue, structural domains in
      which the residue is located, modifications on this residue and known
      variants for this residue. A feature will only be shown when information
      is available. A short conclusion based on just the amino acid properties
      is shown always. In case a 3D-structure/model is available you will also
      find images and animations in the report.
      """
    And the section 'Active Sites' is not included
    And the section 'Contacts' should contain:
      """
      The wild-type residue forms a salt bridge with: aspartic acid at position
      121, The difference in charge will disturb the ionic interaction made by
      the original, wild-type residue.  According to the PISA-database, the
      mutated residue is involved in a multimer contact. The PISA-database
      contains protein assemblies that are highly likely to be biologically
      relevant.  The mutation introduces a smaller residue at this position.
      The new residue might be too small to make multimer contacts.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is very conserved, but a few other residue types
      have been observed at this position too. Your mutant residue was among
      the residues at this position observed in other sequences. This means
      that homologous proteins exist with the same residue type as your mutant
      at this position and this mutation is possibly not damaging to the
      protein. Your mutant residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Fibronectin Type Iii (
      IPR003961 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Protein Binding ( GO:0005515 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Binding ( GO:0005488 ) This residue is part of an interpro domain
      named Immunoglobulin-Like Fold ( IPR013783 ).  Immunoglobulin(-like)
      domains are involved in a wide variety of functions which usually
      requires interaction of the intact domain with another protein/molecule.
      A mutation in such a domain could disturb this interaction.  The mutated
      residue is located in a domain that is important for binding of other
      molecules. The mutated residue is in contact with residues in another
      domain. It is possible that the mutation disturbs these contacts.  The
      mutated residue is located in a domain that is important for binding of
      other molecules and in contact with residues in a domain that is also
      important for binding. The mutation might disturb the interaction between
      these two domains and as such affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs4252273. .  See the ExPASy site about this
      variant: VAR_016297 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      mutant amino acids differ in size. The mutant residue is smaller than the
      wild-type residue. This will cause a possible loss of external
      interactions.
      """

  Scenario: Mutation I224V
    Given the mutation 'I224V'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be built using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database, and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 1J7V. More information
      about your protein of interest can be found in UniProt entry:
      I10R1_HUMAN. See the method page for more information.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in the mutation of a isoleucine into a valine at
      position 224.  The figure below shows the schematic structures of the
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
    And the section 'Contacts' should contain:
      """
      The mutated residue is located very close to a residue that makes a
      cysteine bond. This cysteine bond itself is not mutated but could be
      affected by the mutation located in its vicinity.
      """
    And the section 'Structure' is not included
    And the section 'Conservation' should contain:
      """
      The wild-type residue is not conserved at this position. Your mutant
      residue is among the observed residue types at this position in other,
      homologous sequences. This sometimes suggests that this variant is not
      damaging for the protein's structure and function, but in this case you
      have already established that the mutation is deleterious. Your mutant
      residue is located near a highly conserved position.
      """
    And the section 'Domains' should contain:
      """
      This residue is part of an interpro domain named Fibronectin Type Iii (
      IPR003961 ).  This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: Protein Binding ( GO:0005515 ) More
      broadly speaking, these GO annotations indicate the domain has a function
      in: Binding ( GO:0005488 ) This residue is part of an interpro domain
      named Immunoglobulin-Like Fold ( IPR013783 ).  Immunoglobulin(-like)
      domains are involved in a wide variety of functions which usually
      requires interaction of the intact domain with another protein/molecule.
      A mutation in such a domain could disturb this interaction.  The mutated
      residue is located in a domain that is important for binding of other
      molecules. The mutated residue is in contact with residues in another
      domain. It is possible that the mutation disturbs these contacts.  The
      mutated residue is located in a domain that is important for binding of
      other molecules and in contact with residues in a domain that is also
      important for binding. The mutation might disturb the interaction between
      these two domains and as such affect the function of the protein.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: In dbSNP:rs2228055. .  See the ExPASy site about this
      variant: VAR_020004 .  The variant is annotated with severity:
      POLYMORPHISM .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      The wild-type and mutant amino acids differ in size.  The mutant residue
      is smaller than the wild-type residue.  The mutation will cause an empty
      space in the core of the protein.
      """
