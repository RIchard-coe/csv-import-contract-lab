import csv

class ImportRejected(ValueError):
    pass

def load(path, *, encoding='utf-8', delimiter=','):
    # Demonstration policy, not a general-purpose production importer.
    try:
        with open(path, encoding=encoding, newline='') as stream:
            rows = list(csv.reader(stream, delimiter=delimiter, strict=True))
    except csv.Error as exc:
        raise ImportRejected('csv_syntax') from exc
    if not rows:
        raise ImportRejected('empty_file')
    header = rows[0]
    if not header or any(name == '' for name in header):
        raise ImportRejected('empty_header')
    if len(set(header)) != len(header):
        raise ImportRejected('duplicate_header')
    for number, row in enumerate(rows[1:], 2):
        if len(row) != len(header):
            raise ImportRejected('row_width:' + str(number))
    return rows
