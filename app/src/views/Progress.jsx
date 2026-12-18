import React, { useState } from "react";
import { gradeFor } from "../lib/data";
import { getState, topicStats, subjectScore } from "../lib/store";

function LearningCurve({ history }) {
  if (!history || history.length < 2) return null;
  const pts = history.map((h, i) => ({ i, score: h.scorePct }));
  const W = 300, H = 120, PAD = 20;
  const x = i => PAD + (i / (pts.length - 1)) * (W - PAD * 2);
  const y = s => H - PAD - (s / 100) * (H - PAD * 2);
  const line = pts.map((p, i) => `${i ? "L" : "M"}${x(i)},${y(p.score)}`).join(" ");
  const area = `${line} L${x(pts.length - 1)},${H - PAD} L${x(0)},${H - PAD} Z`;
  return (
    <div className="lc">
      <h3>Learning Curve</h3>
      <svg viewBox={`0 0 ${W} ${H}`} className="lc-svg" role="img" aria-label="Mock score trend">
        <defs>
          <linearGradient id="lcfill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#14b8a6" stopOpacity=".35" />
            <stop offset="1" stopColor="#14b8a6" stopOpacity="0" />
          </linearGradient>
        </defs>
        {[50].map(v => (
          <g key={v}>
            <line x1={PAD} x2={W - PAD} y1={y(v)} y2={y(v)} stroke="currentColor" strokeOpacity=".15" strokeDasharray="4 4" />
            <text x={W - PAD + 2} y={y(v) + 3} fontSize="9" fill="currentColor" opacity=".5">{v}</text>
          </g>
        ))}
        <path d={area} fill="url(#lcfill)" />
        <path d={line} fill="none" stroke="#0d9488" strokeWidth="2.5" strokeLinecap="round" />
        {pts.map((p, i) => (
          <circle key={i} cx={x(i)} cy={y(p.score)} r="3" fill="#0d9488" />
        ))}
      </svg>
      <div className="lc-x">
        <span>Mock 1</span>
        <span>Mock {history.length}</span>
      </div>
      <p className="mut">Mock score trend · latest: {pts[pts.length - 1].score}%</p>
    </div>
  );
}

export default function Progress({ index }) {
  const s = getState();
  const [open, setOpen] = useState(null);
  const best = s.bestMock;

  return (
    <div className="progress">
      <div className="streakline"><span className="streakpill">🔥 {s.streak} {s.streak === 1 ? "Day" : "Days"}</span></div>
      <div className="pgrid">
        <div className="stat">
          <div className="stat-big">{s.quizzes || 0}</div>
          <small>Quizzes</small>
        </div>
        <div className="stat">
          <div className="stat-big">{s.questionsAsked}</div>
          <small>Questions</small>
        </div>
        <div className="stat">
          <div className="stat-big">{Math.round(s.studyMin || 0)} min</div>
          <small>Study Time</small>
        </div>
      </div>

      {best && (
        <div className="mocksummary">
          <strong>Last mock</strong>
          {best.details?.perSubject?.map(p => (
            <span key={p.slug} className="mspill">{p.name} {p.c}/{p.n} ({p.pct}%) · {gradeFor(p.pct).grade}</span>
          ))}
        </div>
      )}

      {s.mockHistory && s.mockHistory.length >= 2 && <LearningCurve history={s.mockHistory} />}

      <h2>By subject</h2>
      <div className="sublist">
        {index.subjects.map(subj => {
          const pct = subjectScore(subj.slug);
          const tstats = topicStats(subj.slug);
          const g = pct != null ? gradeFor(pct) : null;
          return (
            <div key={subj.slug} className={"subrow" + (open === subj.slug ? " open" : "")}>
              <button className="subrow-head" onClick={() => setOpen(open === subj.slug ? null : subj.slug)}>
                <strong>{subj.display}</strong>
                {pct != null ? (
                  <span className="pctpill" title={g.note}>{pct}% · {g.grade}</span>
                ) : (
                  <span className="pctpill none">no data</span>
                )}
                <span className="arrow">{open === subj.slug ? "▾" : "▸"}</span>
              </button>
              {open === subj.slug && (
                <div className="subrow-body">
                  {tstats ? tstats.map(t => (
                    <div key={t.topic} className="trow">
                      <div className="tname">{t.topic} <small>{t.correct}/{t.total}</small></div>
                      <div className="bar"><i style={{ width: t.pct + "%" }} className={t.pct >= 70 ? "good" : t.pct >= 45 ? "mid" : "low"} /></div>
                      <span className="tpct">{t.pct}%</span>
                    </div>
                  )) : <p className="mut">Answer some questions to see topic breakdown.</p>}
                </div>
              )}
            </div>
          );
        })}
      </div>

      <p className="mut">Grade estimate: A ≥90 · B ≥80 · C ≥70 · D ≥60 · E ≥50 (pass) · F {"<"}50. Based on your answers so far.</p>

      <button className="btn sm danger" onClick={() => { if (confirm("Reset all local progress?")) { localStorage.removeItem("bece_cbt_progress_v1"); location.reload(); } }}>
        Reset local progress
      </button>
    </div>
  );
}
