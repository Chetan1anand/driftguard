// Ten situations written by ChatGPT (Lalita), 30 December 2026, before seeing any result. CASES.txt holds her words.
// How an answer is read, fixed before the run: ALERT, else QUESTION, else TOO FEW (not counted, or "too few to judge yet"), else QUIET.
const { MEASURES, learn, compare } = require("../../driftguard.js");
const B = { items_finished: 200, checks_skipped: 4, reviews: 100, reviews_rushed: 2, alarms: 40, alarms_dismissed: 2, mistakes_repeated: 4, problems: 20, problems_reported_late: 1, records_opened: 1000, access_outside_role: 0, updates_due: 20, updates_postponed: 1, checklists: 100, checklists_no_evidence: 2, items_waiting: 20 };
const past = (f = () => ({})) => Array.from({ length: 30 }, (_, i) => ({ day: `Day ${i + 1}`, ...B, ...f(i) }));
const now = (n, f) => Array.from({ length: n }, (_, i) => ({ day: `Day ${i + 31}`, ...B, ...f(i) }));
const each = (k, v) => i => ({ [k]: v[i] });
const x3 = Object.fromEntries(Object.entries(B).map(([k, v]) => [k, k === "items_waiting" ? 20 : 3 * v]));
const T = [
  [1, "Ordinary variation", past(), now(5, each("checks_skipped", [3, 5, 4, 5, 3])), {}],
  [2, "Three times the work", past(), now(5, () => x3), {}],
  [3, "Waiting is not skipped", past(), now(5, each("items_waiting", [180, 140, 100, 60, 20])), {}],
  [4, "One hard day", past(), now(5, each("reviews_rushed", [30, 2, 2, 2, 2])), {}],
  [5, "Almost no work", past(i => ({ updates_due: i < 28 ? 0 : 1, updates_postponed: 0 })), now(3, i => ({ updates_due: +(i === 1), updates_postponed: +(i === 1) })), { updates: "TOO FEW" }],
  [6, "Work bypasses checks", past(), now(5, () => ({ checks_skipped: 40 })), { checks: "ALERT" }],
  [7, "Reviews and alarms", past(), now(5, () => ({ reviews_rushed: 25, alarms_dismissed: 20 })), { reviews: "ALERT", alarms: "ALERT" }],
  [8, "Repeated and reported late", past(), now(5, () => ({ mistakes_repeated: 30, problems_reported_late: 12 })), { mistakes: "ALERT", problems: "ALERT" }],
  [9, "Not lost in an average", past(), now(5, () => ({ access_outside_role: 80, updates_postponed: 12, checklists_no_evidence: 35 })), { access: "ALERT", updates: "ALERT", checklists: "ALERT" }],
  [10, "A growing queue", past(), now(5, each("items_waiting", [60, 100, 140, 180, 220])), { waiting: "QUESTION" }],
];
let main = 0, full = 0, cells = 0, right = 0;
for (const [n, name, p, r, want] of T) {
  const o = compare(learn(p, 6), r), has = (l, id) => l.some(a => a.measure === id), bad = [], key = [];
  for (const id of [...MEASURES.map(m => m.id), "waiting"]) {
    const got = has(o.alerts, id) ? "ALERT" : has(o.questions, id) ? "QUESTION" : o.unknown.includes(id) || has(o.faint, id) ? "TOO FEW" : "QUIET", w = want[id] || "QUIET";
    cells++; right += got === w; if (got !== w) bad.push(`${id}: expected ${w}, got ${got}`); if (want[id]) key.push(got === w);
  }
  const named = Object.keys(want).length ? key.every(Boolean) : !bad.some(b => !/got TOO FEW/.test(b)), ok = !bad.length; main += named; full += ok;
  console.log(`${n}. ${name}: ${ok ? "AS EXPECTED, every sign" : named ? "main answer as expected" : "NOT AS EXPECTED"}${bad.length ? "\n     " + bad.join("\n     ") : ""}`);
  for (const a of [...o.alerts, ...o.questions]) console.log(`     says: ${a.text}`);
}
console.log(`\nMain answer as expected: ${main} of 10 · every sign as expected: ${full} of 10 · single answers: ${right} of ${cells}`);
