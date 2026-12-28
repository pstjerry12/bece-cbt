import React, { useRef, useState } from "react";
import { getState, subjectScore, getMocksDone } from "../lib/store";
import { ENGLISH, MAX_SUBJECTS, QUESTIONS_PER_SUBJECT, EXAM_MINUTES, groupSubjects, mockCount } from "../lib/subjects";

const MODES = [
  { id: "learn", icon: "🎓", label: "Learn", note: "See the answer and explanation straight after each question." },
  { id: "exam", icon: "⏱", label: "Exam", note: "Like the real CBT: English and up to 3 subjects, timed. Change answers until you submit, then see your score and review." },
  { id: "drill", icon: "🎯", label: "Topic Drill", note: "Practise one topic at a time and watch your weak topics improve." },
];

function StreakLine() {
  const streak = getState().streak || 0;
  const text = streak > 0
    ? `${streak}-day streak · keep it going today`
    : "Finish one practice today to start a daily streak.";
  return <div className="streakline"><span>🔥</span>{text}</div>;
}

/** A short explanation folded away behind a tappable line with an arrow. */
function More({ label, children }) {
  return (
    <details className="more">
      <summary><span>ⓘ</span>{label}<span className="more-arrow">▾</span></summary>
      <div className="more-body">{children}</div>
    </details>
  );
}

function Step({ n, children }) {
  return <h2 className="step"><span className="step-n">{n}</span>{children}</h2>;
}

