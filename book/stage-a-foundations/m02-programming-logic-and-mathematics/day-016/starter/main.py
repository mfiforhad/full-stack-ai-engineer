from decimal import Decimal, ROUND_HALF_EVEN

def apply_rate(amount, rate, rounding=ROUND_HALF_EVEN, places=2) -> Decimal:
    """Return amount multiplied by (1 + rate), quantized to places."""
    # TODO: reject float inputs, convert strings/ints to Decimal, quantize.
    raise NotImplementedError

def percent_of(amount, percentage, rounding=ROUND_HALF_EVEN, places=2) -> Decimal:
    """Return percentage of amount using an explicit rounding policy."""
    # TODO: convert percentage to a ratio and quantize.
    raise NotImplementedError
