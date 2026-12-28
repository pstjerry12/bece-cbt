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

export default function Home({ index, onStartExam, onLearn, onDrill }) {
  const [chosen, setChosen] = useState([ENGLISH]);
  const [popup, setPopup] = useState(false);
  const [pickFor, setPickFor] = useState(null); // "learn" | "drill": choose one ticked subject
  const groups = groupSubjects(index.subjects);
  const totalQ = index.subjects.reduce((n, s) => n + s.count, 0);
  const names = new Map(index.subjects.map(s => [s.slug, s.display]));

  function toggle(slug) {
    if (slug === ENGLISH) return;
    setChosen(c => c.includes(slug) ? c.filter(x => x !== slug)
      : c.length >= MAX_SUBJECTS ? c : [...c, slug]);
  }

  function choose(mode) {
    if (mode === "exam") { onStartExam(chosen); return; }
    const go = mode === "learn" ? onLearn : onDrill;
    // Learn and Topic Drill work on one subject: ask which, unless only one is ticked.
    const others = chosen.filter(s => s !== ENGLISH);
    if (others.length === 0) go(ENGLISH);
    else if (chosen.length === 1) go(chosen[0]);
    else setPickFor(mode);
  }

  function close() { setPopup(false); setPickFor(null); }

  function rowFor(s) {
    const score = subjectScore(s.slug);
    const sub = `${s.count.toLocaleString("en")} questions${score !== null ? ` · your score ${score}%` : ""}`;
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

      <Step n={2}>Choose your subjects</Step>
      <p className="lead">Tick up to {MAX_SUBJECTS} subjects ({chosen.length} selected)</p>
      <p className="note">English is compulsory. Add up to {MAX_SUBJECTS - 1} more, then press Start and choose how to practise.</p>

      {groups.map(g => (
        <section key={g.heading} className="sgroup">
          <div className="sgroup-head"><span>{g.icon}</span>{g.heading}</div>
          {g.items.map(rowFor)}
        </section>
      ))}

      <p className="foot">Practice questions written for the BECE syllabus. They are not official past questions.</p>

      <div className="startbar">
        <button className="btn big" onClick={() => setPopup(true)}>Start</button>
      </div>

      {popup && (
        <div className="modal-bg" onClick={close}>
          <div className="modal" onClick={e => e.stopPropagation()}>
            {!pickFor ? <>
              <h3>How do you want to practise?</h3>
              <p className="note">{chosen.map(s => names.get(s)).join(", ")}</p>
              <div className="modecards">
                {MODES.map(m => {
                  const off = m.id === "exam" && chosen.length < 2;
                  return (
                    <button key={m.id} className="modecard" disabled={off} onClick={() => choose(m.id)}>
                      <span className="modecard-ico">{m.icon}</span>
                      <span><strong>{m.label}</strong>
                        <small>{off ? "Tick at least one subject besides English for a full exam." : m.id === "exam"
                          ? `${chosen.length} subjects, ${QUESTIONS_PER_SUBJECT} questions each, ${EXAM_MINUTES} minutes. ${m.note}` : m.note}</small></span>
                    </button>
                  );
                })}
              </div>
              <div className="modal-btns"><button className="btn ghost" onClick={close}>Cancel</button></div>
            </> : <>
              <h3>{pickFor === "learn" ? "Learn" : "Topic Drill"}: which subject?</h3>
              <div className="modecards">
                {chosen.map(slug => (
                  <button key={slug} className="modecard" onClick={() => (pickFor === "learn" ? onLearn : onDrill)(slug)}>
                    <span><strong>{names.get(slug)}</strong></span><span className="chev">›</span>
                  </button>
                ))}
              </div>
              <div className="modal-btns"><button className="btn ghost" onClick={() => setPickFor(null)}>Back</button></div>
            </>}
          </div>
        </div>
      )}
    </div>
  );
}
