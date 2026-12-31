// How many days before a rare sign is noticed? Plan: PROTOCOL.md.   node test/waiting.js
const log = console.log; console.log = () => {}; const { rng, team, days } = require("./run.js"); console.log = log;
const { learn, compare } = require("../driftguard.js"), N = 500, SPAN = [40, 80, 120, 160];
const share = (name, size, f, test, n) => { let c = 0; for (let i = 0; i < N; i++) { const r = rng(`waiting ${n} ${name}${i}`), t = team(r), b = learn(days(r, t, size, 60), 6); c += test(compare(b, days(r, t, size, n, f))); } return (100 * c / N).toFixed(1).padStart(6) + "%"; };
log("".padEnd(58) + SPAN.map(n => `${n} days`.padStart(9)).join(""));
for (const [office, size, rise] of [["regular office, +10 points", 100, .10], ["small office, +25 points", 12, .25]])
  for (const [id, name] of [["problems", "Problems reported late"], ["updates", "Updates put off"]])
    log(`${name} · ${office} · alerted`.padEnd(58) + SPAN.map(n => share(id + office, size, () => ({ sign: id, rise }), o => o.alerts.some(a => a.measure === id), n).padStart(9)).join(""));
for (const [office, size] of [["regular office", 100], ["small office", 12]])
  log(`Healthy team, ${office} · alerted`.padEnd(58) + SPAN.map(n => share("healthy" + office, size, undefined, o => o.alerts.length > 0, n).padStart(9)).join(""));
