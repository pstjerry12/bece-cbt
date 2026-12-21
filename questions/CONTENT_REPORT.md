# Content Report — new question batches

All answers in the new files were grounded in the shipped `BECE_*_1000.csv`
question→answer pairs (the app's source of truth), then validated:
8 pipe-separated fields per line, 4 distinct options, no question text that
already exists in the CSV, and final CSVs at 1000 rows with 700 E / 200 M /
100 H.

## Batch summary

| Subject | New file | Lines | E/M/H |
|---|---|---|---|
| English | `new_english.txt` (applied earlier) | 120 | 70/30/20 |
| Physical & Health Education | existing rows only | 0 | — |
| Basic Tech / Computer Studies | existing rows only | 0 | — |
| National Values Education | `new_nve.txt` | 40 | 28/8/4 |
| Cultural & Creative Arts | `new_cca.txt` | 50 | 30/12/8 |
| Pre-Vocational Studies | `new_pv.txt` | 40 | 25/10/5 |
| French | `new_french.txt` | 80 | 55/15/10 |
| Hausa | `new_hausa.txt` | 80 | 55/15/10 |
| Igbo | `new_igbo.txt` | 80 | 55/15/10 |

(PHE and Computer Studies carry no new file in this round; their 1000-row
counts were already met. PHE/Computer/NVE/CCA/PV content was reviewed and
kept as written.)

## Needs a native speaker to check

### French
- `new_french.txt` numbers/seasons block: **hier** = yesterday and
  **demain** = tomorrow are marked Hard under *Numbers, Days and Months*.
  The words are standard, but a French speaker should confirm the level
  labels.
- All 46 vocabulary items (pomme, banane, oiseau, livre, …) are grounded in
  the CSV's own answer keys; no independent verification was done.

### Hausa
- All 80 lines are grounded in `BECE_Hausa_1000.csv` answer pairs
  (glosa→answer lists extracted from the shipped CSV). Items to spot-check:
  - `Na tafi kasuwa` = "I went to the market" (reading).
  - `Kofa tana a rufe` = "The door is closed" (reading).
  - `Doki yana gudu` = "The horse is running" (reading).
  - `Ina jin tsoro` = "I am afraid" (reading).
  - `Zan tafi` / `Za ka tafi` / `Za mu tafi` (future forms, Hard).
- The earlier on-disk draft contained fabricated answers (e.g. woman=aisha,
  man=muquidje, father=ƙarya, mother=ƙuri) and 11 invented month names
  (Kannoni, Kokki, Kwari, …). All of these have been deleted; no invented
  item remains in the applied file.

### Igbo
- All 80 lines are grounded in `BECE_Igbo_Language_1000.csv` answer pairs.
  Spot-check candidates:
  - Compound numbers: **iri na otu** (11), **iri na abụọ** (12), …
    **iri na itolu** (19), **iri abụọ** (20).
  - Verb infinitives: **ịcha** (to cut), **ịda** (to fall), **ịkụ**
    (to strike), **ịrịgo** (to rise), **ịbụ** (to be), **ịṅụ mmiri**
    (to drink).
  - `ngwa ọrụ` = "tool" (the CSV keys it as *ngwa ọrụ*; diacritic spelling
    should be confirmed).
  - The earlier on-disk draft contained garbled items (eye=akwụkwọ,
    teacher=osōsọ̀, "agwo" verb forms, invented numbers ọtụtụ/iralu/̀nàà́,
    and 4 ungrounded story-reading items). All deleted; none remain in the
    applied file.

## Scanner
`scan_answer_key.py` before: 412 pre-existing flags; after this round: 407
(5 pre-existing rows retired, 0 new flags after rewriting 20 flagged
explanations to stop mentioning non-keyed option words).
