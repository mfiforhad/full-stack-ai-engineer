def _checked(values):
    if not values:
        raise ValueError("at least one observation is required")
    if any(not isinstance(value,(int,float)) or isinstance(value,bool) for value in values):
        raise TypeError("observations must be numbers")
    return [float(value) for value in values]

def mean(values: list[float]) -> float:
    data=_checked(values)
    return sum(data)/len(data)

def median(values: list[float]) -> float:
    data=sorted(_checked(values))
    middle=len(data)//2
    if len(data)%2:
        return data[middle]
    return (data[middle-1]+data[middle])/2

def population_variance(values: list[float]) -> float:
    data=_checked(values)
    average=sum(data)/len(data)
    return sum((value-average)**2 for value in data)/len(data)
