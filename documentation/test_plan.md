# Commerce360 - Test Plan

## 1. Objective

To validate the functionality, reliability and usability
of an e-commerce demonstration application through
manual testing, API testing and basic test automation.

## 2. Applications Under Test

- SauceDemo: https://www.saucedemo.com/
- DummyJSON: https://dummyjson.com/

Both applications are independent testing targets.

## 3. Testing Scope

- User authentication
- Product browsing and sorting
- Shopping cart management
- Checkout and order confirmation
- REST API validation
- Browser compatibility

## 4. Testing Strategy

| Testing Type | Approach |
|---|---|
| Functional Testing | Verify individual features |
| Integration Testing | Verify connected customer workflows |
| Positive Testing | Provide valid input |
| Negative Testing | Provide invalid or missing input |
| System Testing | Verify complete ordering workflow |
| Smoke Testing | Verify critical application features |
| Regression Testing | Prepare reusable tests for future changes |
| API Testing | Validate REST APIs using Postman |
| Automation Testing | Automate selected tests using Selenium |
| Compatibility Testing | Verify Chrome and Safari behaviour |

## 5. Test Environment

- Operating System: macOS
- Browsers: Chrome and Safari
- API Tool: Postman
- Automation Tool: Selenium WebDriver
- Programming Language: Python
- Documentation: Excel and Markdown
- Version Control: GitHub

## 6. Planned Test Deliverables

- 15 manual test cases
- 5 API test cases
- 2-3 basic Selenium tests, if feasible
- Defect report
- Dairy subscription QA case study
- Test execution summary
- Testing screenshots

## 7. Entry Criteria

- Application is accessible.
- Demonstration credentials are available.
- Testing requirements are documented.
- Test environment is ready.

## 8. Exit Criteria

- Planned mandatory tests have been executed or
  documented as blocked.
- Actual results are recorded.
- Identified defects are documented.
- Critical workflow results are reviewed.
- Test summary report is prepared.

## 9. Risks and Limitations

- Demonstration applications may be unavailable.
- API write operations may be simulated.
- Real payment processing is outside the scope.
- Native mobile application testing is excluded.
- Dairy subscription scenarios are proposed only.

## 10. Test Evidence

Screenshots, API responses and test execution results
will be recorded as evidence of actual testing.
