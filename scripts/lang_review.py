#!/usr/bin/env python3
"""Igbo and Hausa review (Dec 2026): remove repeats, fix wrong answers and spellings.
Edits questions/BECE_Igbo_Language_1000.csv and questions/BECE_Hausa_1000.csv in place. Safe to run again.
Then: node scripts/csv2json.mjs and copy app/public/data/*.json to flutter_examready/assets/data/."""
import csv, io, re, zlib
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

IGBO_REMOVE = [905,249,869,901,870,745,892,246,245,746,906,247,242,743,248,747,893,895,742,891,894,744,883,250,741,244,243,904,902,903,957,959,634,644,406,849,866,643,639,405,403,881,637,638,898,879,880,899,900,864,865,750,963,951,966,967,964,952,956,965,871,872,873,875,876,877,878,896,897,884,882,885,
               289,757,785,787,756,762]
def W(correct, wrong, q=None, e=None):
    d = {"correct": correct, "wrong": wrong}
    if q: d["q"] = q
    if e: d["e"] = e
    return d
IGBO_FIX = {
    17: W("anyanwụ", ["ọnwa", "kpakpando", "igwe"]),
    18: W("ọnwa", ["anyanwụ", "kpakpando", "igwe"]),
    19: W("kpakpando", ["anyanwụ", "ọnwa", "igwe"]),
    20: W("igwe ojii", ["anyanwụ", "ikuku", "mmiri"]),
    21: W("mmiri ozuzo", ["mmiri", "anwụ", "ikuku"]),
    22: W("ikuku", ["mmiri", "ọkụ", "mmụọ"]),
    32: W("abụ", ["akụkọ", "ihe", "okwu"]),
    253: W("iri nri", ["ịga", "ịme", "ịhụ"]),
    260: W("ide", ["ịgụ akwụkwọ", "ịga", "ịhụ"], e="'Write' is 'ide' in Igbo."),
    267: W("ibe", ["ịga", "ịda", "ịme"], e="'To cut' is 'ibe' in Igbo, as in 'ibe anụ' (to cut meat)."),
    269: W("ịrịgo", ["ịda", "ịga", "iri nri"], q="Which of the following is to climb in Igbo?", e="'To climb' is 'ịrịgo' in Igbo."),
    287: W("Ana m eme", ["Ana m aga", "Ana m abịa", "Ana m ahụ"], q="Which of the following is 'I am doing' in Igbo?", e="'I am doing' is 'Ana m eme' in Igbo."),
    290: W("Ana m akwụsị", ["Ana m aga", "Ana m eme", "Ana m abịa"], q="Which of the following is 'I am stopping' in Igbo?", e="'I am stopping' is 'Ana m akwụsị' in Igbo."),
    521: W("nke mbụ", ["nke abụọ", "nke atọ", "nke anọ"], e="First is 'nke mbụ' in Igbo."),
    522: W("nke abụọ", ["nke mbụ", "nke atọ", "nke anọ"]),
    523: W("nke atọ", ["nke mbụ", "nke abụọ", "nke anọ"]),
    524: W("nke anọ", ["nke mbụ", "nke abụọ", "nke atọ"]),
    525: W("taa", ["ụnyaahụ", "echi", "oge"], e="Today is 'taa' in Igbo."),
    526: W("ụnyaahụ", ["taa", "echi", "oge"]),
    527: W("echi", ["taa", "ụnyaahụ", "oge"], e="Tomorrow is 'echi' in Igbo."),
    528: W("ugbu a", ["oge", "echi", "ụnyaahụ"]),
    529: W("mgbe niile", ["mgbe ụfọdụ", "echi", "ụnyaahụ"], e="Always is 'mgbe niile' in Igbo."),
    530: W("ọ dịghị mgbe", ["mgbe niile", "mgbe ụfọdụ", "ugbu a"], e="Never is 'ọ dịghị mgbe' in Igbo."),
    531: W("mgbe ụfọdụ", ["mgbe niile", "ugbu a", "echi"]),
    532: W("ọtụtụ mgbe", ["ọ dịghị mgbe", "ugbu a", "ụnyaahụ"], e="Often is 'ọtụtụ mgbe' (many times) in Igbo."),
    533: W("ụbọchị", ["izu", "afọ", "awa"], e="Day is 'ụbọchị' in Igbo."),
    535: W("afọ", ["izu", "ọnwa", "ụbọchị"]),
    536: W("izu", ["afọ", "ọnwa", "ụbọchị"]),
    537: W("awa", ["nkeji", "ụbọchị", "izu"]),
    538: W("nkeji", ["awa", "ụbọchị", "izu"]),
    539: W("ehihie", ["abalị", "ụtụtụ", "mgbede"], q="Which of the following is midday (afternoon) in Igbo?", e="Midday or afternoon is 'ehihie' in Igbo."),
    540: W("abalị", ["ehihie", "ụtụtụ", "mgbede"]),
    766: W("ndị enyemaka na-enyere aka", ["ndị enyemaka na-eri", "ndị enyemaka na-anọ", "ndị enyemaka na-ahụ"]),
    789: W("ndị nọọsụ na-enyere aka", ["ndị nọọsụ na-eri", "ndị nọọsụ na-anọ", "ndị nọọsụ na-ahụ"]),
}
IGBO_WORDS = [("na-erịa", "na-eri"), ("na-ehụ", "na-ahụ"), ("ịdee", "ide"), ("ikuwu", "ikwu"),
              ("ubochi", "ụbọchị"), ("asato", "asatọ"), ("itolu", "itoolu"), ("ndị dọktọ ", "ndị dọkịta ")]

