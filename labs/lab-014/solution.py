def first_mismatch(expected, actual):
    for index,(left,right) in enumerate(zip(expected,actual)):
        if left != right: return index
    return min(len(expected),len(actual)) if len(expected)!=len(actual) else None
