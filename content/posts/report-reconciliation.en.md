---
title: Why two March reports show different totals
description: Use three orders to separate timing differences from a missing payment and check the reconciliation one row at a time.
date: 2026-12-14T10:00:00+03:00
solution: reporting
---

Sales reported 120,000 rubles in March, but the receipts report shows only 90,000. Where did the other 30,000 go? Start by asking which event adds a row to each report. In this fictional example, sales counts confirmed orders and the second report counts payments received.

## Rebuild both totals

Three orders are enough for this check. Each has an ID, a confirmation date and a payment history. All amounts are in rubles. There are no refunds in this example.

- **A** was confirmed on 5 March for 70,000. The full payment arrived that day.
- **B** was confirmed on 29 March for 50,000. The buyer paid 10,000 in March and another 40,000 in April.
- **C** was confirmed in February for 10,000. Payment arrived on 2 March.

By confirmation date, March includes A and B. That gives 70,000 + 50,000 = **120,000**. By payment date, March includes receipts for all three orders. That gives 70,000 + 10,000 + 10,000 = **90,000**.

## Explain each difference

For order B, subtract the 40,000 received in April. For order C, add the 10,000 received for a February order. The figures reconcile to the ruble.

**120,000 − 40,000 + 10,000 = 90,000.**

If you start with March orders and look up their payments, order C disappears entirely. You get 80,000. To catch this error, collect order IDs from both reports. Sum the payments for each order within the period before matching them. Otherwise two payments can cause the same order amount to be counted twice.

## Check that the process catches an error

Remove the March payment for B from a test copy. Keep the control total for receipts unchanged. The check should flag a 10,000 shortfall. Identifying the specific order requires an independent list of payments with order IDs. The total alone tells you only the size of the discrepancy.

## Leave a repeatable check for the team

Name the reports “Confirmed orders” and “Payments received”. Record the event, period boundaries and rule for partial payments beside each one. Keep the three orders as a test case. When the data source changes, a colleague can repeat the calculation and point to the row that changed the result.
