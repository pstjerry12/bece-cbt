// Local progress store (localStorage, offline). Supabase sync can be added later.
const KEY = "bece_cbt_progress_v1";

function load() {
  try {
    return JSON.parse(localStorage.getItem(KEY)) || {
      attempts: {}, // subjectSlug -> { total, correct, byTopic: {topic:{t,c}} }
      quizzes: 0,
      studyMin: 0,
      attemptsCount: {},
      lastDay: null,
      streak: 0,
      bestMock: null, // {scorePct, subjects, date}
      missed: {}, // subjectSlug -> array of question ids
      satisfied: {}, // subjectSlug -> { up: [ids], down: [ids] }
      mastered: {},
      questionsAsked: 0,
    };
  } catch {
    return null;
  }
}

let state = load();

export function getState() {
  if (!state) state = {
    attempts: {}, quizzes: 0, studyMin: 0, attemptsCount: {}, lastDay: null, streak: 0,
    bestMock: null, missed: {}, satisfied: {}, mastered: {}, questionsAsked: 0,
    mockHistory: [],
  };
  return state;
}

export function save() {
  try {
    localStorage.setItem(KEY, JSON.stringify(state));
  } catch { /* storage may be unavailable */ }
}

function today() {
  return new Date().toISOString().slice(0, 10);
}

function bumpStreak() {
  const s = getState();
  const t = today();
  if (s.lastDay === t) return;
  const y = new Date(Date.now() - 86400000).toISOString().slice(0, 10);
  s.streak = s.lastDay === y ? s.streak + 1 : 1;
  s.lastDay = t;
  s.questionsAsked += 1;
}

/**
 * Record one answer.
 * @param subjectSlug, questionId, topic, correct (bool)
 */
export function recordAnswer(subjectSlug, questionId, topic, correct, mode) {
  const s = getState();
  bumpStreak();
  let att = s.attempts[subjectSlug] || { total: 0, correct: 0, byTopic: {} };
  att.total += 1;
  if (correct) att.correct += 1;
  let t = att.byTopic[topic] || { t: 0, c: 0 };
  t.t += 1;
  if (correct) t.c += 1;
  att.byTopic[topic] = t;
  s.attempts[subjectSlug] = att;
  s.attemptsCount[subjectSlug] = (s.attemptsCount[subjectSlug] || 0) + 1;
  s.studyMin += 0.25; // ~15s per question

  if (!correct) {
    const missed = s.missed[subjectSlug] || [];
    if (!missed.includes(questionId)) missed.push(questionId);
    s.missed[subjectSlug] = missed;
  } else {
    const mastered = s.mastered[subjectSlug] || [];
    if (correct && !mastered.includes(questionId) && mode !== "mock") mastered.push(questionId);
    s.mastered[subjectSlug] = mastered;
    // drop from missed when answered right later
    if (s.missed[subjectSlug]) {
      s.missed[subjectSlug] = s.missed[subjectSlug].filter(id => id !== questionId);
    }
  }
  save();
}

/** Record a thumbs up/down on a question's explanation. */
export function setSatisfaction(subjectSlug, questionId, up) {
  const s = getState();
  const sat = s.satisfied[subjectSlug] || { up: [], down: [] };
  sat.up = sat.up.filter(id => id !== questionId);
  sat.down = sat.down.filter(id => id !== questionId);
  (up ? sat.up : sat.down).push(questionId);
  s.satisfied[subjectSlug] = sat;
  save();
}

export function getSatisfaction(subjectSlug, questionId) {
  const sat = getState().satisfied[subjectSlug];
  if (!sat) return null;
  if (sat.up.includes(questionId)) return "up";
  if (sat.down.includes(questionId)) return "down";
  return null;
}

export function recordMockResult(subjectSlug, scorePct, details) {
  const s = getState();
  const rounded = Math.round(scorePct * 100) / 100;
  if (!s.bestMock || rounded >= s.bestMock.scorePct) {
    s.bestMock = { scorePct: rounded, date: new Date().toISOString(), details };
  }
  s.mockHistory = s.mockHistory || [];
  s.mockHistory.push({ date: new Date().toISOString(), scorePct: rounded });
  if (s.mockHistory.length > 20) s.mockHistory.shift();
  s.quizzes = (s.quizzes || 0) + 1;
  save();
}

/** Finished ExamReady mocks: { [mockNumber]: { best, last, date } } (percent). */
export function getMocksDone() {
  return getState().mocksDone || {};
}

export function markMockDone(n, pct) {
  const s = getState();
  s.mocksDone = s.mocksDone || {};
  const p = Math.round(pct * 100);
  const prev = s.mocksDone[n];
  s.mocksDone[n] = { best: Math.max(prev?.best ?? 0, p), last: p, date: new Date().toISOString() };
  save();
}

export function topicStats(subjectSlug) {
  const s = getState();
  const att = s.attempts[subjectSlug];
  if (!att) return null;
  const rows = Object.entries(att.byTopic).map(([topic, v]) => ({
    topic,
    total: v.t,
    correct: v.c,
    pct: Math.round((v.c / Math.max(1, v.t)) * 100),
  }));
  rows.sort((a, b) => a.pct - b.pct);
  return rows;
}

export function subjectScore(subjectSlug) {
  const s = getState();
  const att = s.attempts[subjectSlug];
  if (!att || !att.total) return null;
  return Math.round((att.correct / att.total) * 100);
}

export function resetAll() {
  state = load();
  save();
}
