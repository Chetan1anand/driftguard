// Invented data only. Marks: PROTOCOL.md.   node test/run.js [cycle] [date]   (1 to 6; default 6)
const { MEASURES, learn, compare } = require("../driftguard.js");
function rng(s) { let a = 0; for (const c of s) a = (Math.imul(a, 31) + c.charCodeAt(0)) | 0; return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const gauss = r => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());
const binom = (r, n, p) => { let k = 0; for (let i = 0; i < n; i++) k += r() < p; return k; };
// Usual rate of each sign, and how many chances a day per item of work
const USUAL = { checks: [.01, .04], reviews: [.03, .10], alarms: [.05, .15], mistakes: [.01, .04], problems: [.10, .25], access: [.005, .02], updates: [.05, .20], checklists: [.03, .10] };
const PER = { reviews: .4, alarms: .5, problems: .06, records_opened: 3, updates_due: .1, checklists: .15 };
const team = r => Object.fromEntries(MEASURES.map(m => [m.id, USUAL[m.id][0] + r() * (USUAL[m.id][1] - USUAL[m.id][0])]));
function day(r, t, size, o = {}) {
  const work = size * (o.volume || 1), count = x => Math.max(0, Math.round(x + gauss(r) * Math.sqrt(x) * 1.2)), d = { items_finished: count(work), items_waiting: o.waiting || 0 };
  for (const k in PER) d[k] = count(work * PER[k]);
  if (o.problems) d.problems = count(work * PER.problems * o.problems);
  for (const m of MEASURES) {
    let p = Math.min(.95, t[m.id] * Math.exp(gauss(r) * .25));           // days vary beyond chance
    if (o.sign === m.id) p = Math.min(.98, p + o.rise);
    if (o.set && o.set[m.id] !== undefined) p = o.set[m.id];
    if (o.times && o.times[m.id]) p *= o.times[m.id];
    d[m.sign] = binom(r, d[m.of], p);
  }
  return d;
}
const days = (r, t, size, n, f = () => ({})) => Array.from({ length: n }, (_, i) => day(r, t, size, f(i)));
const CYCLE = +(process.argv[2] || 6), DAY = process.argv[3] ? process.argv[3] + " " : "", N = 500, REG = 100, SMALL = 12; let good = 0, all = 0; const table = [];
function line(name, value, ok, note = "") { if (ok !== null) { all++; good += ok; } table.push([name, value, ok]); console.log(`${name.padEnd(84)}${(100 * value).toFixed(1).padStart(6)}%  ${ok === null ? "no mark" : ok ? "met" : "MISSED"}  ${note}`); }
function trial(name, size, f, test, past = 30, now = 10) { let c = 0; for (let i = 0; i < N; i++) { const r = rng((CYCLE === 1 ? "" : `cycle${CYCLE} ${DAY}`) + name + i), t = team(r), base = learn(days(r, t, size, past), 6); c += !!test(compare(base, days(r, t, size, now, f))); } return c / N; }
const alerted = o => o.alerts.length > 0, asked = o => o.questions.length > 0;
const healthy = (name, size, f, max) => { const a = trial(name, size, f, alerted); line(name + " · alerted", a, a <= max); };
console.log("Healthy teams");
healthy("Ordinary weeks, regular office", REG, undefined, .05);
healthy("Ordinary weeks, small office", SMALL, undefined, .05);
healthy("Busy season", REG, () => ({ volume: 2.5 }), .05);
healthy("New staff", REG, i => (i < 3 ? { times: { mistakes: 1.5, checks: 1.5 } } : {}), .10);
healthy("Problems reported openly", REG, () => ({ problems: 3 }), .05);
const hard = i => (i === 4 ? { set: { checks: .6 } } : {}), auto = () => ({ set: { checks: 1 } });
healthy("One hard day", REG, hard, .05);
if (CYCLE < 6) { const a = trial("One hard day", REG, hard, o => o.questions.some(q => q.measure === "checks")); line("One hard day · owner asked", a, a >= .8); }
else {
  const about = o => o.questions.some(q => q.measure === "checks"), late = i => (i === 9 ? { set: { checks: .6 } } : {});
  const a = trial("One hard day", REG, hard, about); line("One hard day, since recovered · asked about it", a, a <= .05);
  healthy("One hard day, the latest", REG, late, .05); const b = trial("One hard day, the latest", REG, late, about); line("One hard day, the latest · owner asked", b, b >= .8);
}
healthy("Checked in batches, last day waiting", REG, i => (i === 9 ? { waiting: 100 } : {}), .05);
healthy("Automatic check, not recorded", REG, auto, .05);
{ const a = trial("Automatic check, not recorded", REG, auto, o => o.questions.some(q => /automatic/.test(q.text))); line("Automatic check · owner asked", a, a >= .9); }
for (const [n, s] of [["regular", REG], ["small", SMALL]]) { const a = trial(`Ordinary weeks, ${n} office`, s, undefined, asked); line(`Needless questions, ${n} office`, a, a <= .1); }
console.log("\nReal strain");
const named = id => o => o.alerts.some(a => a.measure === id);
if (CYCLE === 1) for (const [n, s, rise, mark] of [["regular office, +10 points", REG, .10, true], ["small office, +25 points", SMALL, .25, true], ["small office, +10 points", SMALL, .10, null]])
  for (const m of MEASURES) { const a = trial(m.id + n, s, () => ({ sign: m.id, rise }), named(m.id)); line(`${m.drift}: ${m.say} · ${n}`, a, mark && a >= .8); }
