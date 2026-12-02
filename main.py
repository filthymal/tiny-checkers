import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode())
 try:
  with R.urlopen(q) as x:return json.load(x)
 except Exception:return{"status":"error"}
def DS(p):return(0,1,2,3)if abs(p)==2 else((2,3)if p>0 else(0,1))
NM,NB,MR=[],[],[]
for i in range(32):
 r,k=divmod(i,4);f=k*2+(r&1);NM.append("abcdefgh"[f]+str(r+1));MR.append((7-r)*4+k)
 NB.append([rr*4+ff//2 if 0<=rr<8 and 0<=ff<8 else -1 for rr,ff in((r-1,f-1),(r-1,f+1),(r+1,f-1),(r+1,f+1))])
PM,PK=[],[]
for i in range(32):
 r,k=divmod(i,4);f=k*2+(r&1);c=2<=f<=5;cc=c and 2<=r<=5
 PM.append((0,3,6,10,15,22,34,0)[r]+5*cc-4*(f in(0,7) and r<6)+6*(r==0 and 0<k<3))
 PK.append(10 if cc else 3 if c or 2<=r<=5 else -4)
def jmp(b,i,p,path,out,cv):
 ds=DS(p);fd=False
 for d in ds:
  m=NB[i][d];l=NB[m][d]if m>=0 else-1
  if l<0:continue
  q=b[m]
  if q==0 or(q>0)==(p>0)or b[l]!=0:continue
  fd=True;nb=b[:];nb[i]=0;nb[m]=0
  cr=abs(p)<2 and(l//4==7 if p>0 else l//4==0)
  nb[l]=(2 if p>0 else-2)if cr else p;v=cv+(3 if abs(q)==2 else 1)
  if cr:out.append((nb,path+[l],v))
  else:jmp(nb,l,p,path+[l],out,v)
 if not fd and len(path)>1:out.append((b,path,cv))
def mvs(b,s):
 cp,qu=[],[]
 for i in range(32):
  p=b[i]
  if p==0 or(p>0)!=(s>0):continue
  jmp(b,i,p,[i],cp,0)
  for d in DS(p):
   t=NB[i][d]
   if t>=0 and b[t]==0:
    nb=b[:];nb[i]=0
    nb[t]=(2 if p>0 else-2)if abs(p)<2 and(t//4==7 if p>0 else t//4==0)else p
    qu.append((nb,[i,t],0))
 return(cp,True)if cp else(qu,False)
def ev(b):
 s=mat=tot=mob=0
 for i in range(32):
  p=b[i]
  if not p:continue
  tot+=1;sg=1 if p>0 else-1;ix=i if p>0 else MR[i]
  vv=(100+PM[ix])if abs(p)<2 else(290+PK[ix]);s+=sg*vv;mat+=sg*(100 if abs(p)<2 else 290)
  for d in DS(p):
   t=NB[i][d]
   if t>=0 and b[t]==0:mob+=1 if p>0 else-1
 s+=4*mob
 if tot<=12:s+=mat*(12-tot)//12
 return s
TT,KL,HS={},{},{};nd=[0];CP=[0]
class Stop(Exception):pass
def qs(b,s,a,be,nc,pl):
 nd[0]+=1
 if nd[0]>CP[0]:raise Stop
 if nc>=40:return 0
 ms,cap=mvs(b,s)
 if not ms:return-100000+pl
 if not cap or pl>=24:return s*ev(b)
 ms.sort(key=lambda m:-m[2]);bt=-10**9
 for nb,pa,cv in ms:
  v=-qs(nb,-s,-be,-a,0,pl+1)
  if v>bt:bt=v
  if bt>a:a=bt
  if a>=be:break
 return bt
def sr(b,s,dp,a,be,nc,pl):
 nd[0]+=1
 if nd[0]>CP[0]:raise Stop
 if nc>=40:return 0
 if dp<=0:return qs(b,s,a,be,nc,pl)
 key=(tuple(b),s,nc if nc<20 else 20);hit=TT.get(key);tm=None
 if hit:
  hd,hv,hf,tm=hit
  if hd>=dp:
   if hf==0:return hv
   if hf==1:a=max(a,hv)
   else:be=min(be,hv)
   if a>=be:return hv
 ms,_=mvs(b,s)
 if not ms:return-100000+pl
 kil=KL.get(pl,())
 def ok(m):return-10**6 if m[1]==tm else-1000*m[2]if m[2]else-500 if tuple(m[1])in kil else-HS.get((s,m[1][0],m[1][-1]),0)
 ms.sort(key=ok);a0=a;bt=-10**9;bmp=None
 for nb,pa,cv in ms:
  v=-sr(nb,-s,dp-1,-be,-a,0 if cv else nc+1,pl+1)
  if v>bt:bt=v;bmp=pa
  if bt>a:a=bt
  if a>=be:
   if not cv:
    t=tuple(pa);KL[pl]=[t]+[x for x in kil if x!=t][:1]
    hk=(s,pa[0],pa[-1]);HS[hk]=HS.get(hk,0)+dp*dp
   break
 TT[key]=(dp,bt,2 if bt<=a0 else 1 if bt>=be else 0,bmp)
 return bt
def choose(pos,legal,ply):
 f=pos.split();b=[{"b":1,"B":2,"w":-1,"W":-2}.get(c,0)for c in f[0]]
 s=1 if f[1]=="b" else-1;nc=int(f[2]);ms,_=mvs(b,s)
 if not ms:return legal[0]if legal else None
 st=["".join(NM[i]for i in pa)for _,pa,_ in ms]
 if len(ms)==1:return st[0]
 if len(TT)>4e5:TT.clear()
 bg=(20000,12000,7000)[(ply>=120)+(ply>=220)];CP[0]=nd[0]+bg
 od=sorted(range(len(ms)),key=st.__getitem__);bst=od[0];dp=2
 while dp<=40:
  try:
   a=-10**9;cur=bst
   for k in od:
    nb,pa,cv=ms[k]
    v=-sr(nb,-s,dp-1,-10**9,-a,0 if cv else nc+1,1)
    if v>a:a=v;cur=k
   bst=cur;od=[bst]+[j for j in od if j!=bst]
  except Stop:break
  if nd[0]>CP[0]-bg*0.45:break
  dp+=1
 return st[bst]
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  L=g["legal_moves"];mv=choose(g["position"],L,g.get("plies",0))
  if mv not in L:mv=L[0]
  bd={"game":g["game"],"move":mv};g2=post("/move",bd)
  if g2.get("status")=="error":bd["move"]=L[0];g2=post("/move",bd)
  g=g2