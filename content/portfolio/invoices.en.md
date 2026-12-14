---
title: Matching invoices to orders
description: Inspect four fictional invoices, including a mismatched amount, a repeated number and an unknown order.
weight: 20
evidence_type: demo
result: See which invoices an accountant should review manually and what triggered each warning.
solution: documents
service: discovery
order: Order
invoice: Invoice
amount: Invoice amount
expected: Order amount
missing: Order not found
duplicate: Repeated number
mismatch: Amounts differ
match: Amounts match
flagged: Need review
---

## The task

A second copy of an invoice can slip through even when its amount matches the order. This demo applies reconciliation rules to a small fictional register.

## Rules

Read the invoices from top to bottom. Check whether the invoice number has already appeared. Then look up the order and compare the amounts in roubles if the order exists. Expand a row to inspect the inputs.

{{< invoice-check >}}

## Before a pilot

This example covers one supplier and one currency. A real workflow would need supplier identifiers, partial payment rules and a process for corrected invoices. Matching amounts alone do not authorise payment. The demo does not extract data from documents or connect to accounting software.
