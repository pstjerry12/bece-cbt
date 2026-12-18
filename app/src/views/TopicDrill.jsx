import React, { useEffect, useMemo, useState } from "react";
import { loadSubject } from "../lib/data";
import { recordAnswer, topicStats, getState } from "../lib/store";
import QuestionCard from "../components/QuestionCard.jsx";
import { Center, Spin } from "../App.jsx";

export default function TopicDrill({ index, subjectSlug, onPickSubject }) {
  const [slug, setSlug] = useState(subjectSlug || index.subjects[0]?.slug);
  const [subject, setSubject] = useState(null);
  const [topic, setTopic] = useState(null); // null = all topics
  const [count, setCount] = useState(10);

  useEffect(() => {
    loadSubject(slug).then(d => {
      setSubject(d);
      setTopic(null);
    }).catch(() => setSubject({ error: true }));
  }, [slug]);

  // auto-suggest the weakest topic when stats exist
  const weak = useMemo(() => topicStats(slug), [slug, subject]);
  const stats = useMemo(() => {
    if (!subject) return [];
    const s = getState();
    const att = s.attempts[slug];
    return subject.topics.map(t => {
      const v = att?.byTopic[t.name];
      return { ...t, done: v?.t || 0, correct: v?.c || 0 };
    });
  }, [subject, slug]);

  if (subject?.error) return <Center msg="Could not load subject." />;
  if (!subject) return <Center msg="Loading…"><Spin /></Center>;

  const pool = subject.questions.filter(q => topic == null || q.topic === topic);
  const session = pool.slice(0, count);
  const selTopic = topic == null ? null : subject.topics.find(t => t.name === topic);

  return (
    <div className="study">
      <div className="studycmd">
        <select value={slug} onChange={e => { setSlug(e.target.value); onPickSubject?.(e.target.value); }}>
          {index.subjects.map(s => <option key={s.slug} value={s.slug}>{s.display}</option>)}
        </select>
        <select value={topic ?? ""} onChange={e => setTopic(e.target.value || null)}>
          <option value="">All topics</option>
          {subject.topics.map(t => <option key={t.slug} value={t.name}>{t.name} ({t.n})</option>)}
        </select>
        <div className="seg">
          {[10, 25, 50].map(n => (
            <button key={n} className={count === n ? "on" : ""} onClick={() => setCount(n)}>{n}</button>
          ))}
        </div>
      </div>

      {weak?.length > 0 && (
        <div className="weaktip">
          Weakest topic: <strong>{weak[0].topic}</strong> ({weak[0].pct}% of {weak[0].total} answered)
          {weak[0].topic !== topic && (
            <button className="btn sm" onClick={() => setTopic(weak[0].topic)}>Drill it</button>
          )}
        </div>
      )}

      {selTopic && <div className="topicbar">Practising: <strong>{selTopic.name}</strong> · {pool.length} questions available</div>}

      <div className="qstream">
        {session.map(q => (
          <QuestionCard key={q.id} q={q} onAnswer={(qq, i) => recordAnswer(slug, qq.id, qq.topic, i === qq.answer.charCodeAt(0) - 65, "drill")} />
        ))}
      </div>
    </div>
  );
}
