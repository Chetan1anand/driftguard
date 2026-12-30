"""Shewhart control limits for the daily checks. Invented data only.

    python validation/control_chart.py RESULT.txt [RESULT.txt ...]

Each RESULT.txt is the printed output of daily_scenarios.py for one date.
Limits: mean plus or minus three standard errors (p-chart, 100 teams per run).
"""
import math, re, sys

rows, scores = {}, []
for name in sys.argv[1:]:
    text = open(name, encoding="utf-8").read()
    scores.append(int(re.search(r"(\d+) of 16", text)[1]))
    for line in text.splitlines():
        m = re.match(r"   (\S.*?)\s{2,}(\d+)%\s+(pass|FAIL)", line)
        if m: rows.setdefault(m[1], []).append(int(m[2]))
if not rows: sys.exit("Give at least one result file.")
print("Checks passed per run:", scores)
for check, v in rows.items():
    p = sum(v) / len(v) / 100; s = 3 * math.sqrt(p * (1 - p) / 100)
    low, high = max(0, p - s), min(1, p + s)
    outside = [x for x in v if not low - 1e-9 <= x / 100 <= high + 1e-9]
    print(f"{check:36s} mean {p:6.1%}   limits {low:.1%} to {high:.1%}   outside: {outside or 'none'}")
