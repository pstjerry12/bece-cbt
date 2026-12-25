import React, { useEffect, useMemo, useState } from "react";
import { loadIndex } from "./lib/data";
import { getState } from "./lib/store";
import Home from "./views/Home.jsx";
import Learn from "./views/Learn.jsx";
import Exam from "./views/Exam.jsx";
import TopicDrill from "./views/TopicDrill.jsx";
import Missed from "./views/Missed.jsx";
import Progress from "./views/Progress.jsx";

const TABS = [
  { id: "home", icon: "🏠", label: "Home" },
  { id: "learn", icon: "📖", label: "Learn" },
  { id: "exam", icon: "⏱", label: "Exam" },
  { id: "drill", icon: "🎯", label: "Drill" },
  { id: "missed", icon: "❌", label: "Missed" },
  { id: "progress", icon: "📊", label: "Progress" },
];

export default function App() {
  const [index, setIndex] = useState(null);
  const [tab, setTab] = useState(() => {
    // reopen a mock exam that was in progress when the page was closed
    try { return localStorage.getItem("bece_cbt_exam_v1") ? "exam" : "home"; } catch { return "home"; }
  });
  const [subjectSlug, setSubjectSlug] = useState(null);
  const [reload, setReload] = useState(0);

  useEffect(() => {
    loadIndex().then(setIndex).catch(e => {
      setIndex({ error: String(e) });
    });
  }, []);

  if (index?.error)
    return <Center msg={`Could not load question data: ${index.error}`}>
      <button className="btn" onClick={() => location.reload()}>Retry</button>
    </Center>;
  if (!index)
    return <Center msg="Loading questions…"><Spin /></Center>;

  const streak = getState().streak;

  return (
    <div className="app">
      <header className="topbar">
        <div className="brand" onClick={() => { setTab("home"); }}>
          <span className="brand-mark">B</span>
          <span>ExamReady: Junior Waec CBT <small>JSS3 · {index.subjects.length} subjects · {index.subjects.reduce((n, x) => n + x.count, 0).toLocaleString("en")} Qs</small></span>
        </div>
        <div className="streak" title="Study streak">🔥 {streak}</div>
      </header>

      <main className="content" key={tab + (subjectSlug ? "-" + subjectSlug : "")}>
        {tab === "home" && <Home index={index} onOpen={(slug) => { setSubjectSlug(slug); }} onGo={(t, slug) => { setTab(t); setSubjectSlug(slug ?? subjectSlug); }} />}
        {tab === "learn" && <Learn subjectSlug={subjectSlug} index={index} onPickSubject={setSubjectSlug} onChange={() => setReload(r => r + 1)} />}
        {tab === "exam" && <Exam index={index} onChange={() => setReload(r => r + 1)} />}
        {tab === "drill" && <TopicDrill subjectSlug={subjectSlug} index={index} onPickSubject={setSubjectSlug} onChange={() => setReload(r => r + 1)} />}
        {tab === "missed" && <Missed index={index} onChange={() => setReload(r => r + 1)} />}
        {tab === "progress" && <Progress index={index} />}
      </main>

      <nav className="tabbar">
        {TABS.map(t => (
          <button key={t.id} className={"tab" + (tab === t.id ? " on" : "")} onClick={() => setTab(t.id)}>
            <span className="tab-ico">{t.icon}</span>
            <span>{t.label}</span>
          </button>
        ))}
      </nav>
    </div>
  );
}

export function Center({ msg, children }) {
  return (
    <div style={{ minHeight: "60vh", display: "grid", placeItems: "center", padding: 20 }}>
      <div style={{ textAlign: "center", display: "grid", gap: 12, justifyItems: "center" }}>
        <div style={{ opacity: .8 }}>{msg}</div>
        {children}
      </div>
    </div>
  );
}

export function Spin() {
  return <div className="spin" />;
}
