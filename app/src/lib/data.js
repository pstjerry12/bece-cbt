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

// BECE grades (A, B, C, P, F) as a practice estimate, out of 100
export function gradeFor(pct) {
  if (pct >= 80) return { grade: "A", label: "Distinction", note: "Excellent work" };
  if (pct >= 60) return { grade: "B", label: "Upper Credit", note: "A few more marks for a Distinction" };
  if (pct >= 50) return { grade: "C", label: "Lower Credit", note: "Practise your weak topics to go higher" };
  if (pct >= 40) return { grade: "P", label: "Pass", note: "Use Topic Drill on your weak topics" };
  return { grade: "F", label: "Fail", note: "Use Learn mode to build the basics" };
}
