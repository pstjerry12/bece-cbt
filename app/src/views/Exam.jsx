import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { loadSubject, MOCK_MIX, gradeFor } from "../lib/data";
import { recordAnswer, recordMockResult, markMockDone } from "../lib/store";
import { QUESTIONS_PER_SUBJECT, EXAM_MINUTES, examOrder, mockQuestions } from "../lib/subjects";
import QuestionCard from "../components/QuestionCard.jsx";
import Calculator, { resetCalculator } from "../components/Calculator.jsx";
import { Center, Spin } from "../App.jsx";

export const EXAM_KEY = "bece_cbt_exam_v2";
const LETTERS = ["A", "B", "C", "D"];

function shuffle(arr) {
  const pool = [...arr];
  for (let i = pool.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [pool[i], pool[j]] = [pool[j], pool[i]];
  }
  return pool;
}

// 25 questions with a BECE-like mix of levels; short levels are filled from the rest.
function pickBalanced(questions) {
  const picked = [];
  for (const [level, n] of Object.entries(MOCK_MIX)) {
    picked.push(...shuffle(questions.filter(q => q.difficulty === level)).slice(0, n));
  }
  if (picked.length < QUESTIONS_PER_SUBJECT) {
    const ids = new Set(picked.map(q => q.id));
    picked.push(...shuffle(questions.filter(q => !ids.has(q.id))).slice(0, QUESTIONS_PER_SUBJECT - picked.length));
  }
  return shuffle(picked.slice(0, QUESTIONS_PER_SUBJECT));
}

const read = () => { try { return JSON.parse(localStorage.getItem(EXAM_KEY)); } catch { return null; } };
const write = d => { try { localStorage.setItem(EXAM_KEY, JSON.stringify(d)); } catch { /* full or blocked */ } };
const clear = () => { try { localStorage.removeItem(EXAM_KEY); } catch { /* blocked */ } };

const isRight = (q, a) => a != null && a === q.answer.charCodeAt(0) - 65;

function timerLevel(sec) {
  if (sec > 15 * 60) return "green";
  if (sec > 5 * 60) return "amber";
  return "red";
}

