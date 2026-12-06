# Commerce360 - Dairy Subscription and Payment Test Cases

## Objective

Design requirement-based test cases for a proposed
dairy and edible oils e-commerce platform.

These scenarios are inspired by the K Fresh internship
job description.

## Scope and Assumptions

- Customers have registered accounts.
- Products and delivery locations are available.
- The platform supports recurring milk subscriptions.
- Payments are tested using sandbox services.
- Subscription policies, delivery cut-off times and
  refund rules require business confirmation.
- These test cases are designed but not executed.

---

## SUB001 - Create Milk Subscription

- Type: Positive / Functional
- Priority: High
- Preconditions: Customer is logged in.

### Test Data
- Product: Cow Milk
- Quantity: 1 litre
- Frequency: Daily
- Address: Valid serviceable address
- Start Date: Tomorrow

### Test Steps
1. Log in to the application.
2. Select Cow Milk.
3. Choose the subscription option.
4. Select quantity and delivery frequency.
5. Select delivery address and start date.
6. Complete the required sandbox payment.
7. Confirm the subscription.

### Expected Result
- A unique subscription ID is generated.
- Subscription status becomes Active.
- The correct delivery schedule is created.
- Customer receives confirmation.

### Business Risk
Incorrect scheduling may cause missed or duplicate deliveries.

### Status
Not Executed

---

## SUB002 - Pause Milk Subscription

- Type: Functional / State Transition
- Priority: High
- Preconditions: Customer has an active subscription.

### Test Steps
1. Open My Subscriptions.
2. Select the active subscription.
3. Click Pause Subscription.
4. Choose a valid pause period.
5. Confirm the request.

### Expected Result
- Subscription reflects the scheduled pause.
- Deliveries do not occur during eligible paused dates.
- The delivery schedule is updated correctly.
- Billing follows the agreed subscription policy.

### Business Risk
Customers may receive unwanted deliveries or charges.

### Status
Not Executed

---

## SUB003 - Resume Milk Subscription

- Type: Functional / State Transition
- Priority: High
- Preconditions: Customer has a paused subscription.

### Test Steps
1. Open My Subscriptions.
2. Select the paused subscription.
3. Click Resume Subscription.
4. Select a valid restart date.
5. Confirm the request.

### Expected Result
- Subscription becomes Active on the eligible restart date.
- Future delivery schedules are regenerated correctly.
- Duplicate deliveries are not created.

### Business Risk
Customers may miss deliveries or receive duplicate orders.

### Status
Not Executed

---

## SUB004 - Cancel Milk Subscription

- Type: Functional / State Transition
- Priority: High
- Preconditions: Customer has an active subscription.

### Test Steps
1. Open My Subscriptions.
2. Select the active subscription.
3. Click Cancel Subscription.
4. Confirm cancellation.
5. Verify subscription status and delivery schedule.

### Expected Result
- Subscription status becomes Cancelled according to policy.
- Eligible future deliveries are cancelled.
- Future recurring billing is stopped according to policy.
- Customer receives cancellation confirmation.

### Business Risk
Unwanted deliveries and recurring charges after cancellation.

### Status
Not Executed

---

## PAY001 - Payment Failure Handling

- Type: Negative / Integration Testing
- Priority: Critical
- Preconditions: Customer has products in the cart.
- Environment: Payment gateway sandbox.

### Test Steps
1. Add a product to the cart.
2. Proceed to checkout.
3. Enter valid delivery information.
4. Select an online payment method.
5. Simulate a declined payment using the sandbox.
6. Verify payment and order status.
7. Retry payment using valid sandbox credentials.

### Expected Result
- A clear payment failure message is displayed.
- The failed payment is not marked as successful.
- The order is not incorrectly confirmed as paid.
- Customer can retry safely.
- Successful retry does not create duplicate orders
  or duplicate charges.

### Business Risk
Financial loss, duplicate billing and incorrect order processing.

### Status
Not Executed

---

## Limitations

The actual dairy subscription application and payment
gateway are not available for execution.

These test cases demonstrate test design, business
requirement analysis, risk identification and
expected behaviour validation.