else {
  const said = id => o => named(id)(o) || o.faint.some(a => a.measure === id) || o.unknown.includes(id);
  for (const [n, s, rise] of [["regular office, +10 points", REG, .10], ["small office, +25 points", SMALL, .25]]) {
    for (const m of MEASURES) { const f = () => ({ sign: m.id, rise }), a = trial(m.id + n, s, f, said(m.id)), al = trial(m.id + n, s, f, named(m.id)); line(`10 days · ${m.sign} · ${n} · alerted, or said "too few"`, a, a >= .9, `alerted ${(100 * al).toFixed(0)}%`); }
    for (const m of MEASURES) { const a = trial("long" + m.id + n, s, () => ({ sign: m.id, rise }), named(m.id), 60, 40); line(`40 days · ${m.sign} · ${n} · alerted`, a, a >= .8); }
  }
  for (const [n, s] of [["regular", REG], ["small", SMALL]]) { const a = trial("long ordinary " + n, s, undefined, alerted, 60, 40); line(`40 ordinary days, ${n} office · alerted`, a, a <= .05); }
}
{ let c = 0, wk = []; for (let i = 0; i < N; i++) { const r = rng((CYCLE === 1 ? "" : `cycle${CYCLE} ${DAY}`) + "slow" + i), t = team(r), m = MEASURES[i % 8], base = learn(days(r, t, REG, 30), 6); for (let w = 1; w <= 10; w++) if (named(m.id)(compare(base, days(r, t, REG, 10, () => ({ sign: m.id, rise: .015 * w }))))) { c++; wk.push(w); break; } } wk.sort((a, b) => a - b); line("Slow drift, caught by week 10", c / N, c / N >= .8, `typical week ${wk[wk.length >> 1]}`); }
{ let c = 0; for (let i = 0; i < N; i++) { const r = rng((CYCLE === 1 ? "" : `cycle${CYCLE} ${DAY}`) + "start" + i), t = team(r), m = MEASURES[i % 8]; c += learn(days(r, t, REG, 30, () => ({ set: { [m.id]: .5 } })), 6).questions.some(q => q.measure === m.id); } line("Strain already there at the start · owner asked", c / N, c / N >= .8); }
if (CYCLE >= 3) {
  console.log("\nTrying to break it");
  const plain = (n, f = () => ({})) => Array.from({ length: n }, (_, i) => ({ day: `Day ${i + 1}`, items_finished: 100, checks_skipped: 2, ...f(i) }));
  const refused = f => { try { f(); return 0; } catch { return 1; } }, must = (n, ok) => line(n, +ok, !!ok), b = learn(plain(30), 6);
  must("A name in a later row is refused", refused(() => learn(plain(20, i => (i === 3 ? { employee: "Mary" } : {})), 6)));
  must("A name in the day column is refused", ["Mary Smith", "Mary", "Day Mary", "Sunday Mary", "M. Smith"].every(x => refused(() => learn(plain(20, () => ({ day: x })), 6))));
  must("Dates and weekdays are accepted", ["2026-12-30", "12/30/2026", "30.12.2026", "12/30", "Monday", "tue", "Day 7"].every(x => !refused(() => learn(plain(20, () => ({ day: x })), 6))));
  must("Half an item is refused", refused(() => learn(plain(20, () => ({ checks_skipped: 1.5 })), 6)));
  must("A column given on some days only is refused", refused(() => compare(b, plain(10, i => (i > 4 ? { checks_skipped: undefined } : {})))));
  const gone = compare(b, plain(10, () => ({ checks_skipped: undefined })));
  must("A column that stops is 'not counted', never zero", gone.unknown.includes("checks") && !gone.counted.length);
  must("A column never given is 'not counted'", compare(b, plain(10)).unknown.includes("mistakes"));
  const big = learn(plain(30, () => ({ items_finished: 1000, checks_skipped: 0 })), 6);
  must("0% to 0.3% in a large office: no alert", !compare(big, plain(10, () => ({ items_finished: 1000, checks_skipped: 3 }))).alerts.length);
  const two = compare(b, plain(2, () => ({ checks_skipped: 30 }))); must("Two recent days: a question, never an alert", !two.alerts.length && two.questions.length === 1);
  for (const [n, s] of [["regular", REG], ["small", SMALL]]) {
    let hit = 0, need = 0;
    for (let i = 0; i < N; i++) { const r = rng(`cycle${CYCLE} bad` + n + i), t = team(r); hit += learn(days(r, t, s, 30, j => (j === 7 ? { set: { checks: .8 } } : {})), 6).questions.some(q => q.measure === "checks" && q.day === 7); need += learn(days(r, t, s, 30), 6).questions.length > 0; }
    line(`A very bad day inside "normal", ${n} office · owner asked`, hit / N, hit / N >= .8); line(`Asked needlessly about ordinary days, ${n} office`, need / N, need / N <= .1);
  }
}
console.log(`\n${good} of ${all} marks met`);
if (typeof module !== "undefined") module.exports = { rng, team, day, days };
