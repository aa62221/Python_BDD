Feature: Login Functionality

  Scenario: Successful Login
    Given I am on the login page
    When I enter credentials "learnpythonbdd@gmail.com" and "123456"
    And I click the login button
    Then I should be redirected to the dashboard

