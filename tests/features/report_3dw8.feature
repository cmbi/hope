Feature: Report for 3DW8
  Reports for the sequence 3DW8

  Background: Setup
    Given the pdb id '3DW8'

  @wip
  Scenario: Mutation H1116G
    Given the mutation 'H1116G'
    When the report is created
    Then the section 'Active Site' should contain:
      """
      This residue is located in the active site, a mutation here will always
      disable the function of the protein.
      """
