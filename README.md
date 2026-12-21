# Awesome Payment gateways

Distinguish a repeated delivery from a second fulfillment.

## Decision

Use Stripe as a worked example. An outbound idempotency key protects a retried API call. Incoming notifications need their own handling. For a single fulfillment per paid order, compare event-ID deduplication with an atomic unique order constraint. Two events can refer to one order.

## Reading path

1. [Review webhook retries](https://docs.stripe.com/webhooks)
2. [Compare outbound retries](https://docs.stripe.com/api/idempotent_requests)
3. [Trace payment state](https://docs.stripe.com/payments/payment-intents)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def fulfilled(events):
    return sorted({order for event, order, state in events
                   if state == "succeeded"})

assert fulfilled([("e1","o1","pending")]) == []
assert fulfilled([("e1","o1","succeeded")] * 2) == ["o1"]
assert fulfilled([("e1","o1","succeeded"), ("e2","o1","succeeded")]) == ["o1"]
```

## Limitations

Only synthetic, already verified events are modeled. Verify provider signatures, amounts, currency and order ownership separately. Use durable storage for concurrent workers. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
