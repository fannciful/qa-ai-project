Feature: TechStore Shopping Cart Quantity Management
  As a customer of TechStore
  I want to add products to my shopping cart with specified quantities
  So that my order conforms to valid inventory and store limits (1 to 10 items)

  Background:
    Given the TechStore API is available

  Scenario: Add product to cart with a valid mid-range quantity
    When I add 5 units of "Laptop" to the shopping cart
    Then the cart response status should be 201
    And the response body should confirm quantity 5

  Scenario Outline: Validate shopping cart quantity boundaries and input types
    When I add <quantity> units of "Laptop" to the shopping cart
    Then the cart response status should be <expected_status>
    And the response body should match <expected_outcome>

    Examples:
      | quantity | expected_status | expected_outcome                     |
      | 0        | 400             | error "Quantity must be 1..10"       |
      | 1        | 201             | confirmed quantity 1                 |
      | 5        | 201             | confirmed quantity 5                 |
      | 10       | 201             | confirmed quantity 10                |
      | 11       | 400             | error "Quantity must be 1..10"       |
      | -1       | 400             | error "Quantity must be 1..10"       |
      | "5"      | 400             | error "Quantity must be 1..10"       |
      | 5.5      | 400             | error "Quantity must be 1..10"       |
      | null     | 400             | error "Quantity must be 1..10"       |
