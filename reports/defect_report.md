# Commerce360 - Defect Report

## BUG001 - Incorrect Product Images

| Field | Details |
|---|---|
| Defect ID | BUG001 |
| Module | Product Inventory |
| Application | SauceDemo |
| Environment | Chrome, macOS |
| Severity | Medium |
| Priority | Medium |
| Status | Open |
| Defect Type | UI / Functional |
| Test Account | problem_user |
| Date | 2026-12-06 |

## Preconditions

- SauceDemo website is accessible.
- User has valid demo credentials.

## Steps to Reproduce

1. Open https://www.saucedemo.com/
2. Enter username: problem_user
3. Enter password: secret_sauce
4. Click Login.
5. Observe the product images on the inventory page.
6. Compare them with the standard_user inventory page.

## Expected Result

Each product should display its corresponding product image.

## Actual Result

Multiple products display incorrect or duplicated images.

## Business Impact

Incorrect product images may confuse customers and affect
their purchasing decisions.

## Evidence

- [Expected Result](../screenshots/defects/BUG001_expected_product_images.png)
- [Actual Result](../screenshots/defects/BUG001_actual_product_images.png)

## Note

This defect is demonstrated using an intentionally problematic
test account provided by SauceDemo.

No production application was tested.
The defect has not been fixed or retested.
