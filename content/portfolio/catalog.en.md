---
title: Two catalogs in two languages
description: How letenkov.ru connects business problems to engineering services and checks links before publication.
weight: 10
sources:
  - label: Release v0.3.0
    url: https://github.com/letenkov-ru/website/releases/tag/v0.3.0
  - label: Catalog checks
    url: https://github.com/letenkov-ru/website/blob/v0.3.0/scripts/check.py
evidence_type: project
result: In v0.3.0 each of the 14 solutions links to at least one of seven services. The site generates the return links automatically.
solution: documents
service: discovery
---

## The task

One visitor knows the problem. Another is looking for a specific service. My site needs an entry point for each visitor. Switching between English and Russian should keep the selected topic.

## How it works

As the site owner, I set the direction and approved the release. A single file records the solution identifiers associated with each service. Hugo builds links in both directions from that list. Markdown files hold the text separately.

## Check it on the site

Open Document workflows, choose Discovery and switch languages. On the Диагностика page, select Документооборот under related solutions. You will be back at the original topic in Russian.

## Limits

Version v0.3.0 verified 22 pairs of links in each language. Tests catch missing translations, repeated links and unknown identifiers. They cannot establish whether visitors understand the copy or how many enquiries the site generates.
