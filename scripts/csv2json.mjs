// Convert questions/BECE_*.csv -> app/public/data/<slug>.json + index.json
import { readFileSync, writeFileSync, mkdirSync, readdirSync } from "node:fs";
import path from "node:path";

const ROOT = path.resolve(import.meta.dirname, "..");
const SRC = path.join(ROOT, "questions");
const OUT = path.join(ROOT, "app", "public", "data");
mkdirSync(OUT, { recursive: true });

function slugify(subject) {
  return subject
    .toLowerCase()
    .replace(/basic tech & computer studies/g, "basic-tech-computer-studies")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
}

function parseCsv(text) {
  text = text.replace(/^﻿/, "");
  const rows = [];
  let cur = [], field = "";
  let inQ = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (inQ) {
      if (c === '"') {
        if (text[i + 1] === '"') { field += '"'; i++; }
        else inQ = false;
      } else field += c;
    } else if (c === '"') inQ = true;
    else if (c === ",") { cur.push(field); field = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      if (field !== "" || cur.length) { cur.push(field); rows.push(cur); cur = []; field = ""; }
    } else field += c;
  }
  if (field !== "" || cur.length) { cur.push(field); rows.push(cur); }
  return rows;
}

const files = readdirSync(SRC).filter(f => f.startsWith("BECE_") && f.endsWith("_1000.csv"));
const index = [];

for (const f of files) {
  const rows = parseCsv(readFileSync(path.join(SRC, f), "utf8"));
  const header = rows[0];
  const col = {};
  header.forEach((h, i) => (col[h.trim()] = i));
  const subject = rows[1][col["Subject"]].trim();
  const slug = slugify(subject);
  const questions = rows.slice(1).map((r, i) => ({
    id: Number(r[col["No"]]) || i + 1,
    topic: r[col["Topic"]].trim(),
    q: r[col["Question"]].trim(),
    options: [r[col["A"]], r[col["B"]], r[col["C"]], r[col["D"]]],
    answer: r[col["Answer"]].trim().toUpperCase(),
    explanation: r[col["Explanation"]].trim(),
    difficulty: r[col["Difficulty"]].trim(),
  }));
  const topics = [...new Set(questions.map(q => q.topic))];
  const perTopic = {};
  for (const t of topics) perTopic[t] = questions.filter(q => q.topic === t).length;
  const data = {
    slug,
    subject,
    exam: "JSS3",
    count: questions.length,
    topics: topics.map((t, i) => ({ name: t, slug: slugify(t), n: perTopic[t], index: i })),
    questions,
  };
  writeFileSync(path.join(OUT, slug + ".json"), JSON.stringify(data));
  index.push({
    slug, subject, display: subject,
    count: questions.length, topics: data.topics,
  });
  console.log(`${f} -> ${slug}.json (${questions.length} q, ${topics.length} topics)`);
}

writeFileSync(path.join(OUT, "index.json"), JSON.stringify({ exam: "JSS3", generated: new Date().toISOString(), subjects: index }));
console.log(`index.json: ${index.length} subjects, ${index.reduce((s, x) => s + x.count, 0)} questions`);
