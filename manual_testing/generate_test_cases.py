from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

wb = Workbook()
ws = wb.active
ws.title = "Manual Test Cases"

headers = [
    "Test Case ID",
    "Requirement ID",
    "Module",
    "Test Scenario",
    "Precondition",
    "Test Steps",
    "Test Data",
    "Expected Result",
    "Actual Result",
    "Status"
]

ws.append(headers)

tests = [
    [
        "TC001", "FR01", "Login",
        "Valid login",
        "User is logged out",
        "Open login page; enter valid credentials; click Login",
        "standard_user / secret_sauce",
        "Products page opens"
    ],
    [
        "TC002", "FR02", "Login",
        "Invalid password",
        "User is logged out",
        "Enter valid username and invalid password; click Login",
        "standard_user / wrong_password",
        "Error message is displayed"
    ],
    [
        "TC003", "FR03", "Login",
        "Empty username",
        "User is logged out",
        "Leave username empty; enter password; click Login",
        "Empty username",
        "Username validation error is displayed"
    ],
    [
        "TC004", "FR03", "Login",
        "Empty password",
        "User is logged out",
        "Enter username; leave password empty; click Login",
        "standard_user",
        "Password validation error is displayed"
    ],
    [
        "TC005", "FR04", "Products",
        "Verify product display",
        "User is logged in",
        "Open products page; inspect product information",
        "Product catalogue",
        "Product names, prices and images are displayed"
    ],
    [
        "TC006", "FR05", "Products",
        "Sort products by price",
        "User is logged in",
        "Select price low to high",
        "Price low to high",
        "Products are sorted in ascending price order"
    ],
    [
        "TC007", "FR06", "Cart",
        "Add one product",
        "User is logged in; cart is empty",
        "Click Add to cart; open cart",
        "Sauce Labs Backpack",
        "Selected product appears in cart"
    ],
    [
        "TC008", "FR06", "Cart",
        "Add multiple products",
        "User is logged in; cart is empty",
        "Add two different products; open cart",
        "Backpack and Bike Light",
        "Both products appear in cart"
    ],
    [
        "TC009", "FR07", "Cart",
        "Remove product",
        "Cart contains a product",
        "Open cart; click Remove",
        "Selected cart item",
        "Product is removed from cart"
    ],
    [
        "TC010", "FR08", "Cart",
        "Verify product price consistency",
        "User is logged in; cart is empty",
        "Record catalogue price; add product; compare cart price",
        "Sauce Labs Backpack",
        "Product name and price match across pages"
    ],
    [
        "TC011", "FR09", "Checkout",
        "Valid checkout information",
        "Cart contains a product",
        "Click Checkout; enter valid information; click Continue",
        "Test / User / 500001",
        "Checkout overview page opens"
    ],
    [
        "TC012", "FR10", "Checkout",
        "Missing first name",
        "Cart contains a product",
        "Click Checkout; leave first name empty; fill remaining fields; continue",
        "Empty first name",
        "Required field validation appears"
    ],
    [
        "TC013", "FR11", "Checkout",
        "Verify order total",
        "Checkout overview is open",
        "Compare sum of item prices and displayed tax with total",
        "Displayed prices and tax",
        "Subtotal equals item prices; total equals subtotal plus tax"
    ],
    [
        "TC014", "FR12", "Orders",
        "Complete order workflow",
        "Checkout overview is open",
        "Click Finish",
        "Demonstration order",
        "Order confirmation is displayed"
    ],
    [
        "TC015", "FR13", "Logout",
        "Verify logout",
        "User is logged in",
        "Open menu; click Logout",
        "Active user session",
        "User returns to login page"
    ]
]

for test in tests:
    ws.append(test + ["", "Not Executed"])

for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.alignment = Alignment(vertical="center", wrap_text=True)

widths = [14, 16, 18, 28, 32, 55, 32, 48, 48, 18]

for index, width in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(index)].width = width

for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(
            vertical="center",
            wrap_text=True
        )
    row[-1].fill = PatternFill("solid", fgColor="FFF2CC")

for row_number in range(2, ws.max_row + 1):
    ws.row_dimensions[row_number].height = 55

ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions

wb.save("manual_testing/Test_Cases.xlsx")

print("Successfully created 15 manual test cases.")
print("All test cases are marked Not Executed.")
