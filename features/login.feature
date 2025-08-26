
Feature: User Login
  As a registered user
  I want to log into the application
  So that I can access my dashboard

  @smoke
  Scenario: Successful login with valid credentials 1
    Given I am on the login page
    When I enter valid username and password

  @regression
  Scenario: Successful login with valid credentials 2
    Given I am on the login page
    When I enter valid username and password
    And I click the login button
    Then I should be redirected to the dashboard
