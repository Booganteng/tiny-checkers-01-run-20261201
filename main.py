import json,os,sys
import urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+(i//4)%2 for i in range(32)]
def sq(r,f):
 return r*4+f//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
NB=[]
for i in range(32):
 r,f=R[i],C[i];t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  t.append((sq(r+dr,f+df),sq(r+2*dr,f+2*df)))
 NB.append(t)
N=[0]
LIM=20000
TT={}
class A(Exception):pass
def J(b,s,p,k,ds,x,path,taken,caps):
 if taken and not k and ((s>0 and R[x]==7) or (s<0 and R[x]==0)):
  caps.append((path,taken));return
 got=False
 for d in ds:
  mid,land=NB[x][d]
  if mid>=0 and b[mid]*s<0 and land>=0 and not b[land]:
   got=True;v=b[mid];b[mid]=0;b[x]=0;b[land]=p
   J(b,s,p,k,ds,land,path+(land,),taken+(mid,),caps)
   b[land]=0;b[mid]=v;b[x]=p
 if taken and not got: caps.append((path,taken))
def gen(b,s):
 caps=[]
 for i,p in enumerate(b):
  if p*s<=0: continue
  k=abs(p)==2;ds=(0,1,2,3) if k else (0,1) if s>0 else (2,3)
  J(b,s,p,k,ds,i,(i,),(),caps)
 if caps: return caps,[]
 steps=[]
 for i,p in enumerate(b):
  if p*s<=0: continue
  k=abs(p)==2;ds=(0,1,2,3) if k else (0,1) if s>0 else (2,3)
  for d in ds:
   to=NB[i][d][0]
   if to>=0 and not b[to]: steps.append(((i,to),()))
 return [],steps
def ev(b):
 v=0
 for i,p in enumerate(b):
  if not p: continue
  r,f=R[i],C[i]
  if p==1: v+=100+10*r+(3 if r==0 else 0)+(2 if 2<=f<=5 else 0)+(12 if r==6 else 6 if r==5 else 0)
  elif p==2: v+=225+4-abs(f-3)-abs(r-3)
  elif p==-1: v-=100+10*(7-r)+(3 if r==7 else 0)+(2 if 2<=f<=5 else 0)+(12 if r==1 else 6 if r==2 else 0)
  else: v-=225+4-abs(f-3)-abs(r-3)
 return v
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>LIM: raise A
 key=(tuple(b),s,d);e=TT.get(key);bm=None
 if e and e[0]>=d and abs(e[1])<9000:
  if e[2]==0: return e[1]
  if e[2]==1 and e[1]>=be: return e[1]
  if e[2]==2 and e[1]<=a: return e[1]
  bm=e[3]
 c,t=gen(b,s)
 if not c and not t: return -10000+pl
 if d<=0 and not c: return ev(b)*s+2*len(t)
 ms=c or t
 if c: ms.sort(key=lambda m:-len(m[1]))
 else: ms.sort(key=lambda m:-(R[m[0][-1]] if s>0 else 7-R[m[0][-1]]))
 if bm in ms: ms.remove(bm);ms.insert(0,bm)
 best=-10**9;bf=2;bv=None
 for (path,taken) in ms:
  p=b[path[0]];sv=[b[x] for x in taken];b[path[0]]=0
  for x in taken: b[x]=0
  z=path[-1]
  b[z]=2*s if abs(p)==1 and ((s>0 and R[z]==7) or (s<0 and R[z]==0)) else p
  try: v=-sr(b,-s,d-1,-be,-a,pl+1)
  finally:
   b[z]=0;b[path[0]]=p
   for x,w in zip(taken,sv): b[x]=w
  if v>best: best=v;bv=(path,taken)
  if best>a: a=best
  if a>=be: bf=1;break
 TT[key]=(d,best,bf,bv)
 return best
def choose(pos,legal):
 w=pos.split();b=[0]*32
 for i,ch in enumerate(w[0]):
  b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 s=1 if w[1]=='b' else -1
 c,t=gen(b,s)
 ms=c or t
 if len(ms)==1:
  p=ms[0][0];return "".join(F[C[x]]+str(R[x]+1) for x in p)
 best=None;sc={};TT.clear()
 for d in (2,4,6,8,10,12):
  N[0]=0
  if sc: ms.sort(key=lambda m:-sc.get(m,0))
  try:
   cur=None;cv=-10**9;a=-10**9;nd={}
   for m in ms:
    p=b[m[0][0]];sv=[b[x] for x in m[1]];b[m[0][0]]=0
    for x in m[1]: b[x]=0
    z=m[0][-1]
    b[z]=2*s if abs(p)==1 and ((s>0 and R[z]==7) or (s<0 and R[z]==0)) else p
    try: v=-sr(b,-s,d-1,-10**9,-a,1)
    finally:
     b[z]=0;b[m[0][0]]=p
     for x,w2 in zip(m[1],sv): b[x]=w2
    nd[m]=v
    if v>cv: cv=v;cur=m
    if v>a: a=v
   best,sc=cur,nd
   if N[0]>LIM//8: break
  except A: break
 p=(best or ms[0])[0]
 return "".join(F[C[x]]+str(R[x]+1) for x in p)
def post(path,body):
 q=u.Request(U+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r: return json.load(r)
 except Exception as e: sys.exit(f"{path}: {e}")
while True:
 g=post("/game",{})
 if g["status"]=="done": break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
