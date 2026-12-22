# Practice: Review a shipping-threshold change

**Time:** 10–12 minutes · **Needs:** Python 3, no third-party packages

## Criterion

A synthetic order with a subtotal of at least **5,000 cents** gets free shipping. A smaller subtotal pays **499 cents**. Subtotals are integer cents, so the exact boundary is unambiguous.

## Implement & Document (3 minutes)

The focused fix is to include the exact threshold. The previous condition used `>`:

```diff
-    if subtotal_cents > FREE_SHIPPING_THRESHOLD_CENTS:
+    if subtotal_cents >= FREE_SHIPPING_THRESHOLD_CENTS:
```

The current implementation is in [`practice/shipping.py`](practice/shipping.py). It uses integer cents and the standard library only.

## Review a Pull Request (2 minutes)

**Finding — Medium:** The old `>` comparison charged standard shipping for an order of exactly 5,000 cents, contrary to the criterion. Reproduce it by calling `shipping_cost_cents(5000)`; the expected result is `0`, not `499`. The boundary test below catches this regression.

This is a synthetic review finding for the pre-fix change; it is not a finding against the current implementation.

## Validate & Hand Off (3 minutes)

From the repository root, run:

```sh
python3 -m unittest discover -s examples/practice -p 'test_*.py'
```

Copyable evidence from a passing run:

```text
...
----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

The tests cover one subtotal below, exactly at, and one above the threshold. They verify the local function only; they do not claim to test a live checkout or payment system.

**Example Product Owner handoff**

> **Change:** Orders at or above $50 now receive free shipping.
> **Verified:** The three local boundary tests passed with Python's standard-library `unittest`.
> **Open:** No checkout integration or deployed environment was tested.
> **Product Owner check:** Try a $49.99 order and a $50.00 order. Expect $4.99 shipping on the first and free shipping on the second. Does that match the intended offer?

## Try it locally (2 minutes)

Temporarily change `>=` back to `>` in `practice/shipping.py` and rerun the command. The exact-threshold test should fail; restore `>=` and confirm all three tests pass. This is a quick way to see how a focused boundary test supports both review and handoff.
