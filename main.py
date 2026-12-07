import os,json,urllib.request as U
N=[0];B=8000;T={}
def R(i):
 r=i//4;return r,(i%4)*2+(r%2==0)
def I(r,c):return r*4+c//2
def S(i):
 r,c=R(i);return chr(97+c)+str(8-r)
def P(s):return I(8-int(s[1]),ord(s[0])-97)
def M(b,s,i):
 p=b[i]
 if not p or (p>0)!=(s>0):return[]
 o=[]
 # captures via recursion collecting full paths
 def j(bd,pos,pa,ca):
  r,c=R(pos);d=[(-1,-1),(-1,1)] if s>0 else [(1,-1),(1,1)]
  if abs(p)==2:d=[(-1,-1),(-1,1),(1,-1),(1,1)]
  f=0
  for a,e in d:
   m=(r+a,c+e);l=(r+2*a,c+2*e)
   if 0<=l[0]<8 and 0<=l[1]<8:
    q=I(*m);w=I(*l)
    if bd[q] and (bd[q]>0)!=(s>0) and not bd[w]:
     f=1;n=bd[:];n[pos]=0;n[q]=0;n[w]=p
     if (s>0 and l[0]==0)or(s<0 and l[0]==7):n[w]=2*s;o.append((pa+(w,),ca+(q,)))
     else:j(n,w,pa+(w,),ca+(q,))
  if not f and ca:o.append((pa,ca))
 j(b,i,(i,),())
 if o:return o
 r,c=R(i);d=[(-1,-1),(-1,1)] if s>0 else [(1,-1),(1,1)]
 if abs(p)==2:d=[(-1,-1),(-1,1),(1,-1),(1,1)]
 return [((i,I(r+a,c+e)),()) for a,e in d if 0<=r+a<8 and 0<=c+e<8 and not b[I(r+a,c+e)]]
def G(b,s):
 a=[]
 for i in range(32):
  if b[i] and (b[i]>0)==(s>0):a+=M(b,s,i)
 c=[m for m in a if m[1]]
 return c or a
def A(b,m):
 n=b[:];p=n[m[0][0]];n[m[0][0]]=0
 for q in m[1]:n[q]=0
 if abs(p)==1 and ((p>0 and R(m[0][-1])[0]==0)or(p<0 and R(m[0][-1])[0]==7)):p=2*(p>0 or -1)
 n[m[0][-1]]=p;return n
def V(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r,c=R(i);v=100 if abs(p)==1 else 175
   if abs(p)==1:
    v+=((7-r) if p>0 else r)*7+(6 if 2<=c<=5 and 2<=r<=5 else 0)+(8 if (p>0 and r==7)or(p<0 and r==0) else 0)
   elif 2<=c<=5 and 2<=r<=5:v+=5
   t+=v if p>0 else -v
 return t*s
def F(b,s,d,a,e,y):
 N[0]+=1
 if N[0]>B:raise StopIteration
 k=(tuple(b),s,d)
 if k in T:return T[k]
 m=G(b,s)
 if not m:return -10000+y
 if d<=0:
  c=[x for x in m if x[1]]
  if not c:return V(b,s)
  z=-99999
  for x in c:
   v=-F(A(b,x),-s,0,-e,-a,y+1)
   if v>z:z=v
   if z>a:a=z
   if a>=e:break
  return z
 z=-99999;m.sort(key=lambda x:(-len(x[1]),))
 for x in m:
  v=-F(A(b,x),-s,d-1,-e,-a,y+1)
  if v>z:z=v
  if z>a:a=z
  if a>=e:break
 if len(T)<200000:T[k]=z
 return z
def C(b,s,L):
 N[0]=0;T.clear();l=[(tuple(P(x[i:i+2]) for i in range(0,len(x),2)),tuple(I((R(P(x[i:i+2]))[0]+R(P(x[i+2:i+4]))[0])//2,(R(P(x[i:i+2]))[1]+R(P(x[i+2:i+4]))[1])//2) for i in range(0,len(x)-2,2) if abs(R(P(x[i:i+2]))[0]-R(P(x[i+2:i+4]))[0])==2)) for x in L]
 if set(L)!={''.join(S(i) for i in x[0]) for x in G(b,s)}:
  return max(l,key=lambda m:len(m[1])*1000+V(A(b,m),s))
 z=l[0]
 for d in (2,4,6,8,10,12):
  q=None;v=-99999;ok=1
  for m in l:
   try:r=-F(A(b,m),-s,d-1,-99999,99999,1)
   except StopIteration:ok=0;break
   if r>v:v=r;q=m
  if q is not None and ok:z=q
  if not ok or N[0]>=B:break
 return z
def D(g):
 L=g.get('legal_moves') or g.get('moves') or []
 q=g.get('position');b=None
 if isinstance(q,dict):
  for k in ('board','fen','squares','position'):
   if k in q:q=q[k];break
 if isinstance(q,(list,tuple)):q=''.join(map(str,q))
 if isinstance(q,str):
  s=q.strip()
  if len(s)==64:
   b=[0]*32
   for r in range(8):
    for c in range(8):
     if (r+c)%2:b[I(r,c)]={'w':1,'W':2,'b':-1,'B':-2,'r':1,'R':2}.get(s[r*8+c],0)
  elif len(s)==32:b=[{'w':1,'W':2,'b':-1,'B':-2,'r':1,'R':2}.get(ch,0) for ch in s]
 if not b or not L:return ''
 s=1
 for x in L:
  i=P(x[:2])
  if b[i]:s=1 if b[i]>0 else -1;break
 for cand in (b,[b[31-i] for i in range(32)]):
  for sd in (s,-s):
   if set(L)=={''.join(S(i) for i in x[0]) for x in G(cand,sd)}:return ''.join(S(i) for i in C(cand,sd,L)[0])
 return ''.join(S(i) for i in C(b,s,L)[0])
def Q(p,d):
 r=U.Request(os.environ['MAKEFUN_ENV_URL'].rstrip('/')+p,json.dumps(d).encode(),{'content-type':'application/json'});return json.load(U.urlopen(r))
def main():
 while 1:
  g=Q('/game',{})
  if g.get('status') in ('done','finished','over','game_over'):break
  if 'legal_moves' not in g:break
  while 'legal_moves' in g:
   try:m=D(g)
   except Exception:m=g['legal_moves'][0]
   g=Q('/move',{'game':g.get('game'),'move':m})
   if g.get('status') in ('done','finished','over','game_over'):break
if __name__=='__main__':main()
