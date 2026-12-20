"""Referee calculation. Start with disk.export(). Work mod z^3 at constant K=A;
set x=i*n*(s*z+S*z^2) and impose background I2 before solving.
Keep s symbolic in the initial expansion, replace s by s-i*r for oblique.
"""
import disk
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations
from math import lcm
import time,sys
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpz_mpoly_ctx, fmpz_poly

t0=time.monotonic()
def note(*msg):print(f'{time.monotonic()-t0:.2f}s',*msg,flush=True)
params=[p for p in disk.profiles if p!='I2']+['R','T']
names='z j n h v s U S B'.split()+params
C=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,C.gens()))
z,j,n,h,v,s,U,S,B=C.gens()[:9]
o=C.constant(1)
def red(f):return f%(z**3)%(j**2+1)%(n*h-1)
def rat(a):
    f=Fr(a)
    return o*f.numerator/f.denominator
def waves(rows,a):
    A=rat(a); I=rat(1/a)
    K=A+z+U*z*z
    Ki=I-I**2*z+(I**3-I**2*U)*z*z
    X=s*z+S*z*z
    def D(f):return red(j*n*z*f.derivative('z'))
    p=red(j*n*X+D(K)*Ki/2)
    Y=red(n*(Ki-K*(1+z*X.derivative('z')-X**2))/2)
    vals={**g,'nu':n,'ni':h,'I2':n*(A+I)/2,'x':j*n*X}
    for l,F in [('P',p),('T',Y)]:
        for i in range(10):
            vals[l+str(i)]=F
            F=D(F)
    for l,b,y in [('a','b',j*n*v*z),('a3','b3',(g['R']+j*g['T'])*z),('c','d',B*z*z)]:
        vals[l]=y
        vals[b]=red(-j*y)
    vals['c3']=vals['d3']=0*o
    # Group powers of K, all k powers here are even. Only terms of order <3 can enter.
    grouped={}
    for tag,F in rows.items():
        out=0*o
        for mon,c in F.to_dict().items():
            eu,ev,k,ki=mon[:4]
            assert not (eu or ev or (k-ki)%2)
            d=(k-ki)//2
            if d not in grouped:grouped[d]=red((K if d>=0 else Ki)**abs(d))
            term=grouped[d]*c
            for t,m in reversed(list(zip(disk.names[4:],mon[4:]))):
                if m:
                    term=red(term*vals[t]**m)
                    if not term:break
            out+=term
        yield tag,red(out)

def unit(f):
    if len(f)!=1:return None
    (mon,c),=f.to_dict().items()
    if sum(mon)!=mon[2]+mon[3]:return None
    return h**mon[2]*n**mon[3]/c
def solve(linear,second,allowed):
    # Only rational multiples of n^t are invertible. No v^-1.
    while True:
        linear={t:f for t,f in linear.items() if f}
        choice=None
        for lab in sorted(linear,key=lambda t:len(linear[t])):
            f=linear[lab]
            for t,e in zip(names,f.degrees()):
                if e!=1 or t not in allowed:continue
                inv=unit(f.derivative(t))
                if inv is not None:
                    choice=(lab,t,red(-inv*f.subs({t:0})))
                    break
            if choice:break
        if not choice:break
        lab,t,w=choice
        subst=[w if a==t else g[a] for a in names]
        assert not red(linear[lab].compose(*subst))
        for group in [linear,second]:
            for key,poly in group.items():
                group[key]=red(poly.compose(*subst))
        allowed.remove(t)
    return linear,second,allowed

def coeff(f,t,k):
    for i in range(1,k+1):f=f.derivative(t)/i
    return f.subs({t:0})
