import csv, sys, collections, re

def norm(s):
    return re.sub(r'\s+', ' ', s.strip().lower())

def check(path):
    issues = []
    ans, diff, stems, topics = collections.Counter(), collections.Counter(), {}, collections.Counter()
    with open(path, newline='', encoding='utf-8') as f:
        r = csv.reader(f)
        header = next(r)
        if header != ['No','Exam','Subject','Topic','Question','A','B','C','D','Answer','Explanation','Difficulty']:
            issues.append((0, 'header', header))
        for i, row in enumerate(r, 2):
            if len(row) != 12:
                issues.append((i, 'cols', len(row)))
                continue
            no, exam, subj, topic, q, a, b, c, d, an, ex, df = row
            an_u = an.strip().upper()
            ans[an_u] += 1
            diff[df.strip()] += 1
            topics[topic] += 1
            stems.setdefault(norm(q), []).append(i)
            opts = {'A': a, 'B': b, 'C': c, 'D': d}
            for k, v in opts.items():
                if not v.strip():
                    issues.append((i, 'empty option', k))
            on = {k: norm(v) for k, v in opts.items()}
            if len(set(on.values())) < 4:
                issues.append((i, 'dup options', sorted(set(on.values()))))
            if an_u not in ('A','B','C','D'):
                issues.append((i, 'bad answer', an))
            elif norm(opts[an_u]) in ('', 'no', 'n/a', 'none'):
                issues.append((i, 'empty answer text', opts[an_u]))
            blob = ' '.join([q, a, b, c, d, ex])
            if re.search(r'\bwait\b', blob, re.I) or '...' in blob:
                issues.append((i, 'artifact wait/...', norm(blob)[:100]))
    dups = {k: v for k, v in stems.items() if len(v) > 1}
    print('==', path)
    print('rows:', sum(diff.values()), '| answers:', dict(sorted(ans.items())), '| difficulty:', dict(diff))
    print('topics:', len(topics), dict(sorted(topics.items(), key=lambda x: -x[1])[:8]))
    if dups:
        print('duplicate stems:', len(dups))
        for k, v in list(dups.items())[:25]:
            print('  lines', v, '->', k[:90])
    if issues:
        print('issues:', len(issues))
        for it in issues[:50]:
            print('  line', it[0], '->', it[1], it[2] if len(it) > 2 else '')
    else:
        print('issues: none')
    print()

for p in sys.argv[1:]:
    check(p)
