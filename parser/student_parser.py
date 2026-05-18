
def parse_student(row):
    row[2] = list(map(int, row[2:]))
    return row[:3]
