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

// Timed exam mix per subject (25 questions); see lib/subjects.js for the rules.
export const MOCK_MIX = { Easy: 15, Medium: 6, Hard: 4 };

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
