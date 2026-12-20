def count_error_lines(lines):
    return sum(1 for line in lines if "error" in line.lower())