export default function Home({ index, onStartExam, onLearn, onDrill }) {
  const [mode, setMode] = useState(null);   // chosen in the pop-up after Start
  const [popup, setPopup] = useState(false);   // false | "mode" | "mock"
  const [mock, setMock] = useState(null);      // ExamReady Mock number, or 0 for a random mix
  const [chosen, setChosen] = useState([ENGLISH]);
  const subjectsRef = useRef(null);
  const groups = groupSubjects(index.subjects);
  const totalQ = index.subjects.reduce((n, s) => n + s.count, 0);
  const current = MODES.find(m => m.id === mode);

  const mocks = mockCount(index.subjects);
  const done = getMocksDone();
  const doneCount = Object.keys(done).filter(n => n <= mocks).length;
  const nextMock = Array.from({ length: mocks }, (_, i) => i + 1).find(n => !done[n]) || null;

  function pick(m) {
    if (m === "exam") { setPopup("mock"); return; }
    setMode(m);
    setMock(null);
    close();
  }

  function pickMock(n) {
    setMode("exam");
    setMock(n);
    close();
  }

  function close() {
    setPopup(false);
    setTimeout(() => subjectsRef.current?.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
  }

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
    // Learn and Topic Drill: tap one subject to begin.
    return (
      <button key={s.slug} className="srow" onClick={() => (mode === "learn" ? onLearn : onDrill)(s.slug)}>
        <span className="srow-body"><span className="srow-name">{s.display}</span>
          <small>{mode === "drill" ? `${s.topics.length} topics · ` : ""}{sub}</small></span>
        <span className="chev">›</span>
      </button>
    );
  }

  return (
    <div className="home">
      <div className="plan">
        <span className="plan-ico">✔</span>
        <div><strong>Free practice</strong>
          <small>{totalQ.toLocaleString("en")} questions · {index.subjects.length} subjects</small></div>
      </div>
      <StreakLine />
      <More label="How to use the app">
        <p>1. Press <b>Start</b> and choose how to practise:</p>
        <p>🎓 <b>Learn</b>: the answer and explanation show straight after each question.</p>
        <p>⏱ <b>Exam</b>: like the real CBT. Pick a mock, tick English and up to 3 more subjects, and answer {QUESTIONS_PER_SUBJECT} questions each in {EXAM_MINUTES} minutes. You can change answers until you submit.</p>
        <p>🎯 <b>Topic Drill</b>: practise one topic at a time and watch your weak topics improve.</p>
        <p>2. Use ✗ at the top for the questions you missed and 📈 for your progress.</p>
        <p>Every question has an explanation. They are practice questions written for the BECE syllabus, not official past questions, and scores are for practice only.</p>
      </More>

      <Step n={1}>Choose your exam</Step>
      <div className="chiprow"><span className="chip on">Junior WAEC (BECE)</span></div>

      <Step n={2}>Choose how to practise</Step>
      {current ? (
        <div className="modechosen">
          <span className="modecard-ico">{current.icon}</span>
          <span><strong>{current.label}{mode === "exam" ? ` · ${mock ? `ExamReady Mock ${mock}` : "Random mix"}` : ""}</strong>
            {mode === "exam" && <small>{doneCount} of {mocks} mocks finished</small>}</span>
          <button className="btn sm ghost" onClick={() => setPopup("mode")}>Change</button>
        </div>
      ) : (
        <button className="btn big" onClick={() => setPopup("mode")}>Start</button>
      )}

      {mode && <>
        <div ref={subjectsRef} className="anchor" />
        <Step n={3}>Choose your subject{mode === "exam" ? "s" : ""}</Step>
        {mode === "exam" ? <>
          <p className="lead">Tick up to {MAX_SUBJECTS} subjects ({chosen.length} selected)</p>
          <More label="About the exam">
            <p>English is compulsory. Add up to {MAX_SUBJECTS - 1} more subjects: {QUESTIONS_PER_SUBJECT} questions each in {EXAM_MINUTES} minutes. Scores are for practice, not official results.</p>
          </More>
        </> : <p className="lead">Tap a subject to begin.</p>}
        {groups.map(g => (
          <section key={g.heading} className="sgroup">
            <div className="sgroup-head"><span>{g.icon}</span>{g.heading}</div>
            {g.items.map(rowFor)}
          </section>
        ))}
      </>}


      {mode === "exam" && (
        <div className="startbar">
          <button className="btn big" disabled={chosen.length < 2} onClick={() => onStartExam(chosen, mock || null)}>
            {chosen.length < 2 ? "Tick at least one more subject" : "Start exam"}</button>
        </div>
      )}

      {popup && (
        <div className="modal-bg" onClick={close}>
          <div className="modal" onClick={e => e.stopPropagation()}>
            {popup === "mode" ? <>
              <h3>How do you want to practise?</h3>
              <div className="modecards">
                {MODES.map(m => (
                  <button key={m.id} className={"modecard" + (m.id === mode ? " on" : "")} onClick={() => pick(m.id)}>
                    <span className="modecard-ico">{m.icon}</span>
                    <span><strong>{m.label}</strong><small>{m.note}</small></span>
                  </button>
                ))}
              </div>
              <div className="modal-btns"><button className="btn ghost" onClick={close}>Cancel</button></div>
            </> : <>
              <h3>Choose your mock</h3>
              <div className="mockprogress">
                <div className="bar"><i className="good" style={{ width: `${(doneCount / mocks) * 100}%` }} /></div>
                <small>{doneCount === 0 ? `${mocks} ExamReady mocks to cover. Start with Mock 1.`
                  : doneCount >= mocks ? `All ${mocks} mocks finished. Sit any again to beat your score.`
                  : `${doneCount} of ${mocks} finished · ${mocks - doneCount} still to cover. Next is Mock ${nextMock}.`}</small>
              </div>
              <div className="mockgrid">
                {Array.from({ length: mocks }, (_, i) => i + 1).map(n => (
                  <button key={n} className={"mocktile" + (done[n] ? " done" : "") + (n === nextMock ? " next" : "")} onClick={() => pickMock(n)}>
                    <strong>Mock {n}</strong>
                    <small>{done[n] ? `✓ best ${done[n].best}%` : n === nextMock ? "Next" : "Not done"}</small>
                  </button>
                ))}
              </div>
              <button className="modecard" onClick={() => pickMock(0)}>
                <span className="modecard-ico">🔀</span>
                <span><strong>Random mix</strong><small>New random questions every time.</small></span>
              </button>
              <div className="modal-btns"><button className="btn ghost" onClick={() => setPopup("mode")}>Back</button></div>
            </>}
          </div>
        </div>
      )}
    </div>
  );
}
