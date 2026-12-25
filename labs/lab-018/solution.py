def choose_summary(values):
    ordered=sorted(values)
    if not ordered: raise ValueError("sample is empty")
    middle=len(ordered)//2
    median=ordered[middle] if len(ordered)%2 else (ordered[middle-1]+ordered[middle])/2
    return {"mean":sum(ordered)/len(ordered),"median":median}
