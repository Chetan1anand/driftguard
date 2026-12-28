"""Repeat of DG-VAL-002. Design and pass marks: ChatGPT. Repeat: Claude. Invented data only.

    python dg_val_002_repeat.py CODE_DIR SEED OUT.csv [hardest|five]    # "hardest" = only 20% of records and entries missing; "five" = the five stages with 10% missing
"""
import sys,os,random,csv,asyncio,logging,warnings,time
warnings.filterwarnings("ignore"); logging.disable(50)
code,seed,out=sys.argv[1:4]; hard="hardest" in sys.argv; five="five" in sys.argv; sys.argv=["x"]; code=os.path.abspath(code)
sys.path[:0]=[code+"/backend",code+"/validation"]
import business_test as bt, daily_scenarios as ds
from datetime import datetime,timedelta
from models import RawSignal,SignalType as T
K=list(T)[:6]; BIZ=list(ds.ALL); NOW=datetime(2026,12,27)
def mk(b,r,busy=False,signs=None,share=0):
    rows=[]
    for i in range(120):
        t=K[i%6]; d=bt.normal(t,ds.ALL[b],r)
        if busy: ds.busy(t,d,r)
        rows.append((t,d))
    for t,f in (signs or {}).items():
        idx=[i for i,x in enumerate(rows) if x[0] is t]
        for i in r.sample(idx,round(len(idx)*share)): rows[i][1].update(f(r))
    return rows
def sig(rows,r,rec=0,fld=0):
    if rec: rows=[rows[i] for i in sorted(r.sample(range(len(rows)),round(len(rows)*(1-rec))))]
    return [RawSignal(signal_type=t,source="invented",timestamp=NOW-timedelta(hours=i),data={**{k:v for k,v in d.items() if not fld or r.random()>=fld},"team_id":"t"}) for i,(t,d) in enumerate(rows)]
async def main():
    p=ds.PIPE; rows=[]; t0=time.time()
    miss=[(.2,.2)] if hard else [(0,.1),(.1,0),(.1,.1),(.1,.2),(.2,.1)] if five else [(a,b) for a in(0,.1,.2) for b in(0,.1,.2)]
    cells=[(d,s) for d in bt.DRIFT for s in(.2,.25,.3)]+[("busy",0),("ordinary",0)]
    for rec,fld in miss:
        for name,s in cells:
            r=random.Random(f"{seed}-{rec}-{fld}-{name}-{s}"); hit=any_=ask=err=note=0
            for i in range(100):
                b=BIZ[i%10]; base=mk(b,r); z=mk(b,r,name=="busy",bt.DRIFT.get(name),s)
                try:
                    p.learn_normal(sig(base,r,0,fld),"t"); p.get_temporal_engine()._history.clear()
                    rep=await p.process(sig(z,r,rec,fld),team_id="t")
                    a={c.pattern.value for c in rep.active_patterns}; hit+=name in a; any_+=bool(a); ask+=bool(rep.metadata.get("questions")); note+=bool(rep.metadata.get("not_enough"))
                except Exception as e: err+=1
            rows.append([rec,fld,name,s,hit,any_,ask,note,err])
        csv.writer(open(out,"w")).writerows(rows); print(seed,rec,fld,round(time.time()-t0),flush=True)

asyncio.run(main())