HAUSA_REMOVE = [332,333,334,335,336,338,339,340,341,343,344,353,354,356,358,360,361,362,363,364,
                524,526,527,529,530,533,502,503,504,505,506,752,753,754,755,756,757,759,760,761,
                764,765,766,777,779,811,813,816,817,873,874,875,876,877,878,879]
HAUSA_FIX = {
    31: W("ido", ["hannu", "kai", "kunne"], e="Eye is 'ido' in Hausa; the plural 'eyes' is 'idanu'."),
    255: {"e": "Ina karatu = I am reading."},
    257: W("Ina saye", ["Ina sayarwa", "Ina cin abinci", "Ina tafiya"], e="Ina saye = I am buying. Ina sayarwa = I am selling."),
    259: {"q": "What is the Hausa for 'I saw'?", "e": "Na gani = I saw."},
    274: {"q": "What is the Hausa for 'Stop! / Stand still!'?", "e": "Tsaya! = Stop! or Stand still!"},
    283: W("Yarinyar ƙarama ce", ["Yarinyar babba ce", "Yarinyar fara ce", "Yarinyar baƙa ce"]),
    538: W("fitowar rana", ["faɗuwar rana", "dare", "iska"], e="Sunrise is 'fitowar rana' in Hausa."),
    539: W("faɗuwar rana", ["fitowar rana", "dare", "safe"], e="Sunset is 'faɗuwar rana' in Hausa."),
}
HAUSA_TEXT = [("Na gani kare", "Na ga kare"), ("Kofa tana a rufe", "Ƙofa a rufe take"), ("Kofa tana a bude", "Ƙofa a buɗe take"),
              ("Na saya riga", "Na sayi riga"), ("Ina so ruwa", "Ina son ruwa"), ("Ina karanta littafi = I am reading", "Ina karatu = I am reading")]
HAUSA_WORDS = {"kudi": "kuɗi", "daya": "ɗaya", "hudu": "huɗu", "kofa": "ƙofa", "Kofa": "Ƙofa", "dalibi": "ɗalibi",
               "karami": "ƙarami", "Karami": "Ƙarami", "karama": "ƙarama", "alkalami": "alƙalami", "kwai": "ƙwai",
               "baki": "baƙi", "Baki": "Baƙi", "dadi": "daɗi", "bude": "buɗe", "minita": "minti", "ganyen": "ganye",
               "sarkin": "sarki", "faduwar": "faɗuwar", "Ina saya": "Ina saye"}


def place(r, c, fx):
    if "q" in fx:
        r[c["Question"]] = fx["q"]
    if "correct" in fx:
        pos = zlib.crc32(r[c["Question"]].encode()) % 4
        opts = list(fx["wrong"]); opts.insert(pos, fx["correct"])
        for i, L in enumerate("ABCD"):
            r[c[L]] = opts[i]
        r[c["Answer"]] = "ABCD"[pos]
    if "e" in fx:
        r[c["Explanation"]] = fx["e"]


def run(fname, remove, fixes, text, words):
    path = ROOT / "questions" / fname
    rows = list(csv.reader(io.StringIO(path.read_text(encoding="utf-8-sig"))))
    header, body = rows[0], rows[1:]
    c = {h.strip(): i for i, h in enumerate(header)}
    out = []
    for r in body:
        n = int(r[c["No"]])
        if n in remove:
            continue
        for col in ["Question", "A", "B", "C", "D", "Explanation"]:
            s = r[c[col]]
            for a, b in text:
                s = s.replace(a, b)
            for a, b in (words.items() if isinstance(words, dict) else words):
                s = re.sub(r"(?<![\wʼ'])" + re.escape(a) + r"(?![\wʼ'])", b, s) if isinstance(words, dict) else s.replace(a, b)
            r[c[col]] = s
        if n in fixes:
            place(r, c, fixes[n])
        out.append(r)
    buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n"); w.writerow(header); w.writerows(out)
    path.write_text("\ufeff" + buf.getvalue(), encoding="utf-8")
    print(fname, len(body), "->", len(out))


run("BECE_Igbo_Language_1000.csv", set(IGBO_REMOVE), IGBO_FIX, [], IGBO_WORDS)
run("BECE_Hausa_1000.csv", set(HAUSA_REMOVE), HAUSA_FIX, HAUSA_TEXT, HAUSA_WORDS)
