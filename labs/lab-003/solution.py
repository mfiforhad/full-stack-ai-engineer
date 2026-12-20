def paid_rows(rows):
    return sorted((row for row in rows if row["status"] == "paid"), key=lambda row: int(row["amount"]))
