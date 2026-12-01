import json as j,os,urllib.request as U
M=100000;N=5000;D=12
Y=(3,4,-5,-4);A=(0,0,2,4,7,11,16,0);MP=[];KP=[]
S=tuple(tuple(t if 0<=t<32 and(q%8!=7 if d&1 else q%8) else -1 for d in range(4) for t in(q+Y[d]+(q>>2&1),)) for q in range(32))
P=tuple(tuple(S[S[q][d]][d] if S[q][d]>=0 else -1 for d in range(4)) for q in range(32))
for q in range(32):
 r,f=q>>2,(q&3)*2|(q>>2&1)
 MP.append(A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0));KP.append(3*(min(f,7-f)+min(r,7-r))-6)
MP=tuple(MP);KP=tuple(KP)
def Q(n):
 f=ord(n[0])-97;r=int(n[1])-1;return r*4+(f-(r&1))//2
def C(mv):
 p=[Q(mv[i:i+2]) for i in range(0,len(mv),2)];c=0
 for a,b in zip(p,p[1:]):
  if abs(b-a)>5:c|=1<<((a+b+(a>>2&1))//2)
 return p[0],p[-1],c
def J(s,q,k,d,o,t,a,c,O):
 y=0
 for z in d:
  l=P[q][z];v=S[q][z]
  if l>=0 and not(o>>l)&1 and(t>>v)&1:
   y=1;w=a|(1<<v)
   if not k and(c>>l)&1:O.append((s|l<<5|1024,w))
   else:J(s,l,k,d,o&~(1<<v),t&~(1<<v),w,c,O)
 if not y and a:O.append((s|q<<5,a))
E=((0,1),(2,3),(0,1,2,3))
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;c=0xF0000000 if s==0 else 15;O=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=(k>>q)&1;J(q,q,g,E[2 if g else s],o^l,t,0,c,O)
 if O:return list(dict.fromkeys(O))
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=(k>>q)&1;d=E[2 if g else s]
  for z in d:
   t=S[q][z]
   if t>=0 and not(o>>t)&1:O.append((q|t<<5|(1024 if(not g and(c>>t)&1) else 0),0))
 return O
def K(b,w,k,s,m,c,q):
 f=m&31;t=(m>>5)&31;u=(1<<f)|(1<<t)
 nb,nw=(b^u,w&~c) if s==0 else(b&~c,w^u)
 n=k&~c
 if(k>>f)&1:n^=u
 elif m&1024:n|=1<<t
 return nb,nw,n,0 if c else q+1
def V(b,w,k,s):
 a=p=0
 for m,z in((b,1),(w,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;u=q if z>0 else 31-q
   if(k>>q)&1:a+=140*z;p+=KP[u]*z
   else:a+=100*z;p+=MP[u]*z
 n=(b|w).bit_count();v=a+p+int(a*(24-n)/96)
 return v if s==0 else -v
T={};L=[[0,0] for _ in range(128)];n=0;l=0;x=0
def R(mv,t,v,p,s,k):
 a,b=L[p]
 mv.sort(key=lambda mc:1<<60 if mc[0]==t and mc[1]==v else(1<<59)+mc[1].bit_count()*1000+(mc[1]&k).bit_count()*100+(1024 if mc[0]&1024 else 0) if mc[1] else 1<<58 if mc[0]&1024 else(1<<57)+1 if mc[0]==a else 1<<57 if mc[0]==b else 0,reverse=True)
def S_(b,w,k,s,d,a,B,p,q,g):
 global n,x
 n+=1
 if l and n>=l:x=1;return 0
 if q>=40 or g>=400:return 0
 mv=G(b,w,k,s)
 if not mv:return-M+p
 if p>100 or(d<=0 and not mv[0][1]):return V(b,w,k,s)
 y=g*(g>388);e=T.get((b,w,k,s,q,y));t=-1;v=0
 if e:
  t,v=e[3],e[4]
  if e[0]>=d:
   z=e[1]+p*((e[1]<-M+1000)-(e[1]>M-1000))
   if e[2]==1:return z
   if e[2]==2 and z>=B:return z
   if e[2]==3 and z<=a:return z
 R(mv,t,v,p,s,k);a0=a;be=-M-1;bm=mv[0][0];bc=mv[0][1]
 for m,c in mv:
  nb,nw,nk,nq=K(b,w,k,s,m,c,q);z=-S_(nb,nw,nk,s^1,d-1,-B,-a,p+1,nq,g+1)
  if x:return 0
  if z>be:be,bm,bc=z,m,c;a=max(a,z)
  if a>=B:
   if c==0 and not(m&1024):
    if L[p][0]!=m:L[p][1]=L[p][0];L[p][0]=m
   break
 T[(b,w,k,s,q,y)]=(d,be+p*((be<-M+1000)-(be>M-1000)),3 if be<=a0 else(2 if be>=B else 1),bm,bc)
 return be
def Ch(b,w,k,s,q,g,lg):
 global n,l,x,T
 mv=G(b,w,k,s)
 if not mv:return None
 if len(mv)==1:return Mt(mv[0],lg)
 T={}
 for i in range(128):L[i][0]=L[i][1]=0
 sc={}
 for d in range(1,D+1):
  n=0;l=0 if d==1 else N;x=0;a=-M-1
  for m,c in mv:
   nb,nw,nk,nq=K(b,w,k,s,m,c,q);z=-S_(nb,nw,nk,s^1,d-1,-M-1,-a,1,nq,g+1)
   if x:break
   sc[(m,c)]=z;a=max(a,z)
  if x:break
  mv.sort(key=lambda mc:sc[mc],reverse=True)
  if sc[mv[0]]>=M-200:break
 return Mt(mv[0],lg)
def Mt(mv,lg):
 m,c=mv
 return next((s for s in lg if C(s)==(m&31,(m>>5)&31,c)),lg[0])
U_=os.environ["MAKEFUN_ENV_URL"]
def Po(p,b):
 r=U.Request(U_+p,data=j.dumps(b).encode())
 with U.urlopen(r) as z:return j.load(z)
while True:
 g=Po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();e=list(enumerate(p[0]));b=sum(1<<i for i,ch in e if ch in"bB");w=sum(1<<i for i,ch in e if ch in"wW");k=sum(1<<i for i,ch in e if ch in"BW")
  mv=Ch(b,w,k,0 if p[1]=="b" else 1,int(p[2]),g["plies"],g["legal_moves"])
  g=Po("/move",{"game":g["game"],"move":mv})
