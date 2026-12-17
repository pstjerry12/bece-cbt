import csv, sys, zlib

for path in sys.argv[1:]:
    with open(path, newline='', encoding='utf-8') as f:
        r = csv.reader(f)
        header = next(r)
        rows = list(r)
    counts = {'A': 0, 'B': 0, 'C': 0, 'D': 0}
    for i, row in enumerate(rows, 1):
        row[0] = str(i)
        an = row[9].strip().upper()
        opts = [row[5], row[6], row[7], row[8]]
        correct_text = opts[['A','B','C','D'].index(an)]
        target = zlib.crc32(row[4].encode('utf-8')) % 4
        letters = ['A', 'B', 'C', 'D']
        new_opts = list(opts)
        new_opts[target] = correct_text
        remaining = [o for j, o in enumerate(opts) if j != letters.index(an)]
        for j in range(4):
            if j == target:
                continue
            new_opts[j] = remaining.pop(0)
        row[5:9] = new_opts
        row[9] = letters[target]
        counts[letters[target]] += 1
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(path, '->', len(rows), 'rows, key:', counts)
