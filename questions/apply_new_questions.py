"""Replace retired rows in a subject CSV with newly written questions.

usage: apply_new_questions.py <csv> <new.txt> [<new2.txt> ...]
New-question line format: TOPICCODE|E/M/H|question|correct|wrong1|wrong2|wrong3|explanation
Each new question takes over the row (and id) of a retired question of the same
difficulty, so the subject stays at 1000 rows and the difficulty split is unchanged
by the swap. Retired rows are chosen from the most repeated question stems.
The correct option position comes from crc32(question) % 4, same as rebalance_csv.py.
"""
import csv, re, sys, zlib, collections

TOPICS = {
    'A': 'Algebra', 'N': 'Numbers & Computation',
    'G': 'Geometry & Measurement', 'D': 'Data, Statistics & Probability',
}
LVL = {'E': 'Easy', 'M': 'Medium', 'H': 'Hard'}

def stem(q):
    return re.sub(r'\d+', '', re.sub(r'[^a-z]', ' ', q.lower()))[:40].strip()

def main(path, news):
    rows = list(csv.reader(open(path, encoding='utf-8', newline='')))
    header, body = rows[0], rows[1:]
    new = []
    for f in news:
        for ln, line in enumerate(open(f, encoding='utf-8'), 1):
            line = line.rstrip('\n')
            if not line.strip():
                continue
            p = line.split('|')
            assert len(p) == 8, f'{f}:{ln} has {len(p)} fields'
            code, lv, q, ok, w1, w2, w3, ex = p
            code = TOPICS.get(code, code)  # math uses A/N/G/D codes; others give the full topic name
            assert lv in LVL, f'{f}:{ln} bad difficulty {lv}'
            assert len({ok, w1, w2, w3}) == 4, f'{f}:{ln} duplicate options'
            new.append((code, LVL[lv], q, ok, [w1, w2, w3], ex))
    known = {r[3] for r in body}
    for n in new:
        if n[0] not in known:
            print('WARNING: new topic name not in this subject:', n[0])
    existing = {r[4].strip().lower() for r in body}
    new = [n for n in new if n[2].strip().lower() not in existing]
    newc = collections.Counter(n[1] for n in new)
    cur = collections.Counter(r[11] for r in body)
    # retire enough rows per level that the subject ends at 700 Easy / 200 Medium / 100 Hard
    target = {'Easy': 700, 'Medium': 200, 'Hard': 100}
    need = collections.Counter()
    for lv in target:
        need[lv] = cur[lv] + newc[lv] - target[lv]
        assert need[lv] >= 0, f'{lv}: too few existing rows to reach {target[lv]} after adding {newc[lv]}'
    assert sum(need.values()) == len(new), 'new question count must keep the subject at 1000'
    # rank rows by how repeated their stem is (non-first members of big groups first)
    groups = collections.defaultdict(list)
    for i, r in enumerate(body):
        groups[stem(r[4])].append(i)
    cands = collections.defaultdict(list)
    for g in sorted(groups.values(), key=len, reverse=True):
        for i in g[1:]:
            cands[body[i][11]].append(i)
    # fallback: broader stem grouping (first 20 letters) for any shortfall
    broad = collections.defaultdict(list)
    for i, r in enumerate(body):
        broad[stem(r[4])[:20]].append(i)
    cands2 = collections.defaultdict(list)
    for g in sorted(broad.values(), key=len, reverse=True):
        for i in g[1:]:
            cands2[body[i][11]].append(i)
    retire = {}
    for lv, n in need.items():
        pool = list(cands[lv])
        seen = set(pool)
        pool += [i for i in cands2[lv] if i not in seen]
        if len(pool) < n:
            print(f'WARNING: only {len(pool)} repeated {lv} rows for {n} new questions')
        retire[lv] = pool[:n]
    used = collections.defaultdict(int)
    # slots may be of a different level than the new question; the level is rewritten
    slots = [i for lv in target for i in retire[lv][:need[lv]]]
    for q, slot in zip(new, slots):
        lv = q[1]
        used[lv] += 1
        topic, _, text, ok, wrong, ex = q
        pos = zlib.crc32(text.encode('utf-8')) % 4
        opts = list(wrong)
        opts.insert(pos, ok)
        r = body[slot]
        r[3], r[4] = topic, text
        r[5:9] = opts
        r[9] = 'ABCD'[pos]
        r[10], r[11] = ex, lv
    csv.writer(open(path, 'w', encoding='utf-8', newline='')).writerows([header] + body)
    print('added', dict(newc), 'retired', dict(need))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
