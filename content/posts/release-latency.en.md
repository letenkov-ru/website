---
title: The service slowed down after a release. Was it the code?
description: Compare two versions on a fictional timeline and choose a check that can distinguish a regression from a shared delay.
date: 2026-12-14T11:00:00+03:00
solution: operations
---

A rollout started at 10:00. At 10:05 the on-call engineer saw that response time had nearly tripled. Both events appear on one chart. Before connecting them, find requests that the old version was still serving at the same time.

## Establish the timeline

Consider a fictional delivery quote service. The release log records when automation started. The first request reached the new version later. All times below use the same time zone.

- **09:55** — the old version responds in 180 ms.
- **10:00** — rollout preparation starts.
- **10:02** — response time on the old version rises to 510 ms.
- **10:04** — the new version receives its first requests.
- **10:05** — the old version responds in 520 ms and the new one in 530 ms.

These are one-minute medians for a single endpoint. The on-call log shows an alert at 10:05, but the slowdown was already visible at 10:02. Record the first alert and the onset of the problem separately.

## Find comparable requests

If the new version receives only orders with dozens of items while the old one mostly handles single items, the 10 ms gap tells you little. Choose one region, one shipping method and the same range of item counts. Check the request count in each group and examine errors and timeouts separately. Fast error responses can hide slow successful quotes.

In this example, the first slow responses came two minutes before the first request reached the new code. That weakens the case for a slow request handler. Rollout preparation could still have affected a shared resource.

## Choose the next check

Take one slow request from each version and a fast one from before the rollout. Compare the time spent calculating the rate, waiting in a queue and querying a shared directory. If the same step is slow on both versions, check that step across a larger sample.

If only the new version remains slow after matching the request mix, compare the two execution paths in a test environment using identical inputs.

## Hand over a question the next shift can answer

Record the first observed change, the time traffic reached the new version and the evidence that would change your mind. For example, “The old version slowed at 10:02. Both versions have been serving requests since 10:04. We are checking for a shared wait. If wait times stayed flat on comparable requests, compare the calculation itself.” The next engineer can pick up the investigation from there.
