def format_report(rows):
    totals = {}
    for category, amount, _account in rows:
        totals[category] = totals.get(category, 0) + amount
    lines = [f"{name}: {amount} cents" for name, amount in sorted(totals.items())]
    lines.append(f"Total: {sum(row[1] for row in rows)} cents")
    return "\n".join(lines)
