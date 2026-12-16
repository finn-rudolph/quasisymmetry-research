"""Reconstruct the eliminator inputs from Scaled.Check and compare exactly.

Run from repository root via swarm/sw run X242 swarm/X242/review/direct.py.
No imported X152/X242 code in the derivation. S is the series indeterminate.
A slot is its polynomial times n^a t^b i^c, with integer powers kept
separately. Y iterates are evaluated by D + P on the scaled y.
"""
import re
from pathlib import Path
from functools import lru_cache
from math import isqrt
from flint import fmpq as Q, fmpq_mpoly_ctx

rows = {}
weights = [1,-1]+[0]*10+[1]*9+[2,2,1,3]+[0]*14
for label, d, scale, size in [('Q2',2,3,48),('C',3,24,269),('M',2,12,881)]:
    txt = Path(f'lean-pressure/QS/Data/RowLiftJet{label}.lean').read_text()
    def body(name):
        x = txt.split(f'def {name} : CPoly :=',1)[1].split(']',1)[0].strip()
        if x.startswith('List.flatten ['):
            return ',\n'.join(body(t) for t in x[14:].split(', '))
        assert x.startswith('[')
        return x[1:]
    txt = body(f'jet_{label}_0')
    terms = []
    for line in txt.split(',\n'):
        sign, v, code = re.fullmatch(r'\(Int\.(\w+) \(nat_lit (\d+)\), nat_lit (\d+)\)',line.strip()).groups()
        v = {'ofNat':int(v),'negSucc':-1-int(v)}[sign]
        digs = int(code).to_bytes(39,'little')
        loss = d-sum(w*k for w,k in zip(weights,digs))
        assert loss >= 0 and not any(digs[i] for i in [23,31,32,33,34,38])
        if loss <= 6:
            terms.append((v,tuple(i for i,k in enumerate(digs) for _ in range(k))+(39,)*loss))
    assert len(txt.split(',\n')) == size
    rows[label[0]] = (d,scale,terms)
    print(label,size,"terms, weight loss <=6:",len(terms), flush=True)

names = 'S g D W I E F R C'.split()+[f'{x}{i}' for x in 'uvx' for i in range(2,7)]
ring = fmpq_mpoly_ctx.get(tuple(names))
var = dict(zip(names,ring.gens()))
S,g,D,W,I,E,F,R,C = ring.gens()[:9]
one = ring.constant(1)
zero = ring.constant(0)
def part(p,key,j):
    k = names.index(key)
    return ring.from_dict({m[:k]+(0,)+m[k+1:]:v for m,v in p.to_dict().items() if m[k]==j})

