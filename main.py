import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
NB=[[-1]*4 for _ in range(32)]
PM=[];PK=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 PM.append(4*r+3-abs(2*f-7)//2);PK.append(10-(abs(2*f-7)+abs(2*r-7))//2)
 for d in range(4):
  x=r+1-2*(d//2);y=f+2*(d&1)-1
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:NB[s][d]=4*x+(y-(x&1))//2
N=0;B=5000;TT={}
class A(Exception):pass
def c(x):return x.bit_count()
def j(s,pa,ca,mm,kk,oo,pp,kg,D,fr,out,sc):
 e=oo|pp;o=mm|kk|e;ex=0
 for d in ((0,1,2,3) if kg else D):
  q=NB[s][d]
  if q>=0 and (e>>q)&1:
   t=NB[q][d]
   if t>=0 and not (o>>t)&1:
    ex=1;v=sc+(8 if (pp>>q)&1 else 4);a=1<<s;b=1<<t;g=1<<q
    if kg:m2=mm;k2=kk^a^b
    else:m2=mm^a^b;k2=kk
    if (oo>>q)&1:o2=oo^g;p2=pp
    else:o2=oo;p2=pp^g
    if not kg and (t>>2)==fr:out.append((pa+(t,),ca+(q,),m2^b,k2^b,o2,p2,v+25))
    else:j(t,pa+(t,),ca+(q,),m2,k2,o2,p2,kg,D,fr,out,v)
 if not ex and ca:out.append((pa,ca,mm,kk,oo,pp,sc))
def G(m,k,om,ok,sd):
 D=(2*sd,2*sd+1);fr=7*(1-sd);oc=m|k|om|ok;out=[];p=m|k
 while p:
  b=p&-p;p^=b;s=b.bit_length()-1
  j(s,(s,),(),m,k,om,ok,(k>>s)&1,D,fr,out,0)
 if out:return out,1
 p=m|k
 while p:
  b=p&-p;p^=b;s=b.bit_length()-1
  kg=(k>>s)&1
  for d in ((0,1,2,3) if kg else D):
   t=NB[s][d]
   if t>=0 and not (oc>>t)&1:
    a=1<<s;e=1<<t
    if kg:m2=m;k2=k^a^e;sc=0
    elif (t>>2)==fr:m2=m^a;k2=k^e;sc=25
    else:m2=m^a^e;k2=k;sc=0
    out.append(((s,t),(),m2,k2,om,ok,sc))
 return out,0
def u(x,T,v=0):
 s=0
 while x:
  b=x&-x;i=b.bit_length()-1;s+=T[28-i+2*(i&3)] if v else T[i];x^=b
 return s
def E(m,k,om,ok,sd):
 s=100*(c(m)-c(om))+260*(c(k)-c(ok))
 s+=u(m,PM,sd)-u(om,PM,1-sd)+u(k,PK)-u(ok,PK)
 t=c(m)+c(k)+c(om)+c(ok)
 if t<=10:s+=s//2
 return s
def S(m,k,om,ok,sd,d,al,be,nc,pl):
 global N
 N+=1
 if N>B:raise A
 if nc>=40:return 0
 mv,cp=G(m,k,om,ok,sd)
 if not mv:return -29999+pl
 if d<=0 and not cp:return E(m,k,om,ok,sd)
 key=m|k<<32|om<<64|ok<<96|sd<<128|nc<<129
 e=TT.get(key)
 if e and e[0]>=d:
  v=e[2]
  if v>29000:v-=pl
  elif v<-29000:v+=pl
  if e[1]==0:return v
  if e[1]==1 and v>al:al=v
  elif e[1]==2 and v<be:be=v
  if al>=be:return v
 mv.sort(key=lambda z:-z[6]-(9999 if e and z[0]==e[3] else 0))
 ao=al;best=-10**9;bp=None;fl=2
 for z in mv:
  pa,ca,m2,k2,o2,p2,sc=z
  v=-S(o2,p2,m2,k2,1-sd,d-1,-be,-al,0 if ca else nc+1,pl+1)
  if v>best:best=v;bp=pa
  if best>al:al=best
  if al>=be:fl=1;break
 else:fl=0 if best>ao else 2
 if len(TT)>300000:TT.clear()
 TT[key]=(d,fl,best+pl if best>29000 else best-pl if best<-29000 else best,bp)
 return best
def q(n):
 f=ord(n[0])-97;r=int(n[1])-1
 return 4*r+(f-(r&1))//2
def P(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode())
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except Exception:sys.exit()
def C(pos,legal):
 global B,N
 bd,si,nc=pos.split();sd=si=='w';nc=int(nc)
 Y=[0]*4
 for i,ch in enumerate(bd):
  if ch!='.':Y['bBwW'.index(ch)]|=1<<i
 bm,bk,wm,wk=Y
 if len(legal)==1:return legal[0]
 am,ak,ao,ap=(bm,bk,wm,wk) if sd==0 else (wm,wk,bm,bk)
 mv,cp=G(am,ak,ao,ap,sd)
 mine={z[0]:z for z in mv}
 envs=[]
 for ms in legal:
  pa=tuple(q(ms[i:i+2]) for i in range(0,len(ms),2))
  if pa in mine:envs.append((ms,mine[pa]))
 if not envs:return legal[0]
 t=c(bm)+c(bk)+c(wm)+c(wk)
 B=5000 if t>16 else 10000 if t>10 else 20000
 N=0;best=envs[0][0];order=envs
 for depth in range(1,64):
  try:
   al=-10**9;sc=[]
   for ms,z in order:
    _,ca,m2,k2,o2,p2,_=z
    v=-S(o2,p2,m2,k2,1-sd,depth-1,-10**9,-al,0 if ca else nc+1,1)
    sc.append((v,ms,z))
    if v>al:al=v
   sc.sort(reverse=True);best=sc[0][1];order=[(m2,z2) for _,m2,z2 in sc]
  except A:break
 return best
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
 print(g["game"],g["outcome"],file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
