// Writes examples.js: one invented office, five recent periods.   node make_examples.js
const log = console.log; console.log = () => {}; const { rng, team, day } = require("./test/run.js"); console.log = log;
const { COLUMNS } = require("./driftguard.js"), r = rng("example office 4"), t = team(r);
const make = (n, f = () => ({})) => Array.from({ length: n }, (_, i) => { const d = day(r, t, 100, f(i)); d.day = `Day ${i + 1}`; return d; });
const csv = a => [COLUMNS.join(","), ...a.map(d => COLUMNS.map(c => d[c] ?? 0).join(","))].join("\n");
const past = make(30), X = [["An ordinary fortnight", {}], ["A very busy season", { f: () => ({ volume: 2.5 }) }], ["One hard day, just now", { f: i => (i === 9 ? { set: { checks: .6 } } : {}) }], ["Work still waiting", { f: i => (i === 9 ? { waiting: 130 } : {}) }], ["Repeated mistakes", { f: () => ({ sign: "mistakes", rise: .1 }) }]];
require("fs").writeFileSync("examples.js", "window.EXAMPLES=" + JSON.stringify({ past: csv(past), now: X.map(([name, o]) => ({ name, csv: csv(make(10, o.f)) })) }, null, 1) + ";\n");
