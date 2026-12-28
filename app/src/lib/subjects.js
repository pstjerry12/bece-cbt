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

// ExamReady mocks: fixed sets, the same for every student. Each subject's
// questions are shuffled once with a seed of its name and cut into sets of
// 25; Mock n uses set n of every chosen subject, so no question repeats
// across mocks. The number of mocks is what the smallest subject allows.
function seedOf(text) {
  let h = 2166136261;
  for (const ch of text) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; }
  return h;
}

function seededShuffle(list, seed) {
  const pool = [...list];
  let x = seed || 1;
  const rnd = () => { x ^= x << 13; x >>>= 0; x ^= x >>> 17; x ^= x << 5; x >>>= 0; return x / 4294967296; };
  for (let i = pool.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [pool[i], pool[j]] = [pool[j], pool[i]];
  }
  return pool;
}

export function mockCount(subjects) {
  return Math.max(1, Math.min(...subjects.map(s => Math.floor(s.count / QUESTIONS_PER_SUBJECT))));
}

/** The questions of Mock n (1-based) for one subject. */
export function mockQuestions(questions, slug, n) {
  const sorted = [...questions].sort((a, b) => String(a.id).localeCompare(String(b.id)));
  const pool = seededShuffle(sorted, seedOf("bece-mock|" + slug));
  const sets = Math.max(1, Math.floor(pool.length / QUESTIONS_PER_SUBJECT));
  const k = (n - 1) % sets;
  return pool.slice(k * QUESTIONS_PER_SUBJECT, (k + 1) * QUESTIONS_PER_SUBJECT);
}