export default function Exam({ chosen, mock, onHome }) {
  const [subs, setSubs] = useState(null); // [{slug, name, questions, answers, flags, visited}]
  const [si, setSi] = useState(0);
  const [qi, setQi] = useState(0);
  const [endAt, setEndAt] = useState(null);
  const [left, setLeft] = useState(0);
  const [mockNo, setMockNo] = useState(mock || null); // null = random mix
  const [confirm, setConfirm] = useState(false);
  const [calc, setCalc] = useState(false);
  const [result, setResult] = useState(null);
  const [reviewSi, setReviewSi] = useState(0);
  const done = useRef(false);

  // Start a new sitting, or resume the one saved when the page was closed.
  useEffect(() => {
    (async () => {
      const saved = read();
      if (saved?.subs && saved.endAt) {
        const list = [];
        for (const sv of saved.subs) {
          const data = await loadSubject(sv.slug);
          const byId = new Map(data.questions.map(q => [q.id, q]));
          const questions = sv.ids.map(id => byId.get(id)).filter(Boolean);
          list.push({ slug: sv.slug, name: data.display || data.subject, questions,
            answers: sv.answers.slice(0, questions.length), flags: sv.flags || [], visited: sv.visited || [] });
        }
        setSubs(list); setSi(saved.si || 0); setQi(saved.qi || 0); setEndAt(saved.endAt); setMockNo(saved.mock || null);
        return;
      }
      if (!chosen?.length) { onHome(); return; }
      resetCalculator();
      const list = [];
      for (const slug of examOrder(chosen)) {
        const data = await loadSubject(slug);
        const questions = mock ? mockQuestions(data.questions, slug, mock) : pickBalanced(data.questions);
        list.push({ slug, name: data.display || data.subject, questions,
          answers: new Array(questions.length).fill(null), flags: [], visited: [0] });
      }
      setSubs(list); setEndAt(Date.now() + EXAM_MINUTES * 60 * 1000);
    })();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Save after every change so a refresh or a closed tab loses nothing.
  useEffect(() => {
    if (!subs || result) return;
    write({ endAt, si, qi, mock: mockNo, subs: subs.map(s => ({ slug: s.slug, ids: s.questions.map(q => q.id),
      answers: s.answers, flags: s.flags, visited: s.visited })) });
  }, [subs, si, qi, endAt, result, mockNo]);

  const submit = useCallback((auto = false) => {
    if (done.current || !subs) return;
    done.current = true;
    clear();
    let total = 0, correct = 0;
    const perSubject = subs.map(s => {
      let c = 0;
      s.questions.forEach((q, i) => {
        total++;
        const a = s.answers[i];
        if (a != null) recordAnswer(s.slug, q.id, q.topic, isRight(q, a), "mock");
        if (isRight(q, a)) { c++; correct++; }
      });
      return { slug: s.slug, name: s.name, c, n: s.questions.length, pct: Math.round((c / s.questions.length) * 100) };
    });
    const pct = total ? correct / total : 0;
    recordMockResult(subs.map(s => s.slug), pct, { perSubject, auto, mock: mockNo });
    if (mockNo) markMockDone(mockNo, pct);
    setConfirm(false);
    setResult({ total, correct, pct, perSubject, auto });
  }, [subs, mockNo]);

  // Wall-clock countdown: keeps running while the page is closed.
  useEffect(() => {
    if (!endAt || result) return;
    const tick = () => {
      const s = Math.max(0, Math.round((endAt - Date.now()) / 1000));
      setLeft(s);
      if (s <= 0) submit(true);
    };
    tick();
    const iv = setInterval(tick, 1000);
    return () => clearInterval(iv);
  }, [endAt, result, submit]);

  const go = useCallback((nsi, nqi) => {
    setSubs(list => list.map((s, i) => i === nsi && !s.visited.includes(nqi)
      ? { ...s, visited: [...s.visited, nqi] } : s));
    setSi(nsi); setQi(nqi);
  }, []);

  const step = useCallback(d => {
    if (!subs) return;
    const n = subs[si].questions.length;
    if (qi + d >= 0 && qi + d < n) go(si, qi + d);
    else if (d > 0 && si + 1 < subs.length) go(si + 1, 0);
    else if (d < 0 && si > 0) go(si - 1, subs[si - 1].questions.length - 1);
  }, [subs, si, qi, go]);

  const choose = useCallback(i => {
    setSubs(list => list.map((s, k) => k !== si ? s
      : { ...s, answers: s.answers.map((a, j) => j === qi ? i : a) }));
  }, [si, qi]);

  const flag = useCallback(() => {
    setSubs(list => list.map((s, k) => k !== si ? s
      : { ...s, flags: s.flags.includes(qi) ? s.flags.filter(x => x !== qi) : [...s.flags, qi] }));
  }, [si, qi]);

  // CBT keys, as in the JAMB CBT: A–D answer, N next, P previous, R flag, S submit (Y/N to confirm).
  useEffect(() => {
    if (!subs || result) return;
    const onKey = e => {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const k = e.key.toUpperCase();
      if (confirm) {
        if (k === "Y") submit();
        if (k === "N" || k === "ESCAPE") setConfirm(false);
        return;
      }
      const opt = LETTERS.indexOf(k);
      if (opt >= 0) choose(opt);
      else if (k === "N") step(1);
      else if (k === "P") step(-1);
      else if (k === "R") flag();
      else if (k === "S") setConfirm(true);
      else return;
      e.preventDefault();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [subs, result, confirm, choose, step, flag, submit]);

  const tally = useMemo(() => subs?.map(s => {
    const answered = s.answers.filter(a => a != null).length;
    return { name: s.name, answered, unanswered: s.questions.length - answered, flagged: s.flags.length, n: s.questions.length };
  }), [subs]);

  if (!subs) return <Center msg="Getting your questions ready…"><Spin /></Center>;

  if (result) {
    const grade = gradeFor(result.pct * 100);
    const rs = subs[reviewSi];
    return (
      <div className="result">
        <div className="banner">
          <small>Junior WAEC · {mockNo ? `ExamReady Mock ${mockNo}` : "random mix"}{result.auto ? " · time ran out" : ""}</small>
          <div className="banner-big">{result.correct}<span>/{result.total}</span></div>
          <div>{Math.round(result.pct * 100)}% · practice grade <strong>{grade.grade}</strong> ({grade.label})</div>
        </div>
        <div className="subj-cards">
          {result.perSubject.map(p => {
            const g = gradeFor(p.pct);
            return (
              <div key={p.slug} className="subj-card">
                <div><strong>{p.name}</strong><small>{p.c} of {p.n} correct · {p.pct}%</small></div>
                <span className="gradepill">{g.grade}</span>
              </div>
            );
          })}
        </div>
        <p className="note">This is a practice estimate, not an official BECE result.</p>

        <h2 className="step">Review answers</h2>
        <div className="subtabs">
          {subs.map((s, i) => (
            <button key={s.slug} className={i === reviewSi ? "on" : ""} onClick={() => setReviewSi(i)}>
              {s.name} <small>{result.perSubject[i].c}/{s.questions.length}</small>
            </button>
          ))}
        </div>
        <div className="qstream">
          {rs.questions.map((q, i) => (
            <div key={rs.slug + q.id}>
              <div className="qnum">Question {i + 1}{rs.answers[i] == null ? " · not answered" : ""}</div>
              <QuestionCard q={q} chosen={rs.answers[i]} locked subjectSlug={rs.slug} revealAlways />
            </div>
          ))}
        </div>
        <button className="btn big" onClick={onHome}>Back to home</button>
      </div>
    );
  }

  const s = subs[si];
  const q = s.questions[qi];
  const mm = String(Math.floor(left / 60)).padStart(2, "0");
  const ss = String(left % 60).padStart(2, "0");
  const isLast = si === subs.length - 1 && qi === s.questions.length - 1;

  return (
    <div className="player">
      <div className="player-top">
        <span className="timer-wrap"><span className={"timer " + timerLevel(left)}>⏱ {mm}:{ss}</span>
          <small className="mocklabel">{mockNo ? `Mock ${mockNo}` : "Random mix"}</small></span>
        <span className="top-btns">
          <button className="btn sm ghost" onClick={() => setCalc(true)}>🧮 Calculator</button>
          <button className="btn sm ghost" onClick={() => setConfirm(true)}>Submit</button>
        </span>
      </div>

      <div className="subtabs">
        {subs.map((x, i) => (
          <button key={x.slug} className={i === si ? "on" : ""} onClick={() => go(i, 0)}>
            {x.name} <small>{tally[i].answered}/{x.questions.length}</small>
          </button>
        ))}
      </div>

      <div className="qhead">
        <span>Question {qi + 1} of {s.questions.length}</span>
        {s.flags.includes(qi) && <span className="flagtag">⚑ Flagged</span>}
      </div>
      <div className="qtext">{q.q}</div>
      <div className="optcards">
        {q.options.map((o, i) => (
          <button key={i} className={"optcard" + (s.answers[qi] === i ? " on" : "")} onClick={() => choose(i)}>
            <span className="optcard-l">{LETTERS[i]}</span><span>{o}</span>
          </button>
        ))}
      </div>

      <div className="navbtns">
        <button className="btn ghost" disabled={si === 0 && qi === 0} onClick={() => step(-1)}>‹ Previous</button>
        <button className={"btn ghost" + (s.flags.includes(qi) ? " flagged" : "")} onClick={flag}>⚑ Flag</button>
        {isLast
          ? <button className="btn" onClick={() => setConfirm(true)}>Submit</button>
          : <button className="btn" onClick={() => step(1)}>Next ›</button>}
      </div>

      <div className="gridcard">
        <div className="qgrid">
          {s.questions.map((_, i) => {
            const cls = s.flags.includes(i) ? "flagged" : s.answers[i] != null ? "answered"
              : s.visited.includes(i) ? "seen" : "";
            return <button key={i} className={"gq " + cls + (i === qi ? " cur" : "")} onClick={() => go(si, i)}>{i + 1}</button>;
          })}
        </div>
        <div className="legend">
          <span><i className="gq" />Not visited</span>
          <span><i className="gq seen" />Not answered</span>
          <span><i className="gq answered" />Answered</span>
          <span><i className="gq flagged" />Flagged</span>
        </div>
        <p className="keys">Keyboard: A–D answer · N next · P previous · R flag · S submit</p>
      </div>

      {calc && <Calculator onClose={() => setCalc(false)} />}
      {confirm && (
        <div className="modal-bg" onClick={() => setConfirm(false)}>
          <div className="modal" onClick={e => e.stopPropagation()}>
            <h3>Submit your exam?</h3>
            <table className="tally">
              <thead><tr><th>Subject</th><th>Answered</th><th>Unanswered</th><th>Flagged</th></tr></thead>
              <tbody>{tally.map(t => (
                <tr key={t.name}><td>{t.name}</td><td>{t.answered}</td><td>{t.unanswered}</td><td>{t.flagged}</td></tr>
              ))}</tbody>
            </table>
            <p className="note">You can't change your answers after submitting.</p>
            <div className="modal-btns">
              <button className="btn ghost" onClick={() => setConfirm(false)}>Cancel (N)</button>
              <button className="btn" onClick={() => submit()}>Submit (Y)</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