def equations(w,r0,s0):
    img=[rat(s0)-j*rat(r0) if t=='s' else g[t] for t in names]
    linear={};second={}
    for tag,f in w.items():
        f=red(f.compose(*img))
        for a,b in [(0,0),(1,0),(1,1)]:
            p=coeff(coeff(f,'z',a),'j',b)
            if p:linear[tag+str(a)+str(b)]=p
        assert not coeff(coeff(f,'z',0),'j',1)
        second[tag]=coeff(f,'z',2)
    allow=set(params)-{'pp'}
    if r0==0 and s0==-1:allow=allow-{'b11','b02'}|{'pp'}
    return solve(linear,second,allow)

def minors(second):
    mat={}
    for row,f in second.items():
        base=f.subs({'U':0,'S':0,'B':0})
        tup=[f.derivative(t) for t in ('U','S','B')]+[base]
        assert f==sum(x*y for x,y in zip(tup,[U,S,B,o]))
        mat[row]=tup
    assert mat['C32'][2]==j/2
    # 4 by 4, including C32. Expansion along first row.
    def det(m):
        if len(m)==1:return m[0][0]
        return red(sum((-1)**i*x*det([r[:i]+r[i+1:] for r in m[1:]]) for i,x in enumerate(m[0]) if x))
    return [det([mat[t] for t in ('C32',)+tr]) for tr in combinations(('Q2','Q3','C43','C42','Q4'),3)]

def single(f):
    re,im=f.subs({'j':0}),f.derivative("j")
    assert bool(re)^bool(im)
    return re+im

def integer(f,par='pp'):
    # discard powers of n; n is nonzero
    ctx=fmpz_mpoly_ctx.get(['n','v',par])
    vals=f.to_dict()
    assert vals
    den=lcm(*(int(a.q) for a in vals.values()))
    q=names.index(par)
    shift=min(m[2]-m[3] for m in vals)
    d={}
    for m,c in vals.items():
        assert sum(m)==m[2]+m[3]+m[4]+m[q]
        d[(m[2]-m[3]-shift,m[4],m[q])]=int(c*den)
    return ctx.from_dict(d)
def uni(f):
    assert f and not any(f.degrees()[1:])
    a=[0]*(f.degrees()[0]+1)
    for m,c in f.to_dict().items():a[m[0]]=int(c)
    return fmpz_poly(a)
def strip(f):
    i=0
    assert f
    while not f[i]: i+=1
    return f//(fmpz_poly([0,1])**i)
def factors(f):return [(str(a) if a.degree()<6 else a.degree(),b) for a,b in strip(f).factor()[1]]
def gcd(seq):return reduce(lambda a,b:a.gcd(b),seq)
def stage(lab,L,H,par="pp"):
    R=[f.resultant(L,par) for f in H[:4]]
    pair=[uni(R[i].resultant(R[k],'v')) for i,k in combinations(range(3),2)]
    g1=gcd(pair)
    g2=g1.gcd(uni(R[0].resultant(R[3],'v')))
    note(lab,'stage 1',factors(g1),'stage 2',factors(g2))
    if strip(g2).degree()>0:
        T=[f.resultant(L,'v') for f in H[:4]]
        for k in range(1,4):
            g2=g2.gcd(uni(T[0].resultant(T[k],par)))
        note(lab,'both elimination orders',factors(g2))
    assert strip(g2).degree()==0

