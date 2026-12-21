"""Flag questions whose explanation mentions a NON-keyed option (whole-word match).

usage: scan_answer_key.py <csv> ...
Prints one line per flag: subject_csv:row_num|topic|keyed|mentioned_option|explanation_snippet
Exit code 0 = no flags.
"""
import csv, re, sys

def mentions(text, opt):
    t = text.lower()
    o = opt.lower().strip()
    if not o:
        return False
    # word-boundary match that also tolerates option starting with an article
    pat = r'(?<![a-z0-9])' + re.escape(o) + r'(?![a-z0-9])'
    return re.search(pat, t) is not None

def main():
    total = 0
    for path in sys.argv[1:]:
        rows = list(csv.reader(open(path, encoding='utf-8', newline='')))
        header, body = rows[0], rows[1:]
        for i, r in enumerate(body, 2):
            key = r[9]
            if key not in 'ABCD':
                continue
            keyed = r[5:9][ord(key) - 65]
            ex = r[10]
            for opt_idx, opt in enumerate(r[5:9]):
                if opt_idx == ord(key) - 65:
                    continue
                if mentions(ex, opt):
                    total += 1
                    print(f'{path}:{i} | {r[3]} | keyed={key} | mentions={opt!r}')
                    print(f'    Q: {r[4][:90]}')
                    print(f'    X: {ex[:120]}')
    print(f'TOTAL FLAGS: {total}')
    sys.exit(0 if total == 0 else 1)

if __name__ == '__main__':
    main()
