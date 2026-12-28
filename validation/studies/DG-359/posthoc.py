"""After the first run, two questions. Not part of the saved protocol.

1. Why did two identical runs give different fingerprints?
2. Is "alerts dismissed" missed because healthy records never say "not dismissed"?

    python posthoc.py CODE_DIR
"""
import sys, os, random, asyncio, logging, warnings
warnings.filterwarnings("ignore"); logging.disable(50)
HERE = os.path.dirname(os.path.abspath(__file__)); src = open(HERE + "/run.py").read().replace("asyncio.run(main())", "")
code = sys.argv[1]; sys.argv = ["x", code, "none"]; exec(src)

async def ph():
    diff = big = 0; most = 0.0; names_differ = 0
    for i in range(100):
        got = []
        r = random.Random(f"same-{i}"); base = rows(120, r); recent = rows(120, r, sign="reviews")
        for _ in range(2):
            p = DriftGuardPipeline(); q = random.Random(1); p.learn_normal(sig(base, q), "t")
            got.append(await look(p, sig(recent, q)))
        diff += got[0] != got[1]; names_differ += got[0][1:] != got[1][1:]; most = max(most, abs(got[0][0] - got[1][0]))
    print(f"same input twice, own normal: {diff} of 100 answers differ; names or questions differ in {names_differ}; largest difference in score {most:.4f}")
    diff = names_differ = 0; most = 0.0
    for i in range(100):
        got = []; r = random.Random(f"same-{i}"); recent = rows(120, r)
        for _ in range(2): got.append(await look(DriftGuardPipeline(), sig(recent, random.Random(1))))
        diff += got[0] != got[1]; names_differ += got[0][1:] != got[1][1:]; most = max(most, abs(got[0][0] - got[1][0]))
    print(f"same input twice, fixed limits: {diff} of 100 answers differ; names or questions differ in {names_differ}; largest difference in score {most:.4f}")
    for say_no in (False, True):
        for share in (0, .25, .5):
            hit = 0
            for i in range(100):
                r = random.Random(f"dis-{say_no}-{share}-{i}"); p = DriftGuardPipeline(); base = rows(120, r); recent = rows(120, r)
                if say_no:
                    for t, d in base + recent:
                        if t is T.ACCESS_LOG: d["dismissed"] = False
                idx = [k for k, x in enumerate(recent) if x[0] is T.ACCESS_LOG]
                for k in r.sample(idx, round(len(idx) * share)): recent[k][1]["dismissed"] = True
                p.learn_normal(sig(base, r), "t"); s, _, _ = await look(p, sig(recent, r)); hit += s > 0
            print(f"alerts dismissed in {share:.0%} of access records, healthy records {'say not dismissed' if say_no else 'leave the entry out'}: fatigue named {hit} of 100")
asyncio.run(ph())
