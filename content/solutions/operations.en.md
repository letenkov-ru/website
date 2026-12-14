---
title: IT operations automation
description: "Gather metrics and events around an outage so on-call engineers can test diagnostic hypotheses."
---

## Who it helps

Operations teams manually comparing charts, logs and recent changes when latency rises.

## How it works

Collect service metrics, log excerpts and release history around the alert time. Each suggestion links to an observation.

## What the pilot needs

Reproduce a known fault in a test environment with synthetic logs and an established cause.

## Implementation and handover

Start with read-only collection. I deliver a diagnostic script and an on-call guide. An engineer decides whether to change the system.

## How to evaluate the result

Compare time to the first verified hypothesis with manual investigation. Check which suggestions were misleading for incidents with similar symptoms.
