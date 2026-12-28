import React, { useEffect, useState } from "react";

// A pocket calculator like the CBT one: digits, + − × ÷, √, %, C and
// backspace, worked left to right. Its value lasts for the sitting.
let saved = { display: "0", acc: null, op: null, fresh: true };

/** Clear the calculator for a new sitting. */
export function resetCalculator() { saved = { display: "0", acc: null, op: null, fresh: true }; }

const fmt = n => {
  if (!isFinite(n)) return "Error";
  const r = Math.round(n * 1e10) / 1e10;
  return String(r).length > 14 ? r.toPrecision(10).replace(/\.?0+$/, "") : String(r);
};

function apply(a, op, b) {
  if (op === "+") return a + b;
  if (op === "−") return a - b;
  if (op === "×") return a * b;
  if (op === "÷") return b === 0 ? NaN : a / b;
  return b;
}

export default function Calculator({ onClose }) {
  const [s, setS] = useState(saved);
  useEffect(() => { saved = s; }, [s]);

  function press(k) {
    setS(st => {
      let { display, acc, op, fresh } = st;
      if (display === "Error" && k !== "C") return st;
      if (/^[0-9]$/.test(k)) {
        display = fresh || display === "0" ? k : (display.length < 14 ? display + k : display);
        return { display, acc, op, fresh: false };
      }
      if (k === ".") {
        if (fresh) return { display: "0.", acc, op, fresh: false };
        return display.includes(".") ? st : { ...st, display: display + "." };
      }
      if (k === "C") return { display: "0", acc: null, op: null, fresh: true };
      if (k === "⌫") {
        if (fresh) return st;
        const d = display.length > 1 ? display.slice(0, -1) : "0";
        return { ...st, display: d === "-" ? "0" : d };
      }
      const cur = parseFloat(display);
      if (k === "√") return { ...st, display: cur < 0 ? "Error" : fmt(Math.sqrt(cur)), fresh: true };
      if (k === "%") {
        const v = acc != null && (op === "+" || op === "−") ? acc * cur / 100 : cur / 100;
        return { ...st, display: fmt(v), fresh: true };
      }
      const result = acc != null && op && !fresh ? apply(acc, op, cur) : (acc != null && op && fresh ? acc : cur);
      if (k === "=") return { display: fmt(result), acc: null, op: null, fresh: true };
      return { display: fmt(result), acc: result, op: k, fresh: true };
    });
  }

  // Typed digits and operators; keep them away from the exam's CBT keys.
  useEffect(() => {
    const map = { "*": "×", x: "×", X: "×", "/": "÷", "-": "−", "+": "+", Enter: "=", "=": "=",
      Backspace: "⌫", Escape: "close", c: "C", C: "C", "%": "%", ".": "." };
    const onKey = e => {
      const k = /^[0-9]$/.test(e.key) ? e.key : map[e.key];
      e.stopImmediatePropagation();
      if (!k) return;
      e.preventDefault();
      if (k === "close") onClose(); else press(k);
    };
    window.addEventListener("keydown", onKey, true);
    return () => window.removeEventListener("keydown", onKey, true);
  }, [onClose]);

  const keys = ["C", "⌫", "%", "÷", "7", "8", "9", "×", "4", "5", "6", "−", "1", "2", "3", "+", "√", "0", ".", "="];
  return (
    <div className="modal-bg" onClick={onClose}>
      <div className="modal calc" onClick={e => e.stopPropagation()}>
        <div className="calc-top"><h3>Calculator</h3><button className="iconbtn dark" onClick={onClose} aria-label="Close">✕</button></div>
        <div className="calc-screen"><small>{s.acc != null && s.op ? `${fmt(s.acc)} ${s.op}` : ""}</small>{s.display}</div>
        <div className="calc-keys">
          {keys.map(k => (
            <button key={k} className={"ck" + (/[÷×−+=]/.test(k) ? " op" : "") + (k === "C" ? " clr" : "")} onClick={() => press(k)}>{k}</button>
          ))}
        </div>
      </div>
    </div>
  );
}
