Feature: Report for Q9HBA0
  Reports for the sequence Q9HBA0

  Background: Setup
    Given the uniprot id 'Q9HBA0'

  @wip
  Scenario: Mutation R269C
    Given the mutation 'R269C'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3JXI . More
      information about your protein of interest can be found in UniProt entry
      TRPV4_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in a mutation of a arginine into a cysteine at
      position 269. The mutant residue is smaller than the wild-type residue.
      The wild-type residue was positively charged, the mutant residue is
      neutral. The mutant residue is more hydrophobic than the wild-type
      residue.
      """
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Glutamine on position
      267. The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The difference in
      hydrophobicity will affect hydrogenbond formation. The wildtype residue
      forms a salt bridge with the Glutamic acid on position 286. The
      difference in charge will disturb the ionic interaction made by the
      original, wild-type residue. According to the PISA-database, the mutated
      residue is involved in a multimer contact. The PISA-database contains
      protein assemblies that are highly likely to be biologically relevant .
      The mutation introduces a smaller residue at this position. The new
      residue might be too small to make multimer contacts. A more hydrophobic
      residue is introduced here. Any hydrogenbonds that could be made by the
      wildtype residue to other monomers will be lost now and affect the
      multimeric contacts. This residue is involved in an ionic interaction,
      which might be important for multimerisation. This interaction is lost by
      this mutation.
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
      This residue is part of an interpro domain named "Ankyrin repeat"
      (IPR002110).This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: protein binding (GO:0005515).More
      broadly speaking, these GO annotations indicate the domain has a function
      in binding (GO:0005488).This residue is part of an interpro domain named
      "Transient receptor potential channel" (IPR004729).This domain is
      annotated with the following Gene- Ontology (GO) terms to indicate its
      function: ion channel activity (GO:0005216).integral to membrane
      (GO:0016021). More broadly speaking, these GO annotations indicate the
      domain has a function in substrate-specific transporter activity
      (GO:0022892).transmembrane transporter activity (GO:0022857).This residue
      is part of an interpro domain named "Ankyrin repeat-containing domain"
      (IPR020683).The mutated residue is located in a domain that is important
      for the main activity of the protein. The residue is located on the
      surface and was not found to be in contact with other domains of which
      the function is known. However, contacts with other molecules or domains
      is possible and might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description "Charcot-Marie-Tooth disease type 2C (CMT2C) [MIM:606071] ;
      Distal spinal muscular atrophy congenital non-progressive (DSMAC)
      [MIM:600175]" See the ExPASy site about this variant: VAR_063528 . The
      variant is annotated with severity: "DISEASE". The mutation is located in
      a region with known splice variants, described as ""In isoform 4 and
      isoform 6."".
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      new mutant amino acids differ in size. The mutant residue is smaller than
      the wild-type residue. This will cause a possible loss of external
      interactions. The hydrophobicity of the wild-type and new mutant residue
      differs.
      """

  @wip
  Scenario: Mutation R269H
    Given the mutation 'R269H'
    When the report is created
    Then the section 'Method' should contain:
      """
      The exact 3D-structure of your protein of interest is unknown. However,
      HOPE is able to build a model of your protein of interest based on a
      homologous structure. The model will be build using the Yasara & WHAT IF
      Twinset. Structural information was collected using information from WHAT
      IF Web services, the UniProt database and a series of DAS-servers. As a
      possible modelling template, HOPE identified PDB: 3JXI . More
      information about your protein of interest can be found in UniProt entry
      TRPV4_HUMAN.
      """
    And the section 'Amino Acids' should contain:
      """
      You are interested in a mutation of a arginine into a histidine at
      position 269. The mutant residue is smaller than the wild-type residue.
      The wild-type residue was positively charged, the mutant residue is
      neutral.
      """
    And the section 'Contacts' should contain:
      """
      The wildtype residue forms a hydrogen bond with the Glutamine on position
      267. The size difference between wild-type and mutant residue makes that
      the new residue is not in the correct position to make the same
      hydrogenbond as the original wild-type residue did. The wildtype residue
      forms a salt bridge with the Glutamic acid on position 286. The
      difference in charge will disturb the ionic interaction made by the
      original, wild-type residue. According to the PISA-database, the mutated
      residue is involved in a multimer contact. The PISA-database contains
      protein assemblies that are highly likely to be biologically relevant.
      The mutation introduces a smaller residue at this position. The new
      residue might be too small to make multimer contacts. This residue is
      involved in an ionic interaction, which might be important for
      multimerisation. This interaction is lost by this mutation.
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
      This residue is part of an interpro domain named Ankyrin repeat
      (IPR002110).This domain is annotated with the following Gene-Ontology
      (GO) terms to indicate its function: protein binding (GO:0005515).More
      broadly speaking, these GO annotations indicate the domain has a function
      in binding (GO:0005488).This residue is part of an interpro domain named
      Transient receptor potential channel (IPR004729).This domain is
      annotated with the following Gene-Ontology (GO) terms to indicate its
      function: ion channel activity (GO:0005216).integral to membrane
      (GO:0016021). More broadly speaking, these GO annotations indicate the
      domain has a function in substrate-specific transporter activity
      (GO:0022892).transmembrane transporter activity (GO:0022857).This residue
      is part of an interpro domain named "Ankyrin repeat-containing domain"
      (IPR020683).The mutated residue is located in a domain that is important
      for the main activity of the protein. The residue is located on the
      surface and was not found to be in contact with other domains of which
      the function is known. However, contacts with other molecules or domains
      is possible and might be affected by this mutation.
      """
    And the section 'Modifications' is not included
    And the section 'Variants' should contain:
      """
      This mutation matches a previously described variant, with the following
      description: Charcot-Marie-Tooth disease type 2C (CMT2C) [MIM:606071]
      See the ExPASy site about this variant: VAR_063529 . The variant is
      annotated with severity: DISEASE. The mutation is located in a region
      with known splice variants, described as In isoform 4 and isoform 6. .
      """
    And the section 'Amino Acid Properties' should contain:
      """
      There is a difference in charge between the wild-type and mutant amino
      acid. The charge of the wild-type residue is lost by this mutation. This
      can cause loss of interactions with other molecules. The wild-type and
      new mutant amino acids differ in size. The mutant residue is smaller than
      the wild-type residue. This will cause a possible loss of external
      interactions.
      """
