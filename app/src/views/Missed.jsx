import React, { useEffect, useState } from "react";
import { loadSubject } from "../lib/data";
import { getState, recordAnswer } from "../lib/store";
import QuestionCard from "../components/QuestionCard.jsx";
import { Center, Spin } from "../App.jsx";

export default function Missed({ index, onChange }) {
  const [slug, setSlug] = useState(index.subjects[0]?.slug);
  const [subject, setSubject] = useState(null);
  const [showAll, setShowAll] = useState(false);
  const [refresh, setRefresh] = useState(0);

  useEffect(() => {
    loadSubject(slug).then(setSubject).catch(() => setSubject({ error: true }));
  }, [slug]);

  if (subject?.error) return <Center msg="Could not load subject." />;
  if (!subject) return <Center msg="Loading…"><Spin /></Center>;

  const missed = getState().missed[slug] || [];
  const missedSet = new Set(missed);
  const byId = new Map(subject.questions.map(q => [q.id, q]));
  let list = subject.questions.filter(q => missedSet.has(q.id));
  if (showAll) list = subject.questions;
  if (list.length > 25) list = list.slice(0, 25);

  const empty = !showAll && missed.length === 0;

  return (
    <div className="study">
      <div className="studycmd">
        <select value={slug} onChange={e => { setSlug(e.target.value); setShowAll(false); }}>
          {index.subjects.map(s => <option key={s.slug} value={s.slug}>{s.display}</option>)}
        </select>
        <label className="chk">
          <input type="checkbox" checked={showAll} onChange={e => setShowAll(e.target.checked)} />
          show all {subject.count}
        </label>
      </div>

      {empty ? (
        <Center msg={`No missed questions in ${subject.display}. Answered ${missed.length === 0 ? "none" : ""} wrong so far.`}>
          <button className="btn" onClick={() => setShowAll(true)}>Practise a random set instead</button>
        </Center>
      ) : (
        <>
          <div className="topicbar">{showAll ? `All ${subject.count} questions (first 25)` : `${Math.min(missed.length, 25)} of ${missed.length} missed (first 25)`}</div>
          <div className="qstream">
            {list.map(q => (
              <QuestionCard key={q.id + refresh} q={q}
                onAnswer={(qq, i) => {
                  recordAnswer(slug, qq.id, qq.topic, i === qq.answer.charCodeAt(0) - 65, "missed");
                  setRefresh(r => r + 1);
                }} />
            ))}
          </div>
        </>
      )}
    </div>
  );
}
