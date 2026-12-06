# Commerce360 - Test Summary Report

## 1. Project Information

- Project: Commerce360 - E-Commerce QA & Test Automation
- Tester: Mallela Apoorva
- Test Date: 06 December 2026
- Project Type: Independent QA Portfolio Project

## 2. Objective

Evaluate e-commerce application functionality, API behaviour,
browser compatibility and automation reliability through
structured software testing.

## 3. Applications Under Test

- SauceDemo: Web UI and functional testing
- DummyJSON: REST API testing

Both are independent demonstration applications.

## 4. Tools and Technologies

- Python
- Selenium WebDriver
- Pytest
- Postman
- JavaScript Assertions
- Microsoft Excel / OpenPyXL
- Chrome DevTools
- Git and GitHub
- Visual Studio Code

## 5. Test Execution Summary

| Testing Category | Total | Passed | Failed |
|---|---:|---:|---:|
| Manual Test Cases | 15 | Passed | Passed |
| API Requests | 5 | 5 | 0 |
| API Assertions | 15 | 15 | 0 |
| Initial Selenium Execution | 3 | 3 | 0 |
| Latest Selenium Execution | 3 | Passed | Failed |
| Cross-Browser Executions | 10 | Passed | Passed |
| Mobile Responsiveness | 4 | Passed | Passed |
| Smoke Testing | 2 | Passed | Passed |

API assertions and API requests are separate metrics.
Smoke and regression suites reuse existing test cases.

## 6. Defect Summary

- Defect ID: BUG001
- Module: Product Inventory
- Issue: Incorrect or duplicated product images
- Severity: Medium
- Status: Open
- Environment: SauceDemo problem_user account

The defect is an intentionally introduced demonstration
application issue.

## 7. Automation Reliability

An intermittent StaleElementReferenceException was observed
during a subsequent Selenium execution.

The automation script was updated to improve synchronization
using explicit waits and fresh element references.

The latest execution results determine the verification status.

## 8. Business-Specific Test Design

Five proposed test cases were designed for:

- Milk subscription creation
- Subscription pause
- Subscription resume
- Subscription cancellation
- Payment failure handling

These cases were not executed because the actual dairy
application and payment sandbox were unavailable.

## 9. Test Evidence

Evidence is maintained in the screenshots directory.

- Manual testing
- API testing
- Selenium automation
- Defect reporting
- Browser compatibility
- Smoke and regression testing

## 10. Limitations

- Testing was performed on demonstration applications.
- UI and API targets are independent systems.
- Mobile behaviour was checked through browser emulation.
- No real payment transactions were performed.
- No new application release was available for post-change
  regression testing.
- Dairy subscription test cases were designed but not executed.
- Production readiness has not been established.

## 11. Recommendations

- Resolve and retest identified application defects.
- Expand automation coverage to checkout and order completion.
- Execute the regression suite after future software changes.
- Conduct physical mobile device testing.
- Validate subscription and payment workflows in staging.

## 12. Conclusion

The project demonstrates practical experience in test planning,
manual testing, API testing, Selenium automation, defect
documentation, compatibility testing and test reporting.

The test documentation and suites can be reused for future
testing activities.
