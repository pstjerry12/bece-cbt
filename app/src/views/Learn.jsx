import React, { useEffect, useMemo, useState } from "react";
import { loadSubject } from "../lib/data";
import { recordAnswer } from "../lib/store";
import QuestionCard from "../components/QuestionCard.jsx";
import { Center, Spin } from "../App.jsx";

const SIZES = [10, 20, 50];

export default function Learn({ index, subjectSlug, onPickSubject }) {
  const [slug, setSlug] = useState(subjectSlug);
  const [size, setSize] = useState(20);
  const [subject, setSubject] = useState(null);
  const [seed, setSeed] = useState(0);

  useEffect(() => {
    if (!slug) { setSubject(null); return; }
    loadSubject(slug).then(setSubject).catch(e => setSubject({ error: String(e) }));
  }, [slug]);

  const session = useMemo(() => {
    if (!subject) return [];
    const pool = [...subject.questions];
    // deterministic shuffle by seed so "next" is stable, "shuffle" gives new set
    let s = seed * 7919 + slug.length * 31;
    for (let i = pool.length - 1; i > 0; i--) {
      s = (s * 9301 + 49297) % 233280;
      const j = Math.floor((s / 233280) * (i + 1));
      [pool[i], pool[j]] = [pool[j], pool[i]];
    }
    return pool.slice(0, size);
  }, [subject, size, seed, slug]);

  if (subject?.error) return <Center msg={`Could not load subject: ${subject.error}`} />;
  if (!subject) return <Center msg="Pick a subject to start learning."><Spin /></Center>;

  return (
    <div className="study">
      <div className="studycmd">
        <select value={slug} onChange={e => { setSlug(e.target.value); onPickSubject?.(e.target.value); }}>
          {index.subjects.map(s => <option key={s.slug} value={s.slug}>{s.display}</option>)}
        </select>
        <div className="seg">
          {SIZES.map(n => (
            <button key={n} className={size === n ? "on" : ""} onClick={() => setSize(n)}>{n} Qs</button>
          ))}
        </div>
        <button className="btn sm" onClick={() => setSeed(x => x + 1)}>Shuffle</button>
      </div>

      <div className="qstream">
        {session.map(q => (
          <QuestionCard key={q.id} q={q} onAnswer={(qq, i) => recordAnswer(subject.slug, qq.id, qq.topic, i === qq.answer.charCodeAt(0) - 65, "learn")} />
        ))}
      </div>
    </div>
  );
}
