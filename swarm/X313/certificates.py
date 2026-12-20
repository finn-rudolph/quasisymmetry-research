"""Short last polynomial certificates. No resultant or root isolation.
Run in the repository root with SW_MEM_GB=2 PYTHONDONTWRITEBYTECODE=1
swarm/sw run X313 -u swarm/X313/certificates.py
"""
from projection import Project, Regular, io, redirect_stdout, traceback
from eliminate import equations, reduce_by, R, v, u
import sympy as sp
from itertools import product
from flint import nmod_mat, fmpz_mat, fmpq
import math
import json
import sys
import hashlib


def project(p):
    p.forward(4)
    t=Project(p)
    t.sources(False)
    t.shapes(False)
    return t.contract()


def lower(a):
    p=Regular(a)
    for k in p.source:
        if k.startswith('g') or k in ('I6','j4','a2','b2','a4','b4'):
            p.source[k]=p.O
    with redirect_stdout(io.StringIO()):
        p.complete3()
        p.complete4()
    return p


def full():
    p=lower(1)
    p.top=project(p)['L']
    for i in range(2):
        out=[]
        for h in equations(p,i):
            out.append(reduce_by(h,out))
        yield [sp.Poly(r,R,v,u) for r in out]


A,r,o=sp.symbols('A r o')


