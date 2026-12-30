// DriftGuard core. Team totals only. No names, no server. MIT License.
(function (root) {
  "use strict";
  // sign: how many times it happened · of: how many times it could have
  const MEASURES = [
    { id: "checks", sign: "checks_skipped", of: "items_finished", drift: "Hurry", say: "checks were skipped", ask: "What is pressing on this team's time, and could a deadline or a step be changed?" },
    { id: "reviews", sign: "reviews_rushed", of: "reviews", drift: "Fatigue", say: "reviews were rushed", ask: "Has the load grown, and is there room for rest or an extra pair of hands?" },
    { id: "alarms", sign: "alarms_dismissed", of: "alarms", drift: "Fatigue", say: "alarms were dismissed unread", ask: "Are there too many alarms that do not matter?" },
    { id: "mistakes", sign: "mistakes_repeated", of: "items_finished", drift: "Repeated mistakes", say: "items were duplicated or left uncorrected", ask: "What in the process keeps letting the same mistake through?" },
    { id: "problems", sign: "problems_reported_late", of: "problems", drift: "Quiet fear", say: "problems were reported late", ask: "Is it safe here to bring bad news early?" },
    { id: "access", sign: "access_outside_role", of: "records_opened", drift: "Hoarding", say: "records were opened outside the role", ask: "Do the access rights still match the work people are asked to do?" },
    { id: "updates", sign: "updates_postponed", of: "updates_due", drift: "Overconfidence", say: "updates were put off", ask: "Is there a good time set aside for updates?" },
    { id: "checklists", sign: "checklists_no_evidence", of: "checklists", drift: "Compliance theater", say: "checklists had no evidence behind them", ask: "Does this checklist still help the work, or only the file?" },
  ];
  const EXTRA = ["day", "items_waiting"];
  const COLUMNS = [...new Set(["day", ...MEASURES.flatMap(m => [m.of, m.sign]), "items_waiting"])];
  const LIMIT = 3, CLEAR = 0.10, SMALLEST_TEAM = 5, FEWEST_DAYS = 15, HIGH_START = 0.25;
  const sum = (days, k) => days.reduce((t, d) => t + (d[k] || 0), 0);

  function read(rows) {
    if (!rows.length) throw new Error("No days were given.");
    for (const k of Object.keys(rows[0])) if (!COLUMNS.includes(k))
      throw new Error(`"${k}" is not accepted. DriftGuard takes team totals only, never names or single records.`);
    rows.forEach((d, i) => {
      for (const k of COLUMNS) if (k !== "day" && d[k] !== undefined && !(Number.isFinite(d[k]) && d[k] >= 0)) throw new Error(`Row ${i + 1}: "${k}" must be a count.`);
      for (const m of MEASURES) if ((d[m.sign] || 0) > (d[m.of] || 0)) throw new Error(`Row ${i + 1}: "${m.sign}" is larger than "${m.of}".`);
    });
    return rows;
  }

  // How much a team's days vary, beyond pure chance (Laney's p-prime idea): 1 = chance alone
  function spread(days, m, p) {
    const z = days.filter(d => d[m.of] > 0).map(d => (d[m.sign] / d[m.of] - p) / Math.sqrt(p * (1 - p) / d[m.of]));
    if (z.length < 5) return 1;
    let r = 0; for (let i = 1; i < z.length; i++) r += Math.abs(z[i] - z[i - 1]);
    return Math.max(1, r / (z.length - 1) / 1.128);
  }

  function learn(rows, teamSize) {
    if (!(teamSize >= SMALLEST_TEAM)) throw new Error(`A team needs ${SMALLEST_TEAM} or more people, so that a number never points to one person.`);
    const days = read(rows);
    if (days.length < FEWEST_DAYS) throw new Error(`Please give at least ${FEWEST_DAYS} ordinary days.`);
    const normal = { days: days.length, items: sum(days, "items_finished") / days.length, opened: sum(days, "records_opened") / days.length, waiting: sum(days, "items_waiting") / days.length, measures: {}, questions: [] };
    for (const m of MEASURES) {
      const n = sum(days, m.of), k = sum(days, m.sign), p = (k + 0.5) / (n + 1);
      normal.measures[m.id] = { n, p, spread: n ? spread(days, m, p) : 1 };
      if (n >= 20 && k / n >= HIGH_START) normal.questions.push({ measure: m.id, text: `In the ordinary days you chose, ${pct(k / n)} of the time ${m.say}. Is that truly how you want it to be? ${m.ask}` });
    }
    return normal;
  }

  const pct = x => `${(100 * x).toFixed(x < 0.1 ? 1 : 0)}%`;
  function upper(b, n) { return b.p + LIMIT * b.spread * Math.sqrt(b.p * (1 - b.p) * (1 / n + 1 / b.n)); }
  // Smallest rise this many chances could reliably show
  function reach(b, n) { return (upper(b, n) - b.p) * (LIMIT + 1) / LIMIT + 0.5 / n; }
  function beyond(days, m, b) {
    const n = sum(days, m.of), k = sum(days, m.sign);
    return n > 0 && k >= 3 && (k - 0.5) / n > upper(b, n);
  }

  function compare(normal, rows) {
    const days = read(rows), out = { alerts: [], questions: [], unknown: [], faint: [], counted: [] };
    for (const m of MEASURES) {
      const b = normal.measures[m.id], n = sum(days, m.of), k = sum(days, m.sign);
      if (b.n < 20 || n < 5) { out.unknown.push(m.id); continue; }
      const rate = k / n, row = { measure: m.id, drift: m.drift, usual: b.p, now: rate, limit: upper(b, n), reach: reach(b, n) };
      out.counted.push(row);
      if (row.reach > CLEAR) out.faint.push({ ...row, text: `Too few to judge yet: only a rise of about ${Math.ceil(100 * row.reach)} points would show in how often ${m.say}. More days will make it clearer.` });
      if (!beyond(days, m, b)) continue;
      const facts = `Usually ${pct(b.p)} of the time ${m.say}. In these ${days.length} days it was ${pct(rate)}.`;
      if (m.id === "checks" && rate >= 0.9) { out.questions.push({ ...row, text: `${facts} Did an automatic check take over?` }); continue; }
      // Leave out the day that adds most: is it still beyond the limit?
      const worst = days.reduce((w, d, i) => (d[m.sign] - b.p * d[m.of] > days[w][m.sign] - b.p * days[w][m.of] ? i : w), 0);
      if (days.length > 1 && beyond(days.filter((_, i) => i !== worst), m, b)) out.alerts.push({ ...row, text: `${facts} ${m.ask}` });
      else out.questions.push({ ...row, text: `${facts} Most of it came on one day${days[worst].day ? ` (${days[worst].day})` : ""}. What happened that day?` });
    }
    const opened = sum(days, "records_opened") / days.length, last = days[days.length - 1].items_waiting || 0;
    if (normal.opened > 0 && opened >= 3 * normal.opened) out.questions.push({ measure: "volume", text: `The team opened ${(opened / normal.opened).toFixed(1)} times its usual number of records. Is there extra work that explains it?` });
    if (last > 3 * (normal.waiting + 1) && last > normal.items) out.questions.push({ measure: "waiting", text: `${last} items are still waiting for a check. That is not the same as skipped. Does the team need time to catch up?` });
    return out;
  }

  const api = { MEASURES, COLUMNS, learn, compare };
  if (typeof module !== "undefined") module.exports = api; else root.DriftGuard = api;
})(this);
