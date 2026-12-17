import csv, sys, re

def norm(s):
    return re.sub(r'\s+', ' ', s.strip().lower())

for path in sys.argv[1:]:
    header, rows, seen, removed = None, [], {}, []
    with open(path, newline='', encoding='utf-8') as f:
        r = csv.reader(f)
        header = next(r)
        for row in r:
            an = row[9].strip().upper()
            key = (norm(row[4]), norm(row[5]), norm(row[6]), norm(row[7]), norm(row[8]), norm({'A': row[5], 'B': row[6], 'C': row[7], 'D': row[8]}[an]))
            if key in seen:
                removed.append((row[0], row[4][:60]))
                continue
            seen[key] = True
            rows.append(row)
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(header)
        for i, row in enumerate(rows, 1):
            row[0] = str(i)
            w.writerow(row)
    print(path, '->', len(rows), 'rows kept,', len(removed), 'dups removed')
    for no, q in removed[:60]:
        print('  removed line', no, ':', q)
