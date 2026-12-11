"""Affine hull and Farkas arithmetic used by the certificate verifier."""
from fractions import Fraction
from functools import lru_cache
import sympy as sp
from flint import fmpq_mpoly, fmpq_mpoly_ctx

from rows import CNAMES
ALL = (*CNAMES,'R')
SY = dict(zip(ALL,sp.symbols(ALL)))
m,b,q,X,L,P,R,hF,dl = (SY[k] for k in ['m','b','q','X','L','P','R','hF','dl'])
EX = (m,b,q)
PC = fmpq_mpoly_ctx.get(ALL)

@lru_cache(maxsize=4096)
def poly(s):
    f = fmpq_mpoly(str(s).replace('**','^'),PC)
    return sp.Poly.from_dict({tuple(map(int,e)):sp.Rational(str(c)) for e,c in f.terms()},
                             tuple(SY.values()),domain=sp.QQ).as_expr()

def encode(f):
    return str(sp.expand(f)).replace('**','^').replace(' ','')

def vector(f):
    f=sp.expand(f)
    v=tuple(f.coeff(x) for x in EX)+(f.subs(dict.fromkeys(EX,0)),)
    assert all(a.is_Rational for a in v) and sp.expand(expr(v)-f)==0
    return tuple(map(Fraction,v))

def expr(v):
    return sum(a*z for a,z in zip(v,(*EX,1),strict=True))

def initial(mode):
    return {
        'regular':[(m,'='),(b,'='),(q,'>=')],
        'iiSpin':[(m,'='),(b-1,'='),(q+1,'>='),(-q,'>')],
        'iiX':[(q,'='),(b-1,'='),(m+1,'>='),(-m,'>')],
        'fast':[(m,'>'),(b-m,'>'),(q,'>=')],
        'polar':[(m,'>'),(b-m,'='),(q,'>=')],
        'C':[(m-1,'>'),(b-m,'='),(m-q,'>')],
        'D':[(m-1,'>'),(b-m,'='),(m-q,'>')]
    }[mode]

def chart(mode):
    return mode if mode in ('C','D') else 'Z'

def branch(v,sign):
    return (sign*v,'>') if sign else (v,'=')

class Cell:
    def __init__(self,mode,extra,hull):
        self.mode=mode
        constraints=initial(mode)+extra
        equations=[vector(f) for f,rel in constraints if rel=='=']
        sub={}
        for i,weights in hull:
            assert type(i) is int and 0<=i<3 and EX[i] not in sub
            row=[Fraction(0)]*4
            for idx,w in weights:
                assert type(idx) is int and 0<=idx<len(equations)
                row=[v+Fraction(w)*a for v,a in zip(row,equations[idx],strict=True)]
            assert row[i]==1
            sub[EX[i]]=sp.expand(EX[i]-expr(row))
        assert all(not (set(sub)&f.free_symbols) for f in sub.values())
        self.sub=sub
        self.hull=hull
        self.prem=[(self.vec(1),True)] + [(self.vec(f),rel=='>') for f,rel in constraints if rel!='=']

    def on(self,f):
        return sp.expand(sp.sympify(f).xreplace(self.sub))

    def vec(self,f):
        return vector(self.on(f))

    def verify(self,goal,proof,strict):
        total=[Fraction(0)]*4
        positive=False
        for i,w in proof:
            assert type(i) is int and 0<=i<len(self.prem)
            w=Fraction(w)
            assert w>0
            v,gt=self.prem[i]
            for j,z in enumerate(v):
                total[j]+=w*z
            positive |= gt
        assert tuple(total)==tuple(goal) and (positive or not strict), (goal,proof,strict)
