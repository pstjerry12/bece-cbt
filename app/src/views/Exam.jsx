import React, { useEffect, useMemo, useState } from "react";
import { loadSubject, MOCK_SECONDS_PER_SUBJECT, MOCK_QUESTIONS_PER_SUBJECT, MOCK_MIX, gradeFor } from "../lib/data";
import { recordAnswer, recordMockResult } from "../lib/store";
import QuestionCard from "../components/QuestionCard.jsx";

const SUBJECTS_PER_MOCK = 4;
const EXAM_KEY = "bece_cbt_exam_v1";

function shuffle(arr) {
  const pool = [...arr];
  for (let i = pool.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [pool[i], pool[j]] = [pool[j], pool[i]];
  }
  return pool;
}

// Pick 15 questions with a BECE-like mix (10 Easy / 3 Medium / 2 Hard).
// If a level runs short, fill from the other levels so the count is always 15.
function pickBalanced(questions) {
  const picked = [];
  for (const [level, n] of Object.entries(MOCK_MIX)) {
    picked.push(...shuffle(questions.filter(q => q.difficulty === level)).slice(0, n));
  }
  if (picked.length < MOCK_QUESTIONS_PER_SUBJECT) {
    const ids = new Set(picked.map(q => q.id));
    picked.push(...shuffle(questions.filter(q => !ids.has(q.id))).slice(0, MOCK_QUESTIONS_PER_SUBJECT - picked.length));
  }
  return shuffle(picked);
}

function saveExam(data) {
  try { localStorage.setItem(EXAM_KEY, JSON.stringify(data)); } catch { /* ignore */ }
}
function clearExam() {
  try { localStorage.removeItem(EXAM_KEY); } catch { /* ignore */ }
}
function readExam() {
  try { return JSON.parse(localStorage.getItem(EXAM_KEY)); } catch { return null; }
}

function pickSubjects(index) {
  // default: 4 subjects; user can change
  return index.subjects.slice(0, SUBJECTS_PER_MOCK).map(s => s.slug);
}

