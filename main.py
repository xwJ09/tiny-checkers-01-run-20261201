import os,json,http.client as H,urllib.parse as U
u=os.environ['MAKEFUN_ENV_URL'];o=U.urlparse(u);C=H.HTTPConnection(o.hostname,o.port or 80,timeout=9)
def q(r,b):
 global C
 try:return _q(r,b)
 except Exception:C=H.HTTPConnection(o.hostname,o.port or 80,timeout=9);return _q(r,b)
def _q(r,b):
 C.request('POST',r,json.dumps(b),{'Content-Type':'application/json'});R=C.getresponse();d=R.read()
 if R.status!=200:raise ValueError(R.status)
 return json.loads(d)
def nm(s):return chr(97+(s&3)*2+((s>>2)&1))+str((s>>2)+1)
D=((1,-1),(1,1),(-1,-1),(-1,1))
def Q(x,y):return x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1
S=[];J=[]
for s in range(32):
 r,f=s>>2,(s&3)*2+((s>>2)&1)
 S.append([Q(r+d,f+e)for d,e in D]);J.append([Q(r+2*d,f+2*e)for d,e in D])
PM=[-1,8,4,8,1,1,1,0,2,6,6,3,6,9,9,5,9,13,13,10,15,18,18,14,21,22,22,22,0,0,0,-1]
PK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
PW=PM[::-1]
TT={};HH={};ND=[0];BD=9999;N=-10**9
E=Exception
def ds(k,b):return(0,1,2,3)if k else(0,1)if b else(2,3)
def jp(s,k,um,uk,em,ek,blk,pa,ca,out):
 oc=um|uk|em|ek;an=0
 for d in ds(k,blk):
  m=S[s][d];t=J[s][d]
  if t<0 or oc>>t&1:continue
  if (em|ek)>>m&1:
   an=1;pa.append(t);ca.append(m)
   if not k and((blk and t>=28)or(not blk and t<4)):out.append((tuple(pa),tuple(ca),1))
   else:jp(t,k,um,uk,em&~(1<<m),ek&~(1<<m),blk,pa,ca,out)
   pa.pop();ca.pop()
 if not an and ca:out.append((tuple(pa),tuple(ca),0))
def gn(um,uk,em,ek,blk):
 out=[];p=um|uk
 while p:
  l=p&-p;s=l.bit_length()-1;p^=l
  jp(s,uk>>s&1,um&~l,uk&~l,em,ek,blk,[s],[],out)
 if out:return out
 p=um|uk
 while p:
  l=p&-p;s=l.bit_length()-1;p^=l;k=uk>>s&1
  for d in ds(k,blk):
   t=S[s][d]
   if t>=0 and not(um|uk|em|ek)>>t&1:
    out.append(((s,t),(),1 if not k and((blk and t>=28)or(not blk and t<4)) else 0))
 return out
def ap(m,um,uk,em,ek,blk):
 p,c,r=m;f=p[0];t=p[-1];k=uk>>f&1
 um&=~(1<<f);uk&=~(1<<f)
 for s in c:em&=~(1<<s);ek&=~(1<<s)
 if r or k:uk|=1<<t
 else:um|=1<<t
 return em,ek,um,uk,not blk
def sm(x,T):
 p=0
 while x:
  l=x&-x;p+=T[l.bit_length()-1];x^=l
 return p
def ev(um,uk,em,ek,blk):
 m=100*(um.bit_count()-em.bit_count())+300*(uk.bit_count()-ek.bit_count())
 p=sm(um,PM if blk else PW)+sm(uk,PK)-sm(em,PW if blk else PM)-sm(ek,PK)
 t=(um|uk|em|ek).bit_count();s=m+p
 if t<24:s+=m*(24-t)//16
 return s
def sr(um,uk,em,ek,blk,q,d,a,b,pl):
 ND[0]+=1
 if ND[0]>BD:raise E
 if q>=40:return 0
 kk=(um,uk,em,ek,blk,q);e=TT.get(kk);bm=None
 if e:
  if e[0]>=d:
   s,f=e[1],e[2]
   if f==0:return s
   if f==1 and s>=b:return s
   if f==2 and s<=a:return s
  bm=e[3]
 ms=gn(um,uk,em,ek,blk)
 if not ms:return -9999+pl
 cp=[m for m in ms if m[1]]
 if d<=0:
  if not cp:return ev(um,uk,em,ek,blk)
  ms=cp
 ao=a;bs=N;bt=ms[0]
 ms.sort(key=lambda m:(m==bm,len(m[1]),m[2],HH.get(m[0][-1],0)),reverse=True)
 for m in ms:
  nu,nk,ne,nf,nb=ap(m,um,uk,em,ek,blk)
  s=-sr(nu,nk,ne,nf,nb,0 if m[1] else q+1,d-1,-b,-a,pl+1)
  if s>bs:bs=s;bt=m
  if s>a:a=s
  if a>=b:
   if not m[1]:HH[m[0][-1]]=HH.get(m[0][-1],0)+d*d
   break
 TT[kk]=(d,bs,(bs>=b)+(bs<=ao)*2,bt)
 return bs
def tx(m):return ''.join(nm(s) for s in m[0])
def th(um,uk,em,ek,blk,q,lg):
 ms=gn(um,uk,em,ek,blk)
 dt={tx(m):m for m in ms}
 cd=[dt[t] for t in lg if t in dt]
 if not cd:cd=ms
 if len(cd)==1:return tx(cd[0])
 ND[0]=0;best=cd[0]
 cd.sort(key=lambda m:(len(m[1]),m[2],HH.get(m[0][-1],0)),reverse=True)
 for dp in range(1,33):
  try:
   a=N;bs=N;bt=best
   for m in cd:
    nu,nk,ne,nf,nb=ap(m,um,uk,em,ek,blk)
    s=-sr(nu,nk,ne,nf,nb,0 if m[1] else q+1,dp-1,N,-a,1)
    if s>bs:bs=s;bt=m
    if s>a:a=s
   best=bt;cd.remove(best);cd.insert(0,best)
  except E:break
 return tx(best)
def ps(t):
 w=t.split();s=w[0];b=w[1]=='b';a=[0]*4
 for i,c in enumerate(s):
  if c!='.':a['bBwW'.index(c)]|=1<<i
 q=int(w[2])
 return(a[0],a[1],a[2],a[3],1,q)if b else(a[2],a[3],a[0],a[1],0,q)
g=q('/game',{})
while g['status']!='done':
 while g['status']=='your_move':
  mv=th(*ps(g['position']),g['legal_moves'])
  try:g=q('/move',{'game':g['game'],'move':mv})
  except:g=q('/move',{'game':g['game'],'move':g['legal_moves'][0]})
 g=q('/game',{})