def derive(case):
    a0,b0,c0 = (1228,-172,-3) if case == 3 else (8497225,14984849,5666416)
    delta = b0*b0-4*a0*c0
    assert isqrt(delta)**2 < delta
    rel = a0*g*g + b0*g + c0
    def red(p): return (p % S**7) % rel
    def sub(p,key,val):
        return red(p.compose(*(val if s==key else var[s] for s in names)))
    def inv(p):
        assert p and red(p)==p and all(k<=0 or h=='g' for k,h in zip(p.degrees(),names))
        bar = sub(p,'g',-g-Q(b0,a0))
        norm = red(bar*p)
        assert norm and norm.is_constant()
        q = bar/norm.to_dict()[(0,)*len(names)]
        assert red(q*p)==one
        return q
    def eget(p): return S*p.derivative(0)
    def sq(p): return red(p*p)
    def poly(init,x):
        return init+sum(S**i*var[f'{x}{i}'] for i in range(2,7))
    U = poly(1-D*S,'u')
    V = poly(1+(2-2*D)*S,'v')
    X = poly(1+2*S,'x')
    Z = sum((red((1-U)**j) for j in range(7)),zero)
    assert red(U*Z)==1
    # j.Z = (n/t) Z, j.P = in P, j.p = in p, j.x = -in X, j.y = t y.
    P = red(1+U*eget(Z))
    assert not red(-eget(Z)+P*Z-Z)
    p = P-X
    y = red(V*Z)
    assert part(p,'S',1)==D-2 and part(y,'S',1)==2-D
    Hinv = red(S*Z)
    ig = inv(g)
    a,b,d0 = (Q(-1,2),1,1-36*g) if case==3 else (Q(20,583),0,Q(5064,583))
    B0 = -12*g-d0
    pp = red(2*(g+1)*W-((2*g-1)*(g+1)*D/3+(5*g+1)*B0/2+(53*g*g-17*g+2)/9))
    b02 = (B0-pp)/2
    b20 = b02+Q(1,2)+3*g
    c30 = red(C+(58*g*g+8*g+1)/6)
    A = red(2*g*((2*g+1)*D-2*B0-9*g-1))
    B = red(-g*((2*g-1)*B0+6*g*g-4*g)/2)
    assert inv(B)
    slots = {0:one,1:one,2:one,3:one,4:-X,25:b20,26:zero,27:b02,28:c30,29:zero,30:C,35:W,36:I,37:pp,39:Hinv}
    powers = {i:(0,0,0) for i in slots}
    powers.update({2:(1,0,0),3:(-1,0,0),4:(1,0,1),35:(-1,0,0),36:(-1,0,0),39:(1,-1,0)})
    pj,yj = p,y
    for j in range(7):
        slots[5+j], slots[12+j] = pj,yj
        powers[5+j], powers[12+j] = (j+1,0,j+1),(j,1,j)
        pj,yj = -eget(pj),red(-eget(yj)+P*yj)
    for m,i,amp in [(1,19,A),(2,21,B),(3,24,2*g*B/3)]:
        plus = red(amp*Z**m)
        minus = red(plus*(E*S*S)**m)
        slots[i] = plus-minus
        powers[i] = (m-1,-m,1)
        if m < 3:
            slots[i+1] = plus+minus
            powers[i+1] = (m-1,-m,0)
    # Multiply relation by g U^2 / n^2. The unknown middle term affects only s^2.
    H = red(g*sq(U)*(-F*ig*sq(p)*sq(Hinv)+g*sq(y)-a-b*(1-sq(X)+F*ig**2*sq(sq(Hinv)))/2))
    t0,t1 = g**2-a*g, 4*g**2*(1-D)+2*a*g*D+2*b*g
    H = red(H-t0*(1+E**2*S**4)-t1*(S+E*S**3))
    assert not part(H,'S',0) and not part(H,'S',1)
    ric = red(eget(X)-sq(X)+1-F*ig**2*sq(sq(Hinv))+2*y*Hinv)
    eq = {'H':H,'ric':ric}
    @lru_cache(None)
    def prod(key):
        if not key: return one
        return red(prod(key[:-1])*slots[key[-1]])
    for name,(d,scale,table) in rows.items():
        total = zero
        for coef,key in table:
            v = prod(key)
            if not v: continue
            an,at,ai = (sum(powers[k][i] for k in key) for i in range(3))
            an += (name=='C')-d
            at += d
            assert an>=0 and an%4==0 and at%2==ai%2==0
            total += coef*(-1)**(ai//2)*F**(an//4)*(g if at>=0 else ig)**(abs(at)//2)*v
        eq[name] = red(red(total)*red(U**d))/scale
        print(case,name,'independent jet terms',len(eq[name]),flush=True)
    data = {f'{k}{j}':part(v,'S',j) for k,v in eq.items() for j in range(7)}
    for k in ('H2','ric2'): # h0 arbitrary, ric2 automatic
        v = data.pop(k)
        assert k=='H2' or not v
    def assign(key,val):
        for row,v in data.items():
            if v.degrees()[names.index(key)]>0: data[row] = sub(v,key,val)
    def pivot(row,key):
        h = data.pop(row)
        assert h.degrees()[names.index(key)]==1
        den = part(h,key,1)
        sol = red(-part(h,key,0)*inv(den))
        assert not sub(h,key,sol)
        assign(key,sol)
        print(case,row,key,"pivot",den,flush=True)
    assign('x2',R)
    for j in range(2,7):
        if j>2: pivot('ric'+str(j),f'x{j}')
        pivot(('C' if j==3 else 'Q')+str(j),f'u{j}')
        pivot(('H' if j==3 else 'C')+str(j),f'v{j}')
        if j==2: pivot('M2','I')
    data = {k:v for k,v in data.items() if v}
    assert set(data)==set('Q3 M3 M4 H4 M5 H5 M6 H6'.split())
    # Check all subsequent pivots in the two subcases.
    assert part(data['Q3'],'E',1)==red(2*A/3) and data['Q3'].degrees()[names.index('E')]==1
    saved = data.copy()
    data['Amp']=A
    pivot('Amp','D')
    pivot('Q3','R')
    pivot('M3','F')
    assert all(v.degrees()[names.index('E')]<=2 for v in data.values())
    return saved,A,B

def compare(case):
    independent,A,B = derive(case)
    # The only contact with the writer's inputs.
    from coefficients import make
    a,eq = make(case)
    def conv(v):
        assert all(not e or k in names for k,e in zip(a.names,v.degrees()))
        return ring.from_dict({tuple(m[a.idx[k]] if k in a.idx else 0 for k in names):c for m,c in v.to_dict().items()})
    assert conv(a.A)==A and conv(a.B)==B and eq.keys()==independent.keys()
    for k,v in eq.items():
        assert independent[k]==conv(v),k
        print(case,k,'identical',len(v),'terms',flush=True)

if __name__=='__main__':
    for c in (3,1): compare(c)
