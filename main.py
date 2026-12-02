import os,json,urllib.request as u
F=(1<<64)-1
NA=0xfefefefefefefefe;NH=0x7f7f7f7f7f7f7f7f;NB=0xfcfcfcfcfcfcfcfc;NG=0x3f3f3f3f3f3f3f3f
L8=0xff00000000000000
JD=(((7,14,NB),(9,18,NG)),((-7,-14,NG),(-9,-18,NB)),((7,14,NB),(9,18,NG),(-7,-14,NG),(-9,-18,NB)))
SD=(((7,NA),(9,NH)),((-7,NH),(-9,NA)),((7,NA),(9,NH),(-7,NH),(-9,NA)))
TT={};ND=[0];BUD=20000;MT=10000
class E(Exception):pass
def S(p,d):return(p<<d)&F if d>0 else p>>-d
def J(p,k,a,b,c,e,s,t,o,u):
 f=0
 for d,l,m in JD[2 if k else s]:
  if not p&m:continue
  v=(p<<d)&F if d>0 else p>>-d;w=(p<<l)&F if l>0 else p>>-l
  if w==0 or not v&(c|e)or w&(a|b|c|e):continue
  f=1;q=w.bit_length()-1
  if not k and(w&L8 if s==0 else w&255):u.append((t+(q,),o|v,1))
  elif k:J(w,k,a,b^p^w,c&~v,e&~v,s,t+(q,),o|v,u)
  else:J(w,k,a^p^w,b,c&~v,e&~v,s,t+(q,),o|v,u)
 if not f and len(t)>1:u.append((t,o,0))
def K(a,b,c,d,s):
 o=[];x=a|b
 while x:
  l=x&-x;x^=l;J(l,l&b!=0,a,b,c,d,s,(l.bit_length()-1,),0,o)
 return o
def Q(a,b,s,o):
 u=[]
 for x,g in((a,SD[s]),(b,SD[2])):
  while x:
   l=x&-x;x^=l
   for d,m in g:
    if l&m:
     w=S(l,d)
     if w and not w&o:u.append(((l.bit_length()-1,w.bit_length()-1),0,1 if w&(L8 if s==0 else 255)else 0))
 return u
def G(A,B,C,D,s):
 w,x,y,z=(A,B,C,D)if s==0 else(C,D,A,B)
 o=K(w,x,y,z,s)
 return o if o else Q(w,x,s,A|B|C|D)
def H(A,B,C,D,s):
 a,b=(A,B)if s==0 else(C,D);e=~(A|B|C|D)&F
 k=(b&NA)<<7|(b&NH)<<9|(b&NH)>>7|(b&NA)>>9
 m=((a&NA)<<7|(a&NH)<<9)if s==0 else((a&NH)>>7|(a&NA)>>9)
 return((k|m)&e)!=0
def P(A,B,C,D,s,m):
 t,o,c=m;u=1<<t[0];w=1<<t[-1]
 if s==0:
  if A&u:
   A^=u
   if c:B|=w
   else:A|=w
  else:B^=u;B|=w
  C&=~o;D&=~o
 else:
  if C&u:
   C^=u
   if c:D|=w
   else:C|=w
  else:D^=u;D|=w
  A&=~o;B&=~o
 return A,B,C,D
def W(x,k):
 v=0
 while x:
  l=x&-x;x^=l;q=l.bit_length()-1;r=q>>3;f=q&7
  if k<2:
   z=r if k==0 else 7-r
   v+=100+3*z+(6 if z>4 else 0)+(2 if 1<f<6 else 0)+(4 if z==0 else 0)
  else:v+=180+(3 if 1<r<6 and 1<f<6 else 0)
 return v
def V(A,B,C,D,s):
 v=W(A,0)-W(C,1)+W(B,2)-W(D,2)
 n=(A|B|C|D).bit_count()
 if n<11:v=v*(100+(11-n)*5)//100
 return v+3 if s==0 else -v+3
def R(A,B,C,D,s,d,a,b,p):
 ND[0]+=1
 if ND[0]>BUD:raise E
 if d>0:
  k=(A,B,C,D,s);e=TT.get(k)
  if e and e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   elif e[2]==2:b=min(b,e[1])
   if a>=b:return e[1]
 else:e=None
 if d>0:
  ms=G(A,B,C,D,s)
  if not ms:return -MT+p
  if e and e[3] in ms:
   ms.remove(e[3]);ms.insert(0,e[3])
  else:ms.sort(key=lambda m:(-m[2],-m[1].bit_count()))
  a0=a;bv=-MT;bm=ms[0]
  for m in ms:
   v=-R(*P(A,B,C,D,s,m),s^1,d-1,-b,-a,p+1)
   if v>bv:bv=v;bm=m
   if v>a:a=v
   if a>=b:break
  TT[(A,B,C,D,s)]=(d,bv,2 if bv<=a0 else 1 if bv>=b else 0,bm)
  return bv
 v=V(A,B,C,D,s)
 if v>=b:return v
 a=max(a,v)
 ms=K(A,B,C,D,s)if s==0 else K(C,D,A,B,s)
 if not ms:return a if H(A,B,C,D,s) else -MT+p
 for m in ms:
  v=-R(*P(A,B,C,D,s,m),s^1,0,-b,-a,p+1)
  if v>a:a=v
  if a>=b:break
 return a
def T(A,B,C,D,s,ms):
 ND[0]=0;b=ms[0]
 try:
  for d in(6,8,9,10,11,12):
   if b in ms:ms.remove(b);ms.insert(0,b)
   a=-MT-1;g=MT+1;v2=-MT;x=b
   for m in ms:
    v=-R(*P(A,B,C,D,s,m),s^1,d-1,-g,-a,1)
    if v>v2:v2=v;x=m
    if v>a:a=v
   b=x
 except E:pass
 return b
U=os.getenv('MAKEFUN_ENV_URL','')
def O(p,d):
 r=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(r))
def Y(p):
 h,j,_=p.split(' ');a=b=c=d=0
 for i,ch in enumerate(h):
  if ch=='.':continue
  r=i//4;f=2*(i%4)+(r&1);x=1<<(r*8+f)
  if ch=='b':a|=x
  elif ch=='B':b|=x
  elif ch=='w':c|=x
  else:d|=x
 return a,b,c,d,0 if j=='b' else 1
while U:
 g=O('/game',{});t=g.get('status')
 if t=='done':break
 if t!='your_move':continue
 n=g['game'];A,B,C,D,s=Y(g['position'])
 ms=G(A,B,C,D,s)
 if not ms:
  O('/resign',{'game':n});continue
 z=''.join(chr(97+(x&7))+str((x>>3)+1)for x in T(A,B,C,D,s,ms)[0])
 cs=[z]+[x for x in g['legal_moves']if x!=z]
 for x in cs:
  try:O('/move',{'game':n,'move':x});break
  except Exception:pass
 else:O('/resign',{'game':n})
