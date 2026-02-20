Feature: Authentication and Agency APIs

  Scenario: Case1 - Invalid Login
    Given I send POST request to login with email "admin@gmail.com" and password "123456"
    Then I should see message "Invalid credentials"

  Scenario: Case2 - Create agency without authentication
    Given I send POST request to create agency without token
    Then I should see message "Please authenticate"

  Scenario: Case3 - Login, Create Agency and Get By ID
    Given I login with valid email "admin@gmail.com" and password "admin@123"
    And I create agency with token
    When I fetch agency by id
    Then The agency details should match created data