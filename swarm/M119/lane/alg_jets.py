"""Generate a Singular computation in homogeneous harmonic Cauchy coordinates."""
from argparse import ArgumentParser
from functools import cache
from fractions import Fraction
from math import factorial
from itertools import product

p=ArgumentParser()
p.add_argument('stage',type=int)
p.add_argument('--h',default='h')
p.add_argument('--g',default='g')
p.add_argument('--s',default='s')
p.add_argument('--char',default='0')
p.add_argument('--gb',action='store_true')
p.add_argument('--details',action='store_true')
p.add_argument('--manual',action='store_true')
p.add_argument('--save-remainders')
p.add_argument('--raw-residuals', help='write the stage equations before eliminating lower Cauchy modes')
p.add_argument('--order',default='lp')
p.add_argument('--check',action='store_true')
p.add_argument('--axis-sheet',action='store_true',help='also impose H(x,0,0)=0 through the available order')
p.add_argument('--stage-eight', choices=('regular', 'zero-h', 'resonant'))
args=p.parse_args()
M=args.stage
h,g,s=args.h,args.g,args.s
var=lambda k,j:f'a{k}k{j}'
# The optional stage-eight runs retain only the six solved-for Cauchy modes.
active = None
tau = False
if args.stage_eight:
    if M != 8:
        p.error('--stage-eight requires stage 8')
    args.gb = args.manual = True
    g, h, s = 'g', 'h', 's'
    if args.stage_eight == 'zero-h':
        h, tau = '0', True
        active = {(5,2),(4,1),(6,2),(5,0),(5,1),(7,2)}
    elif args.stage_eight == 'resonant':
        s = '(-2*h)'
        active = {(5,1),(5,2),(5,0),(6,1),(6,2),(6,0)}
    else:
        active = {(5,1),(5,2),(6,2),(6,1),(5,0),(7,2)}
def cauchy_mode(k, j):
    if tau and (k,j)==(3,1):
        return 'tau'
    return var(k,j) if active is None or (k,j) in active else '0'
variables=','.join(var(k,j) for k in reversed(range(3,M+1)) for j in range(2 if k==3 else 3) if active is None or (k,j) in active)
parameters=[v for v in (h,g,s) if v in ('h','g','s')]
if tau: parameters.append('tau')
char=f'({args.char},{",".join(parameters)})' if parameters else args.char
if args.raw_residuals:
    if (h,g,s)!=('h','g','s') or args.gb or args.axis_sheet:
        p.error('--raw-residuals requires unrestricted symbolic parameters without --gb')
    print(f'ring r=0,({variables},iiG,h,g,s),lp;short=0;ideal K=std(ideal(g*iiG-1));ideal E;')
    inverse_g='iiG'
else:
    print(f'ring r={char},({variables}),{args.order};')
    print('option(redSB); option(redTail); short=0; ideal K=0; ideal E=0;')
    inverse_g=str(1/Fraction(g)) if g!='g' else '1/g'
if args.manual:
    block="""
proc advance(ideal old,ideal extra)
{
  int i,change;
  poly f,l;
  ideal Q;
  attrib(old,"isSB",1);
  while(1)
  {
    Q=0; change=0;
    for(i=1;i<=size(extra);i++)
    {
      f=reduce(extra[i],old);
      if(f!=0){
      l=lead(f);
      if(deg(l)<=1)
      {
        if(deg(l)==0){return(ideal(1));}
        old=old+ideal(f/leadcoef(f)); attrib(old,"isSB",1);
        change=1;
      }
      else {Q=Q+ideal(f);}
      }
    }
    if(size(Q)==0){return(old);}
    if(change==0){print("nonlinear remainders");print(lead(Q)); return(std(old+Q));}
    extra=Q;
  }
}
"""
    if args.stage_eight or args.axis_sheet:
        block=block.replace('old=old+ideal', 'print(lead(f)); old=old+ideal')
    if args.save_remainders:
        block=block.replace('return(std(old+Q));', f'write("{args.save_remainders}",string(Q)); return(old);')
    print(block)