def exceptional(lin,sec):
    label="A=1 s=-1"
    M=lin['Q311']//g['b11']
    E=lin['C4310']//g['b11']
    L=lin['C3200']
    ms=minors(sec)
    # b11 zero
    stage(label+' b11=0',integer(L.subs({'b11':0}),'b02'),
          [integer(single(f.subs({'b11':0})),'b02') for f in ms],'b02')
    # b11 nonzero. Eliminate b02 using M and b11^2 using L. Keep
    # coefficient of each phase separately as required for real inputs.
    subs=red(-unit(M.derivative('b02'))*M.subs({'b02':0}))
    def replace(f):
        return red(f.compose(*(subs if t=='b02' else g[t] for t in names)))
    assert not replace(M)
    L=replace(L)
    square=red(-unit(coeff(L,'b11',2))*L.subs({'b11':0}))
    def even(f):
        return red(sum(coeff(f,'b11',k)*g['b11']**(k%2)*square**(k//2)
                       for k in range(f.degrees()[names.index('b11')]+1)))
    assert not even(L)
    note(label,'b02 =',subs,'square =',square,'E =',even(replace(E)))
    curve=integer(even(replace(E)))
    results=[]
    for f in ms[:3]:
        F=even(replace(f))
        for p in (F.subs({'j':0}),F.derivative('j')):
            ev,odd=p.subs({'b11':0}),p.derivative('b11')
            if p:results.append(uni(integer(ev if not odd else red(ev**2-square*odd**2)).resultant(curve,'v')))
    G=gcd(results)
    note(label,'b11 nonzero, real split, factors',factors(G))
    assert strip(G).degree()==0
    # Even the complex second harmonic with no real split on the minors
    # requires the norm from b11 and then j to vanish.
    norms=[]
    for f in ms[:4]:
        F=even(replace(f))
        ev,odd=F.subs({'b11':0}),F.derivative('b11')
        N=red(ev**2-square*odd**2)
        norms.append(uni(integer(red(N.subs({'j':0})**2+N.derivative('j')**2)).resultant(curve,'v')))
    note(label,'b11 nonzero, norm factors',factors(gcd(norms)))
    assert strip(gcd(norms)).degree()==0

def oblique(lin):
    # y=pp/n^2, N=n^2. Remove only powers of n.
    N,y,w,i=sp.symbols("N y w i")
    pol=[]
    for f in lin.values():
        u=integer(f).to_dict()
        d=min(a+2*c for a,b,c in u)
        assert all((a+2*c-d)%2==0 for a,b,c in u)
        pol.append(sum(int(r)*N**((a+2*c-d)//2)*w**b*y**c for (a,b,c),r in u.items()))
    basis=sp.groebner(pol+[N*i-1],i,y,w,N,order='grevlex',domain=sp.QQ)
    note('oblique', 'gcd',sp.gcd_list(pol),'zero dimensional',basis.is_zero_dimensional,'unit',basis.contains(sp.Integer(1)))
    assert basis.is_zero_dimensional or basis.contains(sp.Integer(1))

def test(w,a,r0,s0):
    lab=f'A={a} r={r0} s={s0}'
    lin,sec,left=equations(w,r0,s0)
    assert not left
    if r0 or len(lin)!=1 or (a==1 and s0 in (0,1,-1,-2)):
        note(lab,'residuals',lin)
    if r0:
        assert len(lin)==3
        return oblique(lin)
    if a==1 and s0==-1:return exceptional(lin,sec)
    assert len(lin)==1
    L=integer(next(iter(lin.values())))
    H=[integer(single(f)) for f in minors(sec)]
    stage(lab,L,H)
    if a!=1:
        vals=[uni(f.subs({'v':0}).resultant(L.subs({'v':0}),'pp')) for f in H]
        assert strip(gcd(vals)).degree()==0
        note(lab,'v=0 separately OK')

def sweep():
    rows=disk.export()
    note("exported")
    w=dict(waves(rows,Fr(1)))
    note('expanded')
    special=[0,1,-2,-1]
    both='1/10 1/4 1/3 1/2 2/3 3/4 4/5 9/10 11/10 6/5 3/2 5/2 3 4 5 10'.split()
    samples=[sign*Fr(q) for q in both for sign in (1,-1)]+[Fr(1,5),2,6,8,20]
    assert len(set(special+samples))==41
    for s0 in special:test(w,1,0,s0)
    for r0,s0 in [(Fr(1,2),Fr(1,3)),(1,0),(-Fr(1,3),2)]:test(w,1,r0,s0)
    for s0 in samples:test(w,1,0,s0)
    for a,ss in [(Fr(4),[0,1,Fr(1,2)]),(Fr(1,4),[0,1]),(Fr(9,4),[0])]:
        group=dict(waves(rows,a))
        for s0 in ss:test(group,a,0,s0)
    note('PASS all waves')
if __name__=='__main__':sweep()
