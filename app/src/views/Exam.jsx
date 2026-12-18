import React, { useEffect, useMemo, useState } from "react";
import { loadSubject, MOCK_SECONDS_PER_SUBJECT, MOCK_QUESTIONS_PER_SUBJECT, gradeFor } from "../lib/data";
import { recordAnswer, recordMockResult } from "../lib/store";
import QuestionCard from "../components/QuestionCard.jsx";

const SUBJECTS_PER_MOCK = 4;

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
  const [finished, setFinished] = useState(null);

  async function start() {
    const loaded = [];
    for (const slug of chosen) {
      const data = await loadSubject(slug);
      // random 15 questions
      const pool = [...data.questions];
      for (let i = pool.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [pool[i], pool[j]] = [pool[j], pool[i]];
      }
      loaded.push({ slug, subject: data, questions: pool.slice(0, MOCK_QUESTIONS_PER_SUBJECT), answers: new Array(MOCK_QUESTIONS_PER_SUBJECT).fill(null) });
    }
    setSubs(loaded);
    setIdx(0);
    setTimeLeft(loaded.length * MOCK_SECONDS_PER_SUBJECT);
    setStartedAt(Date.now());
    setStage("running");
  }

  // countdown
  useEffect(() => {
    if (stage !== "running") return;
    const iv = setInterval(() => {
      setTimeLeft(t => {
        if (t <= 1) { finish(true); return 0; }
        return t - 1;
      });
    }, 1000);
    return () => clearInterval(iv);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [stage, subs]);

  const flat = useMemo(() => subs.flatMap(s => s.questions.map((q, qi) => ({ s, qi, q }))), [subs]);
  const cur = stage === "running" && flat.length ? flat[idx] : null;

  function answer(i) {
    if (!cur) return;
    const s = cur.s, q = cur.q;
    s.answers[cur.qi] = i;
    recordAnswer(s.slug, q.id, q.topic, i === q.answer.charCodeAt(0) - 65, "mock");
    setSubs([...subs]);
    setIdx(idx + 1 < flat.length ? idx + 1 : idx);
  }

  function finish(auto = false) {
    if (stage === "review") return;
    let total = 0, correct = 0;
    const perSubject = subs.map(s => {
      let c = 0;
      s.questions.forEach((q, qi) => {
        total++;
        if (s.answers[qi] != null && s.answers[qi] === q.answer.charCodeAt(0) - 65) { c++; correct++; }
      });
      return { slug: s.slug, name: s.subject.display, pct: Math.round((c / s.questions.length) * 100), c, n: s.questions.length };
    });
    const pct = total ? correct / total : 0;
    recordMockResult(chosen, pct, { perSubject, auto });
    setFinished({ total, correct, perSubject, pct, auto });
    setStage("review");
  }

  function reset() {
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
    const subjLabel = cur ? flat[idx].s.subject.display : "";
    return (
      <div className="mockrun">
        <div className="mocktop">
          <span className="clock">{mm}:{ss}</span>
          <span className="mocksub">{subjLabel} · {idx + 1}/{flat.length}</span>
        </div>
        {cur ? (
          <>
            <h3>{cur.q.q}</h3>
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