def summ(*v):
    out=[i for i in v if i!='0']
    return '+'.join(f'({i})' for i in out) if out else '0'
def mult(*v):
    if '0' in v: return '0'
    out=[str(x) for x in v if str(x)!='1']
    return '*'.join('('+i+')' for i in out) if out else '1'
def neg(v):return mult('-1',v)
def minus(a,b):return summ(a,neg(b))
allnames=set()
def ass(n,v):
    if v=='0' and n not in allnames:return '0'
    print(f'{"poly " if n not in allnames else ""}{n}=reduce({v},K);')
    allnames.add(n)
    return n
class Series(dict):
    def __init__(self,name):super().__init__();self.name=name
    def __missing__(self,idx):return '0'
    def put(self,idx,val):
        name=self.name+'x'.join(str(i) for i in idx)
        self[idx]=ass(name,val)
@cache
def ids(d):
    return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)] if d>=0 else []
@cache
def split(idx):
    return [(v,tuple(i-j for i,j in zip(idx,v))) for v in product(*[range(i+1) for i in idx])]
def der(A,v,i):
    b=list(v);b[i]+=1
    return mult(str(b[i]),A[tuple(b)])
def dotcoef(A,B,v,lima=-1,limb=-1):
    return summ(*(mult(f[i],g[j]) for i,j in split(v) if sum(i)!=lima and sum(j)!=limb for f,g in zip(A,B)))
def dotder(A,b,v):
    return summ(*(mult(A[t][i],der(b,j,t)) for i,j in split(v) for t in range(3)))
q=Series("q"); B=[Series("B"+str(i)+'k') for i in range(3)]
F=Series("F");f=[Series("f"+str(i)+'k') for i in range(3)]
G=Series("G");gg=[Series("g"+str(i)+'k') for i in range(3)]
U=[Series("u"+str(i)+'k') for i in range(3)]
C=Series("Com");V=Series("Div")
def get(k,seed):
    ep=1-k%2;n=k-ep
    # x-Cauchy expansion
    for j,v in enumerate(seed):
        q.put((ep,j,n-j),v)
    for a in range(ep+2,k+1,2):
        for b in range(k-a+1):
            c=k-a-b
            q.put((a,b,c),mult(str(Fraction(-1,a*(a-1))),summ(mult(str((b+2)*(b+1)),q[a-2,b+2,c]),mult(str((c+2)*(c+1)),q[a-2,b,c+2]))))
    # Each loop computes the newly available homogeneous layer.
    for idx in ids(k-1):
        for t in range(3): B[t].put(idx,der(q,idx,t))
        F.put(idx,dotcoef(B,B,idx))
    for idx in ids(k-2):
        for t in range(3): f[t].put(idx,der(F,idx,t))
        G.put(idx,dotcoef(B,f,idx))
    for idx in ids(k-3):
        for t in range(3): gg[t].put(idx,der(G,idx,t))
        if k==3:
            for t in range(3):U[t].put(idx,'1' if t==1 else '0')
        else:
            # The constant rows of B, grad F, grad G are e_y, 2e_x, -g e_z.
            U[1].put(idx,neg(dotcoef(U,B,idx,lima=k-3)))
            U[0].put(idx,mult('-1/2',dotcoef(U,f,idx,lima=k-3)))
            U[2].put(idx,mult(inverse_g,dotcoef(U,gg,idx,lima=k-3)))
    for idx in ids(k-4):
        if (idx[1]+idx[2])%2==0:continue
        C.put(idx,minus(dotder(U,B[2],idx),dotder(B,U[2],idx)))
        V.put(idx,summ(*(der(U[t],idx,t) for t in range(3))))
