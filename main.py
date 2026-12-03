import json,os,sys,urllib.request,urllib.error
# tiny-checkers-01: alpha-beta checkers engine in 4KB (see README.md)
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
A=[0]*32;W=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 A[q]=(0,0,3,5,8,12,18,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 W[q]=4*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+y//2
def sq(q):
 r=q//4;return F[(q%4)*2+r%2]+str(r+1)
def jm(bd,s,q,p,pa,ca,o,kg):
 a=0
 for d in range(4) if kg else (0,1) if s>0 else (2,3):
  l=J[q][d]
  if l<0 or bd[l]:continue
  m=S[q][d];t=bd[m]
  if not t or (t>0)==(s>0):continue
  a=1;bd[m]=0;bd[q]=0;bd[l]=p;pa.append(l);ca.append(m)
  if not kg and (l>27 if s>0 else l<4):o.append((tuple(pa),tuple(ca)))
  else:jm(bd,s,l,p,pa,ca,o,kg)
  pa.pop();ca.pop();bd[m]=t;bd[l]=0;bd[q]=p
 if not a and ca:o.append((tuple(pa),tuple(ca)))
def gn(bd,s):
 c=[];o=[]
 for q in range(32):
  p=bd[q]
  if p and (p>0)==(s>0):
   kg=p==2 or p==-2
   for d in range(4) if kg else (0,1) if s>0 else (2,3):
    l=J[q][d]
    if l>=0 and not bd[l]:
     m=S[q][d];t=bd[m]
     if t and (t>0)!=(s>0):jm(bd,s,q,p,[q],[],c,kg);break
    t=S[q][d]
    if t>=0 and not bd[t]:o.append(((q,t),()))
 return c or o
def vl(bd):
 m=0;p=0;n=0
 for q,x in enumerate(bd):
  if x==1:m+=100;p+=A[q]+8*(q<4);n+=1
  elif x==2:m+=320;p+=W[q];n+=1
  elif x==-1:m-=100;p-=A[31-q]+8*(q>27);n+=1
  elif x==-2:m-=320;p-=W[31-q];n+=1
 return m+p+m*(24-n)//96
N=[0];L=10000;T={};K=[None]*64;H=[0]*2048
class Z(Exception):pass
def do(bd,m):
 pa,ca=m;p=bd[pa[0]];bd[pa[0]]=0;ta=[]
 for c in ca:ta.append(bd[c]);bd[c]=0
 q=pa[-1];bd[q]=2 if p==1 and q>27 else -2 if p==-1 and q<4 else p
 return p,tuple(ta)
def bk(bd,m,p,ta):
 pa,ca=m;bd[pa[-1]]=0;bd[pa[0]]=p
 for c,t in zip(ca,ta):bd[c]=t
def ab(bd,s,d,a,e,pl,q):
 if q>=40:return 0
 N[0]+=1
 if N[0]>L:raise Z
 k=(tuple(bd),s,d,q) if q>=28 else (tuple(bd),s,d);t=T.get(k)
 if t and t[0]>=d:
  if t[2]==1:return t[1]
  if t[2]==2 and t[1]>=e:return t[1]
  if t[2]==3 and t[1]<=a:return t[1]
 mv=gn(bd,s)
 if not mv:return -99999+pl
 if d<=0 and not mv[0][1]:return vl(bd)*s+4
 mv.sort(key=lambda m:(-len(m[1]),-H[(0 if s>0 else 1024)+m[0][0]*32+m[0][-1]]))
 if t and t[3] in mv:mv.remove(t[3]);mv.insert(0,t[3])
 elif pl<64 and K[pl] in mv:mv.remove(K[pl]);mv.insert(0,K[pl])
 a0=a;be=None;v=-10**9
 for m in mv:
  p,ta=do(bd,m);x=-ab(bd,-s,d-1,-e,-a,pl+1,0 if m[1] else q+1);bk(bd,m,p,ta)
  if x>v:v=x;be=m
  if v>a:a=v
  if a>=e:
   if not m[1]:
    if pl<64:K[pl]=m
    H[(0 if s>0 else 1024)+m[0][0]*32+m[0][-1]]+=d*d
   break
 if len(T)>300000:T.clear()
 T[k]=(d,v,1 if v>a0 and v<e else 2 if v>=e else 3,be)
 return v
def go(bd,s,q):
 global L
 L=16000 if sum(1 for x in bd if x)<=12 else 10000
 mv=gn(bd,s)
 if len(mv)<2:return mv[0]
 bm=mv[0]
 for d in range(1,13):
  N[0]=0;sc=[]
  try:
   for m in mv:
    p,ta=do(bd,m);x=-ab(bd,-s,d-1,-10**9,10**9,1,0 if m[1] else q+1);bk(bd,m,p,ta);sc.append((x,m))
  except Z:break
  sc.sort(key=lambda z:-z[0]);bm=sc[0][1];mv=[m for _,m in sc]
 return bm
def rq(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+" HTTP "+str(e.code))
M={".":0,"b":1,"B":2,"w":-1,"W":-2}
while 1:
 g=rq("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();bd=[M[c] for c in ps[0]];s=1 if ps[1]=="b" else -1
  mv=go(bd,s,int(ps[2]));ms="".join(sq(q) for q in mv[0])
  if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
  g=rq("/move",{"game":g["game"],"move":ms})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
