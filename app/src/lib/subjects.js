// Junior WAEC (BECE) practice rules and subject groups, matching the
// Junior WAEC CBT phone app (built from the JAMB app).

export const ENGLISH = "english-language";
export const MAX_SUBJECTS = 4;           // English + up to 3 more
export const QUESTIONS_PER_SUBJECT = 25;
export const EXAM_MINUTES = 90;

const GROUPS = [
  { heading: "English", icon: "📘", slugs: [ENGLISH] },
  { heading: "Sciences", icon: "🧪", slugs: ["mathematics", "basic-science", "computer-studies", "physical-health-education"] },
  { heading: "Commercial and Vocational", icon: "💼", slugs: ["business-studies", "pre-vocational-studies"] },
  { heading: "Arts and Social Studies", icon: "🎨", slugs: ["christian-religious-studies", "history", "national-values-education", "cultural-creative-arts"] },
  { heading: "Languages", icon: "🗣️", slugs: ["french-language", "hausa", "igbo-language", "yoruba-language"] },
];

/** Subjects of the index grouped as on the app's home screen. */
export function groupSubjects(subjects) {
  const bySlug = new Map(subjects.map(s => [s.slug, s]));
  const used = new Set();
  const groups = GROUPS.map(g => {
    const items = g.slugs.map(s => bySlug.get(s)).filter(Boolean);
    items.forEach(s => used.add(s.slug));
    return { ...g, items };
  }).filter(g => g.items.length);
  const other = subjects.filter(s => !used.has(s.slug));
  if (other.length) groups.push({ heading: "Other subjects", icon: "📚", items: other });
  return groups;
}

/** English first, then the order the student ticked. */
export function examOrder(slugs) {
  return [...slugs.filter(s => s === ENGLISH), ...slugs.filter(s => s !== ENGLISH)];
}
