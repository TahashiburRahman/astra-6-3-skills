---
name: webhook-consumer-contract
description: Use when implementing an authorized inbound business event consumer.
---

# Webhook Consumer Contract

1. Record event identity, schema, delivery acknowledgement and trusted verification boundary from the integration contract.
2. Separate durable intake from downstream effects, and define safe handling for duplicate and out-of-order events.
3. Return retention and reprocessing policy with synthetic event traces; do not poll or contact a live integration by default.
