import React, { useState } from "react";
import { setSatisfaction, getSatisfaction } from "../lib/store";

/**
 * A single MCQ question. The parent decides what happens on answer via onAnswer.
 * @param q  { id, topic, q, options[4], answer ('A'|'B'|'C'|'D'), explanation, difficulty }
 * @param showExplanation  when true, reveal the explanation after answering (learn/drill/missed)
 * @param locked  when true, options are unclickable (used while reviewing a mock)
 * @param chosen  controlled chosen option index (for review)
 * @param onAnswer(q, chosenIndex)  called on select
 */
export default function QuestionCard({ q, subjectSlug, showExplanation = true, locked = false, chosen, onAnswer, revealAlways = false }) {
  const [picked, setPicked] = useState(chosen != null ? chosen : null);
  const selected = picked != null ? picked : (chosen != null ? chosen : null);
  const correctIdx = q.answer.charCodeAt(0) - 65; // A=0
  // In an exam review, show the key and explanation even for an unanswered question.
  const revealed = selected != null || revealAlways;

  function pick(i) {
    if (locked || selected != null) return;
    setPicked(i);
    onAnswer?.(q, i);
  }

  const letters = ["A", "B", "C", "D"];

  return (
    <div className={"qcard" + (revealed ? " answered" : "")}>
      <div className="qmeta">
        <span className={"chip diff-" + q.difficulty.toLowerCase()}>{q.difficulty}</span>
        <span className="qtopic">{q.topic}</span>
      </div>
      <h3 className="qtext">{q.q}</h3>
      <div className="opts">
        {q.options.map((opt, i) => {
          const isCorrect = i === correctIdx;
          const isPicked = i === selected;
          let cls = "opt";
          if (revealed) {
            if (isCorrect) cls += " correct";
            else if (isPicked) cls += " wrong";
            else cls += " dim";
          }
          return (
            <button key={i} className={cls} disabled={locked || selected != null} onClick={() => pick(i)}>
              <span className="opt-l">{letters[i]}</span>
              <span>{opt}</span>
            </button>
          );
        })}
      </div>
      {revealed && showExplanation && (
        <div className={"explain " + (selected === correctIdx ? "ok" : "bad")}>
          <div className="explain-head">
            {selected === correctIdx ? "✓ Correct." : selected == null ? `Not answered. Answer is ${letters[correctIdx]}.` : `✗ Not quite. Answer is ${letters[correctIdx]}.`}
          </div>
          {q.explanation && <p>{q.explanation}</p>}
          {subjectSlug && (
            <div className="satisfy" key={q.id + (getSatisfaction(subjectSlug, q.id) || "none")}>
              <span>Is this question good?</span>
              <button className={"th" + (getSatisfaction(subjectSlug, q.id) === "up" ? " on" : "")}
                onClick={() => setSatisfaction(subjectSlug, q.id, true)}>👍</button>
              <button className={"th" + (getSatisfaction(subjectSlug, q.id) === "down" ? " on" : "")}
                onClick={() => setSatisfaction(subjectSlug, q.id, false)}>👎</button>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
