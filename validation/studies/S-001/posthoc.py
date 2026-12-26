"""NOT PLANNED IN ADVANCE. The simple rule with its limit chosen, after the fact, to suit it best. Clean and messy data.
python posthoc.py CODE_DIR"""
import sys, re
src = open(__file__.replace("posthoc", "run")).read()
sys.argv = ["run.py", sys.argv[1], "simple", "/dev/null"]
src = src.replace("asyncio.run(main())", "").replace("        if abs(fmean(b[k]) - fmean(a[k])) / se > cut: return True\n    return False", "        best = max(best, abs(fmean(b[k]) - fmean(a[k])) / se)\n    return best").replace("    for k in keys:\n        se", "    best = 0.0\n    for k in keys:\n        se")
exec(src)
S = list(bt.DRIFT)
def welch(a, b):
    """The planned rule used only the normal period's spread, so one odd day after a spotless normal looked enormous. This uses both."""
    def table(sig):
        x = {}
        for q in sig:
            for k, v in q.data.items():
                if isinstance(v, (int, float)): x.setdefault((q.signal_type, k), []).append(float(v))
        return x
    a, b, best = table(a), table(b), 0.0
    for k in a:
        if k in b and len(a[k]) >= 5 and len(b[k]) >= 4:
            n, m = len(a[k]), len(b[k]); pooled = ((n * pvariance(a[k]) + m * pvariance(b[k])) / (n + m - 2)) * (1 / n + 1 / m)
            if pooled > 0: best = max(best, abs(fmean(a[k]) - fmean(b[k])) / math.sqrt(pooled))
    return best
for rule in (simple, welch):
  for messy in (False, True):
    z = {}
    for name, share in [(h, 0.0) for h in HEALTHY] + [(s, x) for s in S for x in (.3, .5)]:
        r = random.Random(f"{SEED}-{messy}-{name}-{share}"); z[name, share] = []
        for _ in range(N):
            b = business(r); a = records(b, r, 120, messy)
            c = records(b, r, 60, messy, HEALTHY.get(name)) if name in HEALTHY else records(b, r, 60, messy, None, DRIFTS[name], share)
            z[name, share].append(rule(a, c))
    def at(cut):
        rate = {k: sum(v > cut for v in vs) / N for k, vs in z.items()}
        up = [v for k, v in rate.items() if k[1]]; dn = [v for k, v in rate.items() if not k[1]]
        return sum(up) / len(up), sum(dn) / len(dn), rate
    best = max((at(c / 10)[0] - at(c / 10)[1], c / 10) for c in range(20, 150))
    u, d, rate = at(best[1])
    print(rule.__name__, "messy" if messy else "clean", f"best limit z={best[1]}: drifting {u:.1%}, healthy {d:.1%}, score {best[0]:.1%};", {k[0]: f"{v:.0%}" for k, v in rate.items() if not k[1]})
