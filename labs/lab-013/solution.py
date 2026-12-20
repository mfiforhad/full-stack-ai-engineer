def total_by_key(rows, key_name, value_name):
    totals={}
    for row in rows:
        key=row[key_name]; totals[key]=totals.get(key,0)+row[value_name]
    return totals
