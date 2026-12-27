"""Repeat of DG-1328819-TEST-001, through the app's own routes. Design: ChatGPT. Repeat and the two smaller rises: Claude.

    python test_001_repeat.py CODE_DIR
"""
import sys,os,random,json,logging,warnings; warnings.filterwarnings("ignore"); logging.disable(50)
sys.path.insert(0,os.path.join(os.path.abspath(sys.argv[1]),"backend"))
from fastapi.testclient import TestClient
from api.middleware.auth import get_current_user
from main import app
from models import User,UserRole
app.dependency_overrides[get_current_user]=lambda: User(email="t@d.local",full_name="T",role=UserRole.ADMIN,organization="T")
def day(r): return dict(access_count=r.randint(80,120),unique_resources=r.randint(30,50),role_match=True,days_since_review=30)
def js(x): return json.dumps([{"signal_type":"access_log","data":d} for d in x])
out={}
with TestClient(app) as c:
    for name,(a,u) in {"healthy":(None,None),"surge as ChatGPT (about 14x)":((1200,1600),(600,800)),"3 to 4x":((300,400),(120,160)),"6x":((580,620),(230,250))}.items():
        r=random.Random("1328819-"+name); n=dict(alert=0,hoard=0,ask=0,bad=0,uncompared=0)
        for i in range(200):
            base=[day(r) for _ in range(60)]; rec=[day(r) for _ in range(20)]
            if a:
                for k in (1,8,15): rec[k]["access_count"]=r.randint(*a); rec[k]["unique_resources"]=r.randint(*u)
            t=f"{name}-{i}"
            q=c.post("/api/v1/teams/normal",json={"team":t,"records":js(base),"replace":True}); z=c.post("/api/v1/teams/check",json={"team":t,"records":js(rec)})
            n["bad"]+=(q.status_code!=200)+(z.status_code!=200); y=z.json(); p=[v["pattern"] for v in y["alerts"]]
            n["alert"]+=bool(p); n["hoard"]+="Hoarding" in p; n["ask"]+=bool(y["questions"]); n["uncompared"]+=(not y["compared"]) or y["unread"]>0
        print(name,n,flush=True)
