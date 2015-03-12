Feature: Report for 3dw8
  Reports for the sequence 3dw8

  Background: Setup
    Given the pdb id '3dw8'

  Scenario: Mutation h1116g
    Given the mutation 'h1116g'
    When the report is created
    Then the report section 'Active Site' should contain:
      """
      This residue is located in the active site, a mutation here will always
      disable the function of the protein.
      """
