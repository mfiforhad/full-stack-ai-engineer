def mean(values):
    if not values: raise ValueError("mean requires at least one value")
    return sum(values)/len(values)
def median(values):
    if not values: raise ValueError("median requires at least one value")
    ordered=sorted(values); middle=len(ordered)//2
    if len(ordered)%2: return ordered[middle]
    return (ordered[middle-1]+ordered[middle])/2
def population_variance(values):
    if not values: raise ValueError("variance requires at least one value")
    center=mean(values)
    return sum((value-center)**2 for value in values)/len(values)
