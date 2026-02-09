Feature: Search functionality

  Scenario: Search for a valid product
    Given I got navigated to Home Page
    When I enter "Honda" into the search box field
    And I click n Search button
    Then Valid product should get displayed in Search results


