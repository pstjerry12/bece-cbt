import React, { useEffect, useState } from "react";
import { loadIndex } from "./lib/data";
import Home from "./views/Home.jsx";
import Learn from "./views/Learn.jsx";
import Exam, { EXAM_KEY } from "./views/Exam.jsx";
import TopicDrill from "./views/TopicDrill.jsx";
import Missed from "./views/Missed.jsx";
import Progress from "./views/Progress.jsx";

const TITLES = {
  learn: "Learn",
  exam: "Exam",
  drill: "Topic Drill",
  missed: "Questions you missed",
  progress: "My progress",
};

function hasSavedExam() {
  try { return !!localStorage.getItem(EXAM_KEY); } catch { return false; }
}

export default function App() {
  const [index, setIndex] = useState(null);
  // Reopen an exam that was in progress when the page was closed.
  const [view, setView] = useState(() => (hasSavedExam() ? "exam" : "home"));
  const [examSubjects, setExamSubjects] = useState(null);
  const [examMock, setExamMock] = useState(null);
  const [subjectSlug, setSubjectSlug] = useState(null);

  useEffect(() => {
    loadIndex().then(setIndex).catch(e => setIndex({ error: String(e) }));
  }, []);

  useEffect(() => { window.scrollTo(0, 0); }, [view]);

  if (index?.error)
    return <Center msg={`Could not load question data: ${index.error}`}>
      <button className="btn" onClick={() => location.reload()}>Retry</button>
    </Center>;
  if (!index) return <Center msg="Loading Junior WAEC CBT…"><Spin /></Center>;

  const home = () => setView("home");
  const inExam = view === "exam";

  return (
    <div className="app">
      <header className="appbar">
        {view !== "home" && !inExam && <button className="iconbtn" onClick={home} aria-label="Back">←</button>}
        <h1 onClick={inExam ? undefined : home}>{view === "home" ? "Junior WAEC CBT" : TITLES[view]}</h1>
        {!inExam && (
          <div className="appbar-actions">
            <button className="iconbtn" title="Questions you missed" onClick={() => setView("missed")}>✗</button>
            <button className="iconbtn" title="My progress" onClick={() => setView("progress")}>📈</button>
          </div>
        )}
      </header>

      <main className="content" key={view + (subjectSlug || "")}>
        {view === "home" && (
          <Home index={index}
            onStartExam={(slugs, mock) => { setExamSubjects(slugs); setExamMock(mock); setView("exam"); }}
            onLearn={slug => { setSubjectSlug(slug); setView("learn"); }}
            onDrill={slug => { setSubjectSlug(slug); setView("drill"); }} />
        )}
        {view === "exam" && <Exam chosen={examSubjects} mock={examMock} onHome={home} />}
        {view === "learn" && <Learn index={index} subjectSlug={subjectSlug} onPickSubject={setSubjectSlug} />}
        {view === "drill" && <TopicDrill index={index} subjectSlug={subjectSlug} onPickSubject={setSubjectSlug} />}
        {view === "missed" && <Missed index={index} />}
        {view === "progress" && <Progress index={index} />}
      </main>
    </div>
  );
}

export function Center({ msg, children }) {
  return (
    <div className="center">
      <div>{msg}</div>
      {children}
    </div>
  );
}

export function Spin() {
  return <div className="spin" />;
}
