Feature: Login

  Scenario: Valid user login
    Given the user is on the login page
    When they enter valid credentials
    Then they are redirected to the dashboard