get(1,['0','1'])
get(2,[neg(h),'1'])
get(3,[cauchy_mode(3,0),cauchy_mode(3,1),mult('1/4',minus(mult('4',h),g)),'-1/3'])
for k in range(4,M+1):
    ep=1-k%2;n=k-ep
    print(f'"Stage {k}";')
    seed=[cauchy_mode(k,j) if j<3 else '0' for j in range(n+1)]
    # First set all higher y modes to zero, and measure the residuals.
    get(k,seed)
    if k==4:
        res=mult('-1/2',summ(U[2][1,0,0],U[0][0,0,1]))
        seed[3]=ass(f'mode{k}k3',mult(g,'1/6',minus(res,s)))
    else:
        seed[3]=ass(f'mode{k}k3',mult(neg(g),str(Fraction(1,12*(n-3))),V[(ep,0,n-4)]))
        for j in range(4,n+1):
            seed[j]=ass(f'mode{k}k{j}',mult(g,str(Fraction(factorial(j-4),2*factorial(j))),C[ep,j-4,n-j]))
    # The corrected seed cancels the selected C and V rows exactly.
    get(k,seed)
    if k>=5:
        con=[A[idx] for A in (C,V) for idx in ids(k-4) if (idx[1]+idx[2])%2==1 and (A is C or idx[1]==0)]
        if args.axis_sheet:
            con.append(dotcoef(B,gg,(k-3,0,0)))
        print('E='+','.join(con)+'; E=simplify(E,2);')
        print(f'"Stage {k} equations"; size(E);')
        if args.raw_residuals: print(f'write("{args.raw_residuals}",string(E));')
        if args.details: print('print(E);')
        if args.gb:
            print(('K=advance(K,E); attrib(K,"isSB",1);' if args.manual else 'K=std(K+E);')+' "basis"; size(K);')
            if args.details:print('print(K);')
            print('if(K[1]==1){quit;}')
if args.check:
    print('poly cc; string checkPoly="0"; int checkI;')
    for (a,b,c),name in q.items():
        if name=='0':continue
        print(f'cc=reduce({name},K); for(checkI=1;checkI<=nvars(r);checkI++){{cc=subst(cc,var(checkI),checkI%3-1);}} checkPoly=checkPoly+"+("+string(cc)+")*x^{a}*y^{b}*z^{c}";')
    print('ring spatial=0,(x,y,z),dp; execute("poly chi="+checkPoly+";");')
    print('proc lap(poly q) {return(diff(diff(q,x),x)+diff(diff(q,y),y)+diff(diff(q,z),z));};')
    print('proc innergrad(poly p,poly q){return(diff(p,x)*diff(q,x)+diff(p,y)*diff(q,y)+diff(p,z)*diff(q,z));};')
    print('proc vol(poly p,poly q,poly w){return(diff(p,x)*(diff(q,y)*diff(w,z)-diff(q,z)*diff(w,y))+diff(p,y)*(diff(q,z)*diff(w,x)-diff(q,x)*diff(w,z))+diff(p,z)*(diff(q,x)*diff(w,y)-diff(q,y)*diff(w,x)));};')
    print('poly FF=jet(innergrad(chi,chi),'+str(M-1)+');poly GG=jet(innergrad(chi,FF),'+str(M-2)+');poly HH=jet(innergrad(chi,GG),'+str(M-3)+');poly WW=jet(vol(FF,GG,chi),'+str(M-3)+');poly TT=jet(vol(FF,GG,HH),'+str(M-4)+');poly DD=jet(vol(FF,GG,WW),'+str(M-4)+');')
    print('"Direct T,D check";lap(chi);jet(WW,0);jet(diff(chi,y),0);jet(diff(chi,z),0);jet(diff(diff(chi,y),x),0);jet(-diff(diff(chi,z),x),0);poly Nx=diff(FF,y)*diff(GG,z)-diff(FF,z)*diff(GG,y);poly Nz=diff(FF,x)*diff(GG,y)-diff(FF,y)*diff(GG,x);jet(Nx,0);jet(Nz,0);jet(-diff(Nx,z)-diff(Nz,x),0)/(2*jet(WW,0));TT;DD;')
print('quit;')
