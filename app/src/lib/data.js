// Loads subject data from public/data (offline-capable).
let cache = {};

export async function loadIndex() {
  const res = await fetch(`${BASE}/index.json`);
  return res.json();
}

const BASE = "./data";

export async function loadSubject(slug) {
  if (cache[slug]) return cache[slug];
  const res = await fetch(`${BASE}/${slug}.json`);
  const data = await res.json();
  cache[slug] = data;
  return data;
}

export const MOCK_SUBJECTS = 4; // like JAMB: pick 4 subjects
export const MOCK_TIME_PER_Q = 15; // seconds -> 60 min for 4 subjects x 15 questions is fake; real BECE is ~1h/subject. Use per-subject timing below.
export const MOCK_QUESTIONS_PER_SUBJECT = 15;
export const MOCK_SECONDS_PER_SUBJECT = 3600; // 1 hour per subject, BECE-style
export const MOCK_MIX = { Easy: 10, Medium: 3, Hard: 2 }; // 15 questions per subject

// Grade estimate bands per subject (out of 100)
export function gradeFor(pct) {
  if (pct >= 90) return { grade: "A", label: "Excellent", note: "Distinction level" };
  if (pct >= 80) return { grade: "B", label: "Very Good", note: "High credit" };
  if (pct >= 70) return { grade: "C", label: "Good", note: "Solid credit" };
  if (pct >= 60) return { grade: "D", label: "Credit", note: "Above pass mark" };
  if (pct >= 50) return { grade: "E", label: "Pass", note: "Above the 50% pass line" };
  if (pct >= 40) return { grade: "F5–F6 equivalent", label: "Marginal", note: "Below pass — keep drilling weak topics" };
  return { grade: "F7 equivalent", label: "Fail", note: "Below 40% — use Learn mode to rebuild basics" };
}