def bivar(p,fs,ratio,N,S):
    ans=[]
    for f in fs:
        d=0
        for powers,c in f.to_dict().items():
            m=sp.Rational(int(c.p),int(c.q))
            for k,e in zip(p.names,powers):
                if e:
                    m*=dict(A=A,Ai=1/A,om=o,omi=1/o,I2=o*(r+(ratio-1)*A))[k]**e
            d+=m
        # omega^2=N/S is forced. Divide out A and omega units, clear S.
        terms=sp.expand(d).as_ordered_terms()
        a,b=[min(int(t.as_powers_dict()[x]) for t in terms) for x in (A,o)]
        d=sp.Poly(sp.expand(d/A**a/o**b),o)
        assert all(i%2==0 for (i,),_ in d.terms())
        d=sum(c*N**(i//2)*S**((d.degree()-i)//2) for (i,),c in d.terms())
        k=sp.Poly(d,A,r,domain=sp.QQ)
        assert k
        for g in [A,A-1,A+1,S]:
            h=sp.Poly(g,A,r,domain=sp.QQ)
            while k.rem(h).is_zero:
                k=k.exquo(h)
        ans.append(k.primitive()[1])
    return ans


def half():
    p=lower(2)
    B=project(p)['B']
    om,a,I=p.om,p.A,p.I
    assert not p.reduce(B+2*om**3*(a*((I-a*om)**2+13*om**2)-10*(I-a*om)*om-2)/3)
    q=p.ku(p.data['Q4'],-1)
    c=p.ku(p.data['C42'],0)
    assert p.d(q,'V')==-8*om/5 and p.d(c,'V')==-16*a/15
    fs=[p.ku(p.data['Q3'],0),3*om*c-2*a*q,p.source['j2']*p.cut(q,'V')]
    return bivar(p,fs,2,2,A*(r*r+13)-10*r)


class Third(Regular):
    """X158 C. Turn off shear and add just the cubic before order four."""
    def __init__(self):
        super().__init__(1)
        self.n=4*self.om/3
        self.ni=3*self.g['omi']/4
        self.m=self.n-self.om
        self.alpha=self.I-self.A*self.m
        for name in 'j2 j4 U V a2 b2 a4 b4'.split():
            self.source[name]=self.O

    def prepare(self):
        super().prepare()
        U,V=self.g['U'],self.g['V']
        u,v=self.u,self.v
        for _ in range(2):
            U,V=self.reduce(U*(self.K-self.A)+V*self.B),self.reduce(V*(self.K-self.A)-U*self.B)
        wave=U*(u**3-3*u*v**2)+V*(3*u**2*v-v**3)
        assert not self.reduce(self.D(wave)+self.n*self.R(wave))
        self.Sb[3]+=wave


def third():
    p=Third()
    with redirect_stdout(io.StringIO()):
        p.prepare()
        p.step(2)
        p.step(3)
        for key in [('Q2',0,1,'b11'),('C32',0,1,'c21'),('Q2',1,0,'b02'),('C32',1,0,'b20'),
                    ('Q3',1,0,'c12'),('Q2',0,0,'pp'),('C32',0,0,'I4'),('Q3',0,0,'c30')]:
            p.pivot(*key)
        p.update()
        p.step(4)
        p.source.update(U=p.g['U'],V=p.g['V'])
        for key in [('C43',2,0,'U'),('C42',2,0,'V'),('C43',0,0,'e13'),('C42',0,1,'e31'),
                    ('C43',0,1,'e04'),('C42',0,0,'pp2'),('C42',1,0,'e22'),('Q4',1,0,'e40')]:
            p.pivot(*key)
    assert not p.source['U'] and p.source['V']==4*p.om**3/243
    g=p.I-p.om*p.A/3
    assert not p.reduce(p.ku(p.data['Q2'],-1)-16*p.om**2*
        (9*p.A*g**2+p.A*p.om**2-18*g*p.om-fmpq(27,4))/243)
    fs=[p.ku(p.data['Q3'],-1),p.ku(p.data['Q4'],-1),p.ku(p.data['Q4'],0)]
    return bivar(p,fs,sp.Rational(4,3),sp.Rational(27,4),9*A*r*r+A-18*r)


def mults(bounds):
    return product(*(range(1+x) for x in bounds))


def linear(fs,d):
    M={m:i for i,m in enumerate(mults(d))}
    A=[]
    which=[]
    for i,f in enumerate(fs):
        terms=[(t,int(c)) for t,c in f.terms()]
        for n in mults([s-t for s,t in zip(d,f.degree_list())]):
            row=[0]*len(M)
            for t,c in terms:
                row[M[tuple(a+b for a,b in zip(n,t))]]=c
            A.append(row)
            which.append((i,n))
    return M,A,which


def pivots(matrix):
    echelon,r=matrix.rref()
    return [next(i for i,c in enumerate(row) if c) for row in echelon.tolist()[:r]]


def solve(fs,d,rhs):
    M,rows,which=linear(fs,d)
    vec=[0]*len(M)
    for m,c in sp.Poly(rhs,*fs[0].gens).terms():
        vec[M[m]]=int(c)
    # Ordering chooses smaller products first. The modular calculation
    # only suggests the square system and is never used for proof.
    order=sorted(range(len(rows)),key=lambda i:(len(fs[which[i][0]].terms()),
                                               sum(which[i][1]),which[i][1]))
    B=nmod_mat([rows[i] for i in order],65521)
    idx=[order[i] for i in pivots(B.transpose())]
    cols=pivots(B)
    mat=fmpz_mat([[rows[i][j] for i in idx] for j in cols])
    x=mat.solve(fmpz_mat([[vec[j]] for j in cols]))
    coeffs=[x[i,0] for i in range(len(idx))]
    den=math.lcm(*(int(y.q) for y in coeffs))
    hs=[{} for _ in fs]
    for i,y in zip(idx,coeffs):
        if y:
            j,m=which[i]
            hs[j][m]=int(y.p)*(den//int(y.q))
    return hs,den,len(idx)


def verify(fs,hs,den,rhs):
    assert den>0 and len(fs)==len(hs)
    # Exact integer convolution, in all monomials, including those
    # outside the box used by the search.
    res={}
    for f,h in zip(fs,hs):
        for i,c in f.terms():
            assert int(c)==c
            for j,b in h.items():
                m=tuple(a+t for a,t in zip(i,j))
                res[m]=res.get(m,0)+int(c)*b
    assert {m:y for m,y in res.items() if y}==sp.Poly(den*rhs,*fs[0].gens).as_dict()
    count=sum(len(f.terms())*len(h) for f,h in zip(fs,hs))
    print("  multiplier lengths",*(len(h) for h in hs),"products",count,
          "output slots",len(res),"max bits",max(den.bit_length(),
          max(abs(z).bit_length() for h in hs for z in h.values())))


def main():
    tasks=[(f'full-{i}',fs,(4,9,6),sp.Integer(1)) for i,fs in enumerate(full())]
    tasks.extend([
        ('half',half(),(9,13),A**2*(A**2-1)**2*(36*A**2+25)),
        ('third',third(),(13,10),A**7*(A**2-1)**2)])
    result={}
    for name,fs,d,rhs in tasks:
        print(name,fs[0].gens,'degrees',*(f.degree_list() for f in fs),'terms',*(len(f.terms()) for f in fs))
        print("  box",d,"target",rhs)
        hs,den,size=solve(fs,d,rhs)
        print("  selected matrix",size)
        verify(fs,hs,den,rhs)
        def pack(h):
            return [[*m,int(c)] for m,c in sorted(h.items())]
        result[name]=dict(variables=list(map(str,fs[0].gens)),inputs=[pack(f.as_dict()) for f in fs],
                          multipliers=[pack(h) for h in hs],
                          target=pack(sp.Poly(den*rhs,*fs[0].gens).as_dict()))
    raw=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
    print("JSON bytes",len(raw),"sha256",hashlib.sha256(raw).hexdigest())
    if sys.argv[1:]==['--json']:
        sys.__stdout__.buffer.write(raw)
    print("PASS. Four exact polynomial identities verified over Z.")

if __name__=='__main__':
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        with redirect_stdout(sys.stderr if sys.argv[1:]==['--json'] else sys.stdout):
            main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

