---
title: Systems integration
description: "Move orders from a CRM into accounting and check retries for duplicate records."
---

## Who it helps

Sales and accounting teams reconciling orders and correcting duplicates at day’s end.

## How it works

I map fields and assign a stable identifier to each order so a retry can locate the existing record.

## What the pilot needs

Use interface specifications, a test environment and fictional orders. Include a cancellation and a retry after a connection loss.

## Implementation and handover

I test one direction and deliver the code, field map and replay instructions. Reverse price synchronisation needs separate rules.

## How to evaluate the result

Reconcile sent and received order counts, amounts and currencies. Resend orders and check for new duplicates.
