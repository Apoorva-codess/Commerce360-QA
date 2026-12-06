# Commerce360 - E-Commerce QA & Test Automation

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?logo=pytest&logoColor=white)
![Postman](https://img.shields.io/badge/Postman-FF6C37?logo=postman&logoColor=white)

## Project Overview

Commerce360 is an independent software quality assurance
and test automation project focused on validating
e-commerce application functionality, REST API behaviour,
browser compatibility and automation reliability.

The project demonstrates the Software Testing Life Cycle
(STLC), from requirement analysis and test planning to
test execution, defect reporting and test closure.

## Objectives

- Analyse functional and business requirements.
- Design structured positive and negative test cases.
- Validate customer-facing e-commerce workflows.
- Test REST APIs using Postman assertions.
- Automate repetitive UI tests using Selenium and Pytest.
- Identify and document reproducible defects.
- Verify browser compatibility and mobile responsiveness.
- Maintain reusable smoke and regression test suites.
- Design test cases for dairy subscription workflows.

## Applications Under Test

| Application | Purpose |
|---|---|
| [SauceDemo](https://www.saucedemo.com/) | Web UI and functional testing |
| [DummyJSON](https://dummyjson.com/) | REST API testing |

These are independent demonstration applications.
They are not connected to each other.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Automation scripting |
| Selenium WebDriver | Browser automation |
| Pytest | Test execution and reporting |
| Postman | REST API testing |
| JavaScript | API response assertions |
| OpenPyXL | Excel test case documentation |
| Chrome DevTools | Mobile viewport testing |
| Git and GitHub | Version control |
| Markdown | QA documentation |

## Testing Coverage

| Testing Activity | Coverage |
|---|---|
| Manual Functional Testing | 15 test cases |
| API Testing | 5 REST API requests |
| API Assertions | 15 assertions |
| Selenium Automation | 3 automated UI tests |
| Cross-Browser Testing | Chrome and Safari |
| Mobile Responsiveness | 4 scenarios using browser emulation |
| Smoke Testing | 2 critical reusable automated tests |
| Regression Testing | Reusable UI and API baseline suites |
| Defect Reporting | 1 documented demonstration defect |
| Dairy Subscription Testing | 5 proposed test cases, not executed |

## Manual Testing

Manual test cases cover:

- Valid and invalid authentication
- Input field validation
- Product display and sorting
- Shopping cart management
- Checkout validation
- Order total calculation
- Order confirmation
- Logout

Test cases include expected results, actual results,
execution status and supporting evidence.

[View Manual Test Cases](manual_testing/Test_Cases.xlsx)

## API Testing

The Postman collection validates the following endpoints:

| Method | Endpoint | Expected Status |
|---|---|---|
| GET | /products | 200 |
| GET | /products/1 | 200 |
| GET | /products/999999 | 404 |
| POST | /products/add | 201 |
| POST | /auth/login | 400 for invalid credentials |

API assertions verify:

- HTTP status codes
- JSON response data
- Required response fields
- Product information
- Error handling
- Invalid authentication

The initial collection execution recorded
15 passing assertions with zero failures.

Product creation in DummyJSON is simulated.

[Download Postman Collection](api_testing/Commerce360_Postman_Collection.json)

## Selenium Automation

The automated UI test suite contains:

| Test ID | Scenario |
|---|---|
| AUTO001 | Valid Login |
| AUTO002 | Invalid Login |
| AUTO003 | Add Product to Cart |

Automation concepts implemented:

- Selenium WebDriver
- Element locators
- Explicit waits
- Pytest fixtures
- Assertions
- Reusable login function
- Independent browser sessions
- Screenshot generation
- Stale element exception handling

The initial Selenium execution recorded
3 passing tests in 9.65 seconds.

An intermittent stale element exception was subsequently
identified, and synchronization improvements were introduced.

Refer to the test reports for subsequent execution results.

## Defect Reporting

A product image discrepancy was investigated using
the intentionally problematic SauceDemo account.

The defect report includes:

- Defect ID
- Severity and priority
- Steps to reproduce
- Expected and actual results
- Business impact
- Screenshot evidence
- Defect status

[View Defect Report](reports/defect_report.md)

## Dairy Subscription and Payment Testing

Additional business-specific test cases were designed
for a proposed dairy e-commerce platform:

- Create milk subscription
- Pause subscription
- Resume subscription
- Cancel subscription
- Payment failure and safe retry

These scenarios demonstrate state transition testing,
negative testing, business logic validation and
risk-based test design.

These test cases have not been executed because the
actual dairy application and payment sandbox are unavailable.

[View Dairy Test Cases](manual_testing/dairy_subscription_test_cases.md)

## Project Structure

    Commerce360-QA/
    |
    |-- documentation/
    |   |-- requirements.md
    |   |-- test_plan.md
    |   |-- test_scenarios.md
    |
    |-- manual_testing/
    |   |-- generate_test_cases.py
    |   |-- Test_Cases.xlsx
    |   |-- dairy_subscription_test_cases.md
    |
    |-- api_testing/
    |   |-- Commerce360_Postman_Collection.json
    |
    |-- automation/
    |   |-- test_ecommerce.py
    |
    |-- reports/
    |   |-- defect_report.md
    |   |-- compatibility_report.md
    |   |-- smoke_regression_report.md
    |   |-- test_summary_report.md
    |   |-- acceptance_checklist.md
    |
    |-- screenshots/
    |   |-- manual_testing/
    |   |-- api_testing/
    |   |-- automation/
    |   |-- defects/
    |   |-- compatibility/
    |   |-- regression/
    |
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

## Installation and Execution

### 1. Clone the repository

    git clone https://github.com/Apoorva-codess/Commerce360-QA.git
    cd Commerce360-QA

### 2. Create a virtual environment

    python3 -m venv .venv
    source .venv/bin/activate

### 3. Install dependencies

    python -m pip install -r requirements.txt

### 4. Execute Selenium tests

Ensure Google Chrome is installed.

    python -m pytest automation/test_ecommerce.py -v

### 5. Execute API tests

1. Open Postman.
2. Import the JSON collection from api_testing/.
3. Select all five requests.
4. Run the collection using Functional testing.
5. Review the assertion results.

## Test Execution Evidence

### Selenium Automation

![Automation Results](screenshots/automation/pytest_results.png)

### Postman API Testing

![API Results](screenshots/api_testing/collection_run.png)

## QA Reports

- [Test Plan](documentation/test_plan.md)
- [Test Scenarios](documentation/test_scenarios.md)
- [Defect Report](reports/defect_report.md)
- [Compatibility Report](reports/compatibility_report.md)
- [Smoke and Regression Report](reports/smoke_regression_report.md)
- [Final Test Summary](reports/test_summary_report.md)
- [Acceptance Checklist](reports/acceptance_checklist.md)

## Limitations

- Testing was conducted on demonstration applications.
- UI and API targets are independent systems.
- Mobile testing used browser emulation.
- No real payment transactions were performed.
- Regression execution established a reusable baseline.
- No new application release was available for
  post-change regression testing.
- Dairy subscription scenarios were designed, not executed.
- Production readiness is outside the project scope.

## Future Enhancements

- Automate checkout and order completion.
- Implement Page Object Model (POM).
- Introduce data-driven testing.
- Integrate automated testing into CI/CD pipelines.
- Expand physical mobile device coverage.
- Generate automated HTML test reports.
- Execute subscription and payment tests in staging.

## Author

**Mallela Apoorva**

B.Tech - Computer Science and Engineering (AI & ML)

GITAM University, Hyderabad

GitHub: https://github.com/Apoorva-codess
