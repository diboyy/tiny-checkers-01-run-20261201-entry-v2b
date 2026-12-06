import json,os,urllib.request as u,urllib.error as e
M=0xFFFFFFFF;EV=0xF0F0F0F;OD=0xF0F0F0F0;F0=0x01010101;F7=0x80808080
MI=[int(f"{i:08b}"[::-1],2) for i in range(256)]
PM=bytes((1,6,6,4,5,9,7,2,7,12,12,10,15,19,17,12,17,22,22,20,25,29,27,22,27,32,32,30,0,0,0,0))
PK=bytes((1,3,4,2,3,5,4,2,3,5,6,4,5,7,6,4,4,6,7,5,4,6,5,3,2,4,5,3,2,4,3,1))
QN=PM[::-1];QK=PK[::-1]
TT={};HI={};ND=[0];CAP=10000
class C(Exception):pass
def mir(x):return MI[x&255]<<24|MI[x>>8&255]<<16|MI[x>>16&255]<<8|MI[x>>24]
def sh(x,d):
 if d<2:return((x&EV&~(F7,F0)[d])<<(4-d)|(x&OD&~(F7,F0)[d])<<(5-d))&M
 return((x&EV&~(F7,F0)[d-2])>>(d+2)|(x&OD&~(F7,F0)[d-2])>>(d+1))
def bits(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
def ev(U,E,K):
 a=U&~K;b=E&~K;c=U&K;d=E&K
 s=100*(a.bit_count()-b.bit_count())+175*(c.bit_count()-d.bit_count())
 return s+sum(map(PM.__getitem__,bits(a)))-sum(map(QN.__getitem__,bits(b)))+sum(map(PK.__getitem__,bits(c)))-sum(map(QK.__getitem__,bits(d)))
def cv(c,K):return 100*(c&~K).bit_count()+175*(c&K).bit_count()
def ex(U,E,K,q,p,c,k,o):
 f=False;Q=1<<q
 for d in range(4 if k else 2):
  if(m:=sh(Q,d))&E and(l:=sh(m,d))&~(U|E):
   s=l.bit_length()-1;U2=U^Q^l;E2=E^m
   if k:K2=K^Q^l
   elif s>=28:o.append((p+(s,),c|m));f=True;continue
   else:K2=K
   K2&=~m;ex(U2,E2,K2,s,p+(s,),c|m,k,o);f=True
 if not f and c:o.append((p,c))
def gn(U,E,K):
 p=~(U|E)&M;c=False
 for d,s in((0,U),(1,U),(2,U&K),(3,U&K)):
  A=sh(s,d)&E
  if sh(A,d)&p:c=True;break
 if c:
  o=[];x=U
  while x:
   b=x&-x;q=b.bit_length()-1;ex(U,E,K,q,(q,),0,(K>>q)&1,o);x^=b
  o.sort(key=lambda m:(-cv(m[1],K),-len(m[0])));return o,1
 t=[]
 for d,s in((0,U),(1,U),(2,U&K),(3,U&K)):
  y=sh(s,d)&p
  while y:
   v=y&-y;t.append(((sh(v,3-d).bit_length()-1,v.bit_length()-1),0));y^=v
 t.sort(key=lambda m:(-(m[0][1]>=28),-HI.get(m[0],0)));return t,0
def nx(U,E,K,q,t):
 p=q[0];w=q[-1];U2=U^(1<<p)^(1<<w);E2=E^t;kf=(K>>p)&1
 K2=K^(((1<<p)|(1<<w))if kf else((1<<w)if w>=28 else 0));K2&=~t
 return mir(E2),mir(U2),mir(K2)
def sr(U,E,K,d,a,b,y):
 ND[0]+=1
 if ND[0]>CAP:raise C
 k=(U,E,K);z=TT.get(k);bm=None
 if z:
  if z[0]>=d and(z[2]==0 or(z[2]==1 and z[1]>=b)or(z[2]==2 and z[1]<=a)):return z[1]
  bm=z[3]
 mv,cp=gn(U,E,K)
 if not mv:return-100000+y
 if d<=0 and not cp:return ev(U,E,K)
 if bm:
  for i,m in enumerate(mv):
   if m[0]==bm:mv[0],mv[i]=mv[i],mv[0];break
 bs=-1000000;bn=None;fl=2
 for m in mv:
  s=-sr(*nx(U,E,K,m[0],m[1]),d-1,-b,-a,y+1)
  if s>bs:
   bs=s;bn=m[0]
   if s>a:
    a=s;fl=0
    if a>=b:HI[m[0][:2]]=HI.get(m[0][:2],0)+d*d;fl=1;break
 TT[k]=(d,bs,fl,bn);return bs
def rt(U,E,K):
 mv,cp=gn(U,E,K)
 if not mv:return None
 if len(mv)==1:return mv[0][0]
 if len(TT)>120000:TT.clear();HI.clear()
 ND[0]=0;bs=None;sc={}
 for d in range(2,13):
  try:
   mv.sort(key=lambda m:-sc.get(m[0],0));a=-1000000;bb=None;bv=-1000000
   for m in mv:
    s=-sr(*nx(U,E,K,m[0],m[1]),d-1,-1000000,-a,1);sc[m[0]]=s
    if s>bv:bv=s;bb=m[0]
    if s>a:a=s
   bs=bb
  except C:break
 return bs
if __name__=="__main__":
 URL=os.environ.get("MAKEFUN_ENV_URL")
 if not URL:raise SystemExit("MAKEFUN_ENV_URL is not set")
 FL="abcdefgh"
 def ps(p,f):
  if f:p=tuple(31-s for s in p)
  return "".join(FL[2*(s&3)+((s>>2)&1)]+str((s>>2)+1)for s in p)
 def pr(z):
  B=W=K=0;A=z.split()
  for i,ch in enumerate(A[0]):
   if ch in"bB":B|=1<<i
   if ch in"wW":W|=1<<i
   if ch in"BW":K|=1<<i
  if A[1]=="b":return B,W,K,0
  return mir(W),mir(B),mir(K),1
 def post(p,b):
  r=u.Request(URL+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  try:
   with u.urlopen(r) as x:return json.load(x)
  except e.HTTPError as ex:return{"status":"error","code":ex.code}
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   lg=g["legal_moves"];U,E,K,f=pr(g["position"]);p=rt(U,E,K)
   m=ps(p,f)if p else None
   if m not in lg:m=max(lg,key=len)
   g=post("/move",{"game":g["game"],"move":m})
   if g.get("status")=="error":
    g=post("/move",{"game":g["game"],"move":lg[0]})
    if g.get("status")=="error":break
