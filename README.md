# ExamReady: Junior WAEC CBT

CBT practice app for Nigerian JSS3 students preparing for the Junior WAEC / BECE (2027).

- Live web app: https://bece-cbt.vercel.app
- Repo: https://github.com/pstjerry12/bece-cbt (branch `master`)
- Android package: `examready_junior_waec`

## What it does
10 subjects x 1,000 questions. Timed mock exams (pick 4 subjects, 15 questions each, 1 hour per subject), learn mode with explanations, topic drills, missed-question review, and progress with grade estimates.

## Layout
| Folder | Purpose |
|---|---|
| `app/` | React 18 + Vite web app (Vercel root directory). Progress is saved in localStorage. |
| `app/public/data/` | Question bank JSON served to the web app |
| `flutter_examready/` | Flutter Android app. The same JSON is bundled in `assets/data/` |
| `questions/` | CSV source banks and generator scripts |
| `scripts/csv2json.mjs` | Converts CSV to JSON |

## Run the web app
```
cd app
npm ci
npm run dev
```

## Build the Android release
```
cd flutter_examready
flutter build appbundle --release
```
Needs `android/key.properties` and the upload keystore. Both are git-ignored. Never commit them.

## Updating questions
Edit the CSVs in `questions/`, run `node scripts/csv2json.mjs`, then copy the JSON from `app/public/data/` into `flutter_examready/assets/data/` so both apps stay identical.