export default function Exam({ index, onChange }) {
  const [chosen, setChosen] = useState(pickSubjects(index));
  const [stage, setStage] = useState("setup"); // setup | running | review
  const [subs, setSubs] = useState([]); // [{slug, questions[], answers: Array(null|idx)}]
  const [idx, setIdx] = useState(0); // current question position in the flat list
  const [timeLeft, setTimeLeft] = useState(0);
  const [startedAt, setStartedAt] = useState(null);
  const [endAt, setEndAt] = useState(null);
  const [finished, setFinished] = useState(null);

  async function start() {
    const loaded = [];
    for (const slug of chosen) {
      const data = await loadSubject(slug);
      const questions = pickBalanced(data.questions);
      loaded.push({ slug, subject: data, questions, answers: new Array(questions.length).fill(null) });
    }
    const end = Date.now() + loaded.length * MOCK_SECONDS_PER_SUBJECT * 1000;
    setSubs(loaded);
    setIdx(0);
    setEndAt(end);
    setTimeLeft(loaded.length * MOCK_SECONDS_PER_SUBJECT);
    setStartedAt(Date.now());
    setStage("running");
    persist(loaded, 0, end);
  }

  // Save the running exam so a refresh or app switch does not lose it.
  function persist(list, position, end) {
    saveExam({
      chosen,
      endAt: end,
      idx: position,
      subs: list.map(s => ({ slug: s.slug, ids: s.questions.map(q => q.id), answers: s.answers })),
    });
  }

  // Resume an exam that was in progress when the page was closed.
  useEffect(() => {
    const saved = readExam();
    if (!saved || !saved.subs || !saved.endAt) return;
    (async () => {
      const loaded = [];
      for (const sv of saved.subs) {
        const data = await loadSubject(sv.slug);
        const byId = new Map(data.questions.map(q => [q.id, q]));
        const questions = sv.ids.map(id => byId.get(id)).filter(Boolean);
        loaded.push({ slug: sv.slug, subject: data, questions, answers: sv.answers.slice(0, questions.length) });
      }
      setChosen(saved.chosen);
      setSubs(loaded);
      setIdx(Math.min(saved.idx || 0, Math.max(0, loaded.flatMap(s => s.questions).length - 1)));
      setEndAt(saved.endAt);
      setTimeLeft(Math.max(0, Math.round((saved.endAt - Date.now()) / 1000)));
      setStage("running");
    })();
  }, []);

  // countdown
  useEffect(() => {
    if (stage !== "running") return;
    if (!endAt) return;
    const tick = () => {
      const left = Math.max(0, Math.round((endAt - Date.now()) / 1000));
      setTimeLeft(left);
      if (left <= 0) finish(true);
    };
    tick();
    const iv = setInterval(tick, 1000);
    return () => clearInterval(iv);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [stage, subs, endAt]);

  const flat = useMemo(() => subs.flatMap(s => s.questions.map((q, qi) => ({ s, qi, q }))), [subs]);
  const cur = stage === "running" && flat.length ? flat[idx] : null;

  function answer(i) {
    if (!cur) return;
    const s = cur.s, q = cur.q;
    s.answers[cur.qi] = i;
    recordAnswer(s.slug, q.id, q.topic, i === q.answer.charCodeAt(0) - 65, "mock");
    const next = idx + 1 < flat.length ? idx + 1 : idx;
    setSubs([...subs]);
    setIdx(next);
    persist(subs, next, endAt);
  }

  function finish(auto = false) {
    if (stage === "review") return;
    clearExam();
    let total = 0, correct = 0;
    const perSubject = subs.map(s => {
      let c = 0;
      s.questions.forEach((q, qi) => {
        total++;
        if (s.answers[qi] != null && s.answers[qi] === q.answer.charCodeAt(0) - 65) { c++; correct++; }
      });
      return { slug: s.slug, name: s.subject.display || s.subject.subject, pct: Math.round((c / s.questions.length) * 100), c, n: s.questions.length };
    });
    const pct = total ? correct / total : 0;
    recordMockResult(chosen, pct, { perSubject, auto });
    setFinished({ total, correct, perSubject, pct, auto });
    setStage("review");
  }

  function reset() {
    clearExam();
    setEndAt(null);
    setStage("setup");
    setSubs([]);
    setFinished(null);
  }

  const mm = String(Math.floor(timeLeft / 60)).padStart(2, "0");
  const ss = String(timeLeft % 60).padStart(2, "0");

  if (stage === "setup") {
    return (
      <div className="exam-setup">
        <h2>Timed CBT Mock</h2>
        <p>Answer {MOCK_QUESTIONS_PER_SUBJECT} questions in each of {SUBJECTS_PER_MOCK} subjects, one hour per subject — timed like the real exam. No explanations during the mock; they appear at review.</p>
        <div className="chiprow">
          {index.subjects.map(s => (
            <button key={s.slug} className={"chip" + (chosen.includes(s.slug) ? " on" : "")}
              disabled={!chosen.includes(s.slug) && chosen.length >= SUBJECTS_PER_MOCK}
              onClick={() => setChosen(c => c.includes(s.slug) ? c.filter(x => x !== s.slug) : [...c, s.slug])}>
              {s.display}
            </button>
          ))}
        </div>
        <div className="hint">{chosen.length} of {SUBJECTS_PER_MOCK} subjects selected — pick exactly {SUBJECTS_PER_MOCK}</div>
        <button className="btn big" disabled={chosen.length !== SUBJECTS_PER_MOCK} onClick={start}>Start mock · {SUBJECTS_PER_MOCK * MOCK_SECONDS_PER_SUBJECT / 60} min</button>
      </div>
    );
  }

  if (stage === "running") {
    const subjLabel = cur ? (flat[idx].s.subject.display || flat[idx].s.subject.subject) : "";
    return (
      <div className="mockrun">
        <div className="mocktop">
          <span className="clock">{mm}:{ss}</span>
          <span className="mocksub">{subjLabel} · {idx + 1}/{flat.length}</span>
        </div>
        {cur ? (
          <>
            <h3 className="qtext">{cur.q.q}</h3>
            <div className="opts">
              {cur.q.options.map((o, i) => (
                <button key={i} className="opt" onClick={() => answer(i)}>
                  <span className="opt-l">{["A", "B", "C", "D"][i]}</span><span>{o}</span>
                </button>
              ))}
            </div>
          </>
        ) : null}
        <div className="navgrid">
          {flat.map((f, i) => (
            <button key={i} className={"navq" + (i === idx ? " on" : "") + (f.s.answers[f.qi] != null ? " done" : "")}
              onClick={() => setIdx(i)}>{i + 1}</button>
          ))}
        </div>
        <button className="btn big" onClick={() => finish()}>Finish & review</button>
      </div>
    );
  }

  // review
  const grade = gradeFor(finished ? finished.pct * 100 : 0);
  return (
    <div className="mockreview">
      <div className="result-card">
        <div className="result-big">{Math.round(finished.pct * 100)}%</div>
        <div>{finished.correct} of {finished.total} correct{finished.auto ? " (time expired)" : ""}</div>
        <div className="grade"><span className="grade-lg">{grade.grade}</span> {grade.label} — {grade.note}</div>
      </div>
      <div className="per-subject">
        {finished.perSubject.map(p => {
          const g = gradeFor(p.pct);
          return (
            <div key={p.slug} className="psrow">
              <strong>{p.name}</strong>
              <span>{p.c}/{p.n} ({p.pct}%)</span>
              <span className="ps-grade">{g.grade}</span>
            </div>
          );
        })}
      </div>
      <h3>Answer review</h3>
      <div className="qstream">
        {subs.map((s, si) => s.questions.map((q, qi) => {
          const ai = s.answers[qi];
          return (
            <QuestionCard key={s.slug + q.id} q={q} chosen={ai} locked onAnswer={() => {}} />
          );
        }))}
      </div>
      <button className="btn big" onClick={reset}>New mock</button>
    </div>
  );
}
