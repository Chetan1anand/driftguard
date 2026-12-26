"""Marks from PROTOCOL.md applied to the four result files."""
import csv, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = ["live", "repair", "fixed", "simple"]
D = {m: {(r["data"], r["name"], float(r["share"])): {k: int(r[k]) for k in ("teams", "named", "any_alert", "asked")} for r in csv.DictReader(open(m + ".csv"))} for m in M}
H = ["Ordinary weeks", "Busy season", "New staff", "Incident handled openly"]
S = ["Fatigue", "Overconfidence", "Hurry", "Quiet_Fear", "Hoarding", "Compliance_Theater"]
def ci(k, n, z=1.96):
    p = k / n; c = p + z*z/(2*n); w = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)); q = 1 + z*z/n
    return (c - w)/q, (c + w)/q
def cell(m, data, name, share, key):
    x = D[m][data, name, share]; lo, hi = ci(x[key], x["teams"]); return x[key]/x["teams"], lo, hi
f = lambda t: f"{t[0]:.0%} ({t[1]:.0%}-{t[2]:.0%})"
for data in ("clean", "messy"):
    print(f"\n== {data}\nHealthy teams: any alert" + " | owner asked (repair)")
    for h in H: print(f"  {h:26s}" + "".join(f"{f(cell(m, data, h, 0.0, 'any_alert')):>18s}" for m in M) + f"   asked {cell('repair', data, h, 0.0, 'asked')[0]:.0%}")
    print("Named, by share of records showing it" )
    for s in S + ["Far_more_records"]:
        for sh in (.1, .2, .3, .5): print(f"  {s:20s}{sh:4.0%}" + "".join(f"{f(cell(m, data, s, sh, 'named')):>18s}" for m in M[:3]) + f"   any: simple {cell('simple', data, s, sh, 'any_alert')[0]:.0%} live {cell('live', data, s, sh, 'any_alert')[0]:.0%} repair {cell('repair', data, s, sh, 'any_alert')[0]:.0%}   asked {cell('repair', data, s, sh, 'asked')[0]:.0%}")
    bal = {}
    for m in M:
        up = [cell(m, data, s, sh, "any_alert")[0] for s in S for sh in (.3, .5)]; dn = [cell(m, data, h, 0.0, "any_alert")[0] for h in H]
        bal[m] = (sum(up)/len(up), sum(dn)/len(dn))
        print(f"balanced {m:8s} drifting {bal[m][0]:.1%}  healthy {bal[m][1]:.1%}  score {bal[m][0]-bal[m][1]:.1%}")
    for m in ("live", "repair"):
        p1 = {s: cell(m, data, s, .5, "named")[0] >= .8 and cell(m, data, s, .5, "named")[1] >= .75 for s in S}
        p2 = {h: cell(m, data, h, 0.0, "any_alert")[0] <= .1 for h in H}
        g = (bal[m][0]-bal[m][1]) - (bal["simple"][0]-bal["simple"][1])
        print(f"{m}: P1 {sum(p1.values())}/6 {[k for k in p1 if not p1[k]]}  P2 {sum(p2.values())}/4 {[k for k in p2 if not p2[k]]}  P3 gain {g:+.1%} {'met' if g >= .1 else 'NOT met'}")
