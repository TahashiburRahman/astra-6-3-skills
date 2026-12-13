---
name: reconciliation-exception-list
description: Use when preparing a non-advisory bookkeeping reconciliation from supplied ledger and statement extracts and you need unmatched or ambiguous items separated.
---

Pin currency, date range, and signed debit/credit convention. Match stable references first; use exact amounts and date bounds only as documented, and keep one-to-many or repeated amounts as candidates rather than forcing matches.

Recompute opening plus movements equals closing separately on both sides. Return matched, duplicate, timing, and unresolved lists with source IDs. Don't invent entries, post transactions, or give accounting/tax conclusions; route exceptions to the responsible reviewer.
