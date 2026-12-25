def first_numeric_difference(expected, actual):
    for key in expected:
        if key not in actual or expected[key] != actual[key]: return key
    for key in actual:
        if key not in expected: return key
    return None
