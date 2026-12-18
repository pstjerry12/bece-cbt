import React from "react";
import { subjectScore } from "../lib/store";

export default function Home({ index, onOpen, onGo }) {
  const totalQ = index.subjects.reduce((s, x) => s + x.count, 0);
  return (
    <div className="home">
      <div className="hero">
        <div>
          <h1>PASS YOUR BECE</h1>
          <p className="hero-sub">Practice Junior WAEC the smart way:</p>
          <ul className="checks">
            <li>✓ {totalQ.toLocaleString()} questions · {index.subjects.length} subjects · offline</li>
            <li>✓ Learn mode with an explanation on every answer</li>
            <li>✓ Timed CBT mocks — 4 subjects, timed like the real exam</li>
            <li>✓ Topic Drill + intelligent progress analysis</li>
          </ul>
        </div>
        <button className="btn big" onClick={() => onGo("exam")}>Start a timed mock</button>
      </div>

      <div className="quickrow">
        <button className="qcard" onClick={() => onGo("learn")}>
          <span className="qico">📖</span>Learn
          <small>Study question by question with explanations</small>
        </button>
        <button className="qcard" onClick={() => onGo("drill")}>
          <span className="qico">🎯</span>Topic Drill
          <small>Practise a weak topic until you master it</small>
        </button>
        <button className="qcard" onClick={() => onGo("missed")}>
          <span className="qico">❌</span>Missed
          <small>Review only the questions you got wrong</small>
        </button>
        <button className="qcard" onClick={() => onGo("progress")}>
          <span className="qico">📊</span>Progress
          <small>Scores, weak topics, grade estimates</small>
        </button>
      </div>

      <h2>Subjects</h2>
      <div className="subgrid">
        {index.subjects.map(s => {
          const score = subjectScore(s.slug);
          return (
            <button key={s.slug} className="subcard" onClick={() => onOpen(s.slug)}>
              <div>
                <strong>{s.display}</strong>
                <small>{s.count} questions · {s.topics.length} topics</small>
              </div>
              {score !== null && <span className="pct">{score}%</span>}
            </button>
          );
        })}
      </div>
      <p className="foot">Every question carries a short explanation of the correct answer. All data is inside the app — practice without internet.</p>
    </div>
  );
}
