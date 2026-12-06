# Commerce360 - Requirement Analysis

## Project Overview

Commerce360 is an independent e-commerce quality assurance
and test automation project using manual testing, API testing
and browser automation.

## Application Under Test (AUT)

- Web Application: https://www.saucedemo.com/
- REST API: https://dummyjson.com/

Both are independent demonstration testing targets.

## Functional Requirements

| ID | Module | Requirement |
|---|---|---|
| FR01 | Login | Valid credentials should allow login. |
| FR02 | Login | Invalid credentials should display an error. |
| FR03 | Login | Empty required fields should be rejected. |
| FR04 | Products | Products and prices should be displayed. |
| FR05 | Products | Product sorting should work correctly. |
| FR06 | Cart | Users should be able to add products. |
| FR07 | Cart | Users should be able to remove products. |
| FR08 | Cart | Product details and prices should remain consistent. |
| FR09 | Checkout | Valid customer information should be accepted. |
| FR10 | Checkout | Missing required information should be rejected. |
| FR11 | Checkout | Order totals should be calculated correctly. |
| FR12 | Orders | Successful checkout should display confirmation. |
| FR13 | Logout | Users should be able to log out. |

## Non-Functional Requirements

- Browser compatibility.
- Basic usability.
- Responsive interface.
- Consistent behaviour across supported browsers.

## API Testing Requirements

- Validate HTTP status codes.
- Validate JSON response fields and values.
- Verify GET and POST requests.
- Verify valid and invalid requests.
- Validate documented API error responses.

## Testing Scope

- Manual testing
- Functional testing
- Integration testing
- Positive and negative testing
- Smoke testing
- Regression test preparation
- API testing using Postman
- API test automation using assertions
- Basic Selenium automation
- Browser compatibility testing

## Out of Scope

- Real payment transactions
- Production security testing
- Load and performance testing
- Native mobile application testing
- Testing actual K Fresh software

## Test Environment

- Operating System: macOS
- Browsers: Google Chrome and Safari
- API Testing Tool: Postman
- Automation Tool: Selenium WebDriver
- Programming Language: Python
- IDE: Visual Studio Code
- Version Control: Git and GitHub

## Test Data

Only public demonstration credentials and fictional
customer information will be used.

## Requirement Traceability

Each manual test case will be mapped to its corresponding
functional requirement using requirement IDs.

## Business-Specific Case Study

Proposed test scenarios will be designed for:

- Daily milk subscription creation
- Subscription pause
- Subscription resume
- Subscription cancellation
- Payment failure handling

These scenarios are proposed and will remain unexecuted
unless a suitable testing application is available.

## Project Status

Requirement analysis completed after reviewing the application.
Test execution results will be recorded after actual testing.
