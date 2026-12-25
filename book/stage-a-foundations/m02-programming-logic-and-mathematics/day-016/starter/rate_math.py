from decimal import Decimal, ROUND_HALF_UP

def percent_of(amount, percent):
    raise NotImplementedError("Calculate amount * percent / 100 and quantize to cents.")

def apply_rate(amount, rate):
    raise NotImplementedError("Apply a rate represented as a decimal, then round to cents.")
