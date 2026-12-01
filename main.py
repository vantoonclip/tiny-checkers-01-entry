import json,os,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL","")
def P(p,b):
 r=U.Request(E+p,data=json.dumps(b).encode())
 with U.urlopen(r)as x:return json.load(x)
NB=[]
for s in range(64):
 d=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  t=s+8*a+b;j=s+16*a+2*b
  d.append((t if 0<=t<64 and 0<=s%8+b<8 else -1,j if 0<=j<64 and 0<=s%8+2*b<8 else -1))
 NB.append(d)
VM=[0]*64;VK=[0]*64
for s in range(64):
 r,f=s//8,s%8
 VM[s]=5*r+4*(f in(3,4))+2*(f in(2,5))+6*(r==0)
 VK[s]=6*(f in(3,4))+3*(f in(2,5))+3*(2<=r<=5)
def ps(p):
 B=[0,0,0,0];q=p.split()[0]
 for i,c in enumerate(q):
  if c!='.':
   r=i//4;f=(i%4)*2+(r&1);B['bBwW'.index(c)]|=1<<(r*8+f)
 return tuple(B)
def jp(om,ok,em,ek,sd,s,k,ph,tk):
 oc=om|ok|em|ek;en=em|ek;o=[]
 ds=range(4) if k else range(2) if sd==0 else range(2,4)
 for d in ds:
  t,j=NB[s][d]
  if t>=0 and (en>>t)&1 and j>=0 and not (oc>>j)&1:
   a,b=om,ok
   if k:b=(ok^(1<<s))|(1<<j)
   else:a=(om^(1<<s))|(1<<j)
   c,e2=em,ek
   if (em>>t)&1:c=em^(1<<t)
   else:e2=ek^(1<<t)
   cr=(not k) and (j>=56 if sd==0 else j<8)
   if cr:o.append((ph+(j,),tk|(1<<t),1))
   else:
    q=jp(a,b,c,e2,sd,j,k,ph+(j,),tk|(1<<t))
    if q:o+=q
    else:o.append((ph+(j,),tk|(1<<t),0))
 return o
def gn(B,sd):
 om,ok=B[sd*2],B[sd*2+1];em,ek=B[2-sd*2],B[3-sd*2]
 oc=om|ok|em|ek;en=em|ek;cs=[];ms=[];pc=om|ok
 while pc:
  l=pc&-pc;pc^=l;s=l.bit_length()-1;k=(ok>>s)&1
  ds=range(4) if k else range(2) if sd==0 else range(2,4)
  jf=0
  for d in ds:
   t,j=NB[s][d]
   if t>=0 and (en>>t)&1 and j>=0 and not (oc>>j)&1:jf=1;break
  if jf:cs+=jp(om,ok,em,ek,sd,s,k,(s,),0)
  else:
   for d in ds:
    t,j=NB[s][d]
    if t>=0 and not (oc>>t)&1:
     cr=(not k) and (t>=56 if sd==0 else t<8)
     ms.append(((s,t),0,1 if cr else 0))
 return cs if cs else ms
def mk(B,sd,m):
 ph,tk,cr=m;a,z=ph[0],ph[-1];C=list(B);o=sd*2
 if (B[o+1]>>a)&1:C[o+1]=(B[o+1]^(1<<a))|(1<<z)
 else:
  C[o]=B[o]^(1<<a)
  if cr:C[o+1]=B[o+1]|(1<<z)
  else:C[o]|=1<<z
 e=2-sd*2;C[e]=B[e]&~tk;C[e+1]=B[e+1]&~tk
 return tuple(C)
def ev(B,sd):
 sc=0
 for i,v,t in((0,100,VM),(1,175,VK),(2,-100,VM),(3,-175,VK)):
  m=B[i]
  while m:
   l=m&-m;s=l.bit_length()-1;m^=l;sc+=v+(t[s] if i<2 else -t[63-s])
 n=B[0].bit_count()+B[1].bit_count()+B[2].bit_count()+B[3].bit_count()
 if sc>0:sc+=(24-n)*2
 elif sc<0:sc-=(24-n)*2
 return sc if sd==0 else -sc
TT={};KL=[[0,0] for _ in range(64)]
ND=[0];LM=18000;Z=-10**9
class BO(Exception):pass
def qs(B,sd,al,be,pl):
 ND[0]+=1
 if ND[0]>LM:raise BO
 st=ev(B,sd)
 if st>=be:return be
 if st>al:al=st
 ms=gn(B,sd)
 if not ms:return -9999+pl
 if not ms[0][1]:return al
 ms.sort(key=lambda m:-m[1].bit_count())
 for m in ms:
  v=-qs(mk(B,sd,m),1-sd,-be,-al,pl+1)
  if v>al:al=v
  if al>=be:return be
 return al
def sr(B,sd,d,al,be,pl):
 ND[0]+=1
 if ND[0]>LM:raise BO
 if d<=0:return qs(B,sd,al,be,pl)
 k=(B,sd);e=TT.get(k);a0=al
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  elif e[2]==2:be=min(be,e[1])
  if al>=be:return e[1]
 ms=gn(B,sd)
 if not ms:return -9999+pl
 tm=e[3] if e else None
 ms.sort(key=lambda m:(m!=tm,-m[1].bit_count(),m not in KL[pl]))
 bs=Z;bm=None
 for m in ms:
  v=-sr(mk(B,sd,m),1-sd,d-1,-be,-al,pl+1)
  if v>bs:bs=v;bm=m
  if bs>al:al=bs
  if al>=be:
   if not m[1] and m not in KL[pl]:
    KL[pl][1]=KL[pl][0];KL[pl][0]=m
   break
 if bs<=a0:fl=2
 elif bs>=be:fl=1
 else:fl=0
 TT[k]=(d,bs,fl,bm)
 return bs
def ch(B,sd,lg):
 TT.clear()
 ms=gn(B,sd)
 if len(ms)==1:return ms[0]
 best=ms[0]
 for d in range(1,13):
  ND[0]=0
  try:
   al=Z;bb=None;bv=Z
   if best in ms:ms.remove(best);ms.insert(0,best)
   for m in ms:
    v=-sr(mk(B,sd,m),1-sd,d-1,Z,-al,1)
    if v>bv:bv=v;bb=m
    if v>al:al=v
   best=bb
  except BO:
   break
 return best
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   B=ps(g["position"]);sd=0 if g["colour"]=="black" else 1
   mv=ch(B,sd,g["legal_moves"])
   s="".join("abcdefgh"[x&7]+str(x//8+1) for x in mv[0])
   if s not in g["legal_moves"]:s=g["legal_moves"][0]
   g=P("/move",{"game":g["game"],"move":s})
