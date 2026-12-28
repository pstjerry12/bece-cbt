import React, { useState } from "react";
import { getState, subjectScore } from "../lib/store";
import { ENGLISH, MAX_SUBJECTS, QUESTIONS_PER_SUBJECT, EXAM_MINUTES, groupSubjects } from "../lib/subjects";

const MODES = [
  { id: "learn", icon: "🎓", label: "Learn", note: "See the answer and explanation straight after each question." },
  { id: "exam", icon: "⏱", label: "Exam", note: "Like the real CBT: change answers until you submit, then see your score and review the answers." },
  { id: "drill", icon: "🎯", label: "Topic Drill", note: "Pick a subject, then practise one topic at a time and watch your weak topics improve." },
];

function StreakLine() {
  const streak = getState().streak || 0;
  const text = streak > 0
    ? `${streak}-day streak · keep it going today`
    : "Finish one practice today to start a daily streak.";
  return <div className="streakline"><span>🔥</span>{text}</div>;
}

function Step({ n, children }) {
  return <h2 className="step"><span className="step-n">{n}</span>{children}</h2>;
}

export default function Home({ index, mode, setMode, onStartExam, onLearn, onDrill }) {
  const [chosen, setChosen] = useState([ENGLISH]);
  const [learnSlug, setLearnSlug] = useState(null);
  const groups = groupSubjects(index.subjects);
  const current = MODES.find(m => m.id === mode);
  const totalQ = index.subjects.reduce((n, s) => n + s.count, 0);

  function toggle(slug) {
    if (slug === ENGLISH) return;
    setChosen(c => c.includes(slug) ? c.filter(x => x !== slug)
      : c.length >= MAX_SUBJECTS ? c : [...c, slug]);
  }

  function rowFor(s) {
    const score = subjectScore(s.slug);
    const sub = `${s.count.toLocaleString("en")} questions${score !== null ? ` · your score ${score}%` : ""}`;
    if (mode === "exam") {
      const locked = s.slug === ENGLISH;
      const on = chosen.includes(s.slug);
      const full = !on && chosen.length >= MAX_SUBJECTS;
      return (
        <label key={s.slug} className={"srow" + (locked ? " locked" : "") + (full ? " full" : "")}>
          <span className="srow-body"><span className="srow-name">{s.display}</span>
            <small>{locked ? "Compulsory" : sub}</small></span>
          <input type="checkbox" checked={on} disabled={locked || full} onChange={() => toggle(s.slug)} />
        </label>
      );
    }
    if (mode === "learn") {
      return (
        <label key={s.slug} className="srow">
          <span className="srow-body"><span className="srow-name">{s.display}</span><small>{sub}</small></span>
          <input type="radio" name="learn" checked={learnSlug === s.slug} onChange={() => setLearnSlug(s.slug)} />
        </label>
      );
    }
    return (
      <button key={s.slug} className="srow" onClick={() => onDrill(s.slug)}>
        <span className="srow-body"><span className="srow-name">{s.display}</span>
          <small>{s.topics.length} topics · {sub}</small></span>
        <span className="chev">›</span>
      </button>
    );
  }

  return (
    <div className="home">
      <div className="plan">
        <span className="plan-ico">✔</span>
        <div><strong>Free practice</strong>
          <small>{totalQ.toLocaleString("en")} questions in {index.subjects.length} subjects, each with an explanation</small></div>
      </div>
      <StreakLine />

      <Step n={1}>Choose your exam</Step>
      <div className="chiprow"><span className="chip on">Junior WAEC (BECE)</span></div>

      <Step n={2}>Choose how to practise</Step>
      <div className="segbar">
        {MODES.map(m => (
          <button key={m.id} className={mode === m.id ? "on" : ""} onClick={() => setMode(m.id)}>
            <span>{m.icon}</span>{m.label}
          </button>
        ))}
      </div>
      <p className="note">{current.note}</p>

      <Step n={3}>Choose your subject{mode === "exam" ? "s" : ""}</Step>
      {mode === "exam" && <>
        <p className="lead">Tick up to {MAX_SUBJECTS} subjects ({chosen.length} selected)</p>
        <p className="note">Junior WAEC practice: English and up to {MAX_SUBJECTS - 1} more subjects, {QUESTIONS_PER_SUBJECT} questions each in {EXAM_MINUTES} minutes. Scores are for practice, not official results.</p>
      </>}
      {mode === "learn" && <p className="note">Pick one subject, then answer questions one by one with the explanation after each.</p>}
      {mode === "drill" && <p className="note">Tap a subject to see its topics.</p>}

      {groups.map(g => (
        <section key={g.heading} className="sgroup">
          <div className="sgroup-head"><span>{g.icon}</span>{g.heading}</div>
          {g.items.map(rowFor)}
        </section>
      ))}

      <p className="foot">Practice questions written for the BECE syllabus. They are not official past questions.</p>

      {mode !== "drill" && (
        <div className="startbar">
          {mode === "exam"
            ? <button className="btn big" disabled={chosen.length < 2} onClick={() => onStartExam(chosen)}>
                {chosen.length < 2 ? "Tick at least one more subject" : "Start exam"}</button>
            : <button className="btn big" disabled={!learnSlug} onClick={() => onLearn(learnSlug)}>
                {learnSlug ? "Start learning" : "Choose a subject"}</button>}
        </div>
      )}
    </div>
  );
}
