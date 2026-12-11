#!/usr/bin/env python3
"""Two homogeneous velocity bands, in Horner form before any chart specialization."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from math import lcm, prod
from random import Random
import re

from collision_rows import FIELD, LOWER, V, CHARGE, UPPER, UPPER_HASH, export, weight
from tstar4_source import ROOT, SHA256, read_source

Z, H = 24, 25
UNIT = (0,) * 26
VW = [0,0,0,1,1,1,2]+[0]*17
SW = [1,1,1,1,1,1,2,-1,-1,-1]+[0]*14
S = [8,8,7,11,10,9,8,7]

def normalize(m):
    m=list(m)
    for j in range(3):
        k=min(m[j],m[j+7])
        m[j] -= k
        m[j+7] -= k
    m[10] = 0  # delta is one on this chart
    return tuple(m)

def variable(i):
    m = list(UNIT)
    m[i] = 1
    return {tuple(m): Q(1)}

@lru_cache(None)
def decode(n):
    m = list(UNIT)
    while n:
        n, i = divmod(n-1,24)
        m[i] += 1
    return tuple(m)

def table(src, name, v, s):
    scale = re.search(r'def '+name+r' : TermTable where\s+scale := (-?\d+) / (\d+)',src)
    if not scale:
        return {}
    a,b = map(int,scale.groups())
    p = defaultdict(Q)
    for block in re.findall(r'def '+name+r'_terms\d+ : List .*?:=\s*\[(.*?)\]',src,re.S):
        for coeff,code in re.findall(r'\((-?\d+), (\d+)\)',block):
            m=list(decode(int(code)))
            m[H]=v-sum(n*w for n,w in zip(m,VW))
            m[Z]=s-sum(n*w for n,w in zip(m,SW))
            assert min(m)>=0
            if m[H] < 2:
                p[normalize(m)] += Q(a * int(coeff), b)
    return {m:k for m,k in p.items() if k}

def addto(p, q):
    for m,b in q.items():
        p[m] += b

def mul(p, q):
    r=defaultdict(Q)
    for m,a in p.items():
        for n,b in q.items():
            if m[H]+n[H]<2:
                r[normalize(tuple(i+j for i,j in zip(m,n)))] += a*b
    return r

def raw_forms():
    src = read_source()
    upper = UPPER.read_text()
    assert sha256(upper.encode()).hexdigest()==UPPER_HASH
    F=[table(src,name,VW[j]+1,SW[j]+1) for j,name in enumerate(FIELD)]
    F += [mul(mul(variable(j),variable(j)),{m:-a for m,a in F[j-7].items()}) for j in range(7,10)]
    charge = dict(variable(3))
    charge.update({m:-2*a for m,a in mul(variable(1),variable(H)).items()})
    def step(p,c):
        r=defaultdict(Q)
        for j,f in enumerate(F):
            d={}
            for m,a in p.items():
                if m[j]:
                    n = list(m)
                    n[j] -= 1
                    d[tuple(n)]=a*m[j]
            addto(r,mul(d,f))
        if c:
            addto(r, mul(p, {m: c*a for m,a in charge.items()}))
        return {m:a for m,a in r.items() if a}
    seeds=[table(src,name,V[j],S[j]) for j,name in enumerate(LOWER)]
    basis=seeds+[step(seeds[j],0) for j in (1,2)]
    vb=V[:4]+[V[1]+1,V[2]+1]
    sb=S[:4]+[S[1]+1,S[2]+1]
    for b in range(4):
        p=defaultdict(Q)
        for j,f in enumerate(basis):
            addto(p,mul(table(upper,f'coef{b+1}_{j}',V[b+4]-vb[j],S[b+4]-sb[j]),f))
        seeds.append({m:a for m,a in p.items() if a})
    forms={}
    for j,f in enumerate(basis[4:]):
        forms['Basis'+str(j+4)]=f
    for b,seed in enumerate(seeds):
        first=step(seed,CHARGE[b])
        for i,f in enumerate([seed,first,step(first,CHARGE[b])]):
            forms['Row'+str(3*b+i)]=f
    return forms

def encode(poly):
    # Global common denominator. Record integer leaves; pull out repeated coordinate factors.
    d=lcm(*(a.denominator for a in poly.values()))
    nodes={}
    def put(node):
        return nodes.setdefault(node,len(nodes))
    def make(p):
        if not p:
            return put(('c', 0))
        if len(p) == 1 and UNIT in p:
            return put(('c', p[UNIT]))
        # Eliminate profile and position letters early. Only the four velocity letters are non-scalar in the quadratic chart.
        avail=[(sum(m[j]>0 for m in p),j) for j in range(26)]
        _,j=max(avail, key=lambda v:(v[0]>0 and v[1] not in (3,4,5,6),v[0]))
        hi = {}
        lo = {}
        for m,a in p.items():
            if m[j]:
                n = list(m)
                n[j] -= 1
                hi[tuple(n)]=a
            else:
                lo[m] = a
        return put(('x',j,make(hi),make(lo)))
    end=make({m:int(a*d) for m,a in poly.items()})
    return d,nodes,end

def write_form(name,poly):
    d,nodes,end=encode(poly)
    code=''
    # Share reused subexpressions and cap the depth of each named term.
    # References are short constant names and leaves are small signed integers.
    sequence=list(nodes)
    uses=[0]*len(nodes)
    for n in sequence:
        if n[0]=='x':
            uses[n[2]]+=1
            uses[n[3]]+=1
    expr = []
    depths = []
    for i,n in enumerate(sequence):
        if n[0]=='c':
            term = f'(.const ({n[1]}))'
            depth = 0
        else:
            _,j,u,v=n
            if sequence[v]==('c',0):
                term = f'(.times {j} {expr[u]})'
                depth = 1+depths[u]
            else:
                term = f'(.hor {j} {expr[u]} {expr[v]})'
                depth = 1+max(depths[u],depths[v])
            if (uses[i]>1 and depth>1) or depth>=5 or i==end:
                label=f'{name}Part{i}'
                code+=f'\ndef {label} : Expression := {term}\n'
                term = label
                depth = 0
        expr.append(term)
        depths.append(depth)
    # Two raw sparse bands support coefficientwise differentiation of a preceding row.
    # The Horner form is used independently for substitution into the quadratic chart.
    bands=[]
    for band in range(2):
        ts=[]
        for m,q in poly.items():
            if m[H] != band:
                continue
            slots=(m[Z],*m[:3],*m[7:10],*m[3:7],*m[11:24])
            assert len(slots)==24 and max(slots)<128 and m[10]==0
            idx=sum(a*256**j for j,a in enumerate(slots))
            ts.append((idx,q))
        bd=lcm(*(q.denominator for _,q in ts))
        ts.sort()
        parts=[]
        for k in range(0,len(ts),48):
            part=f'{name}Band{band}Chunk{k//48}'
            code+=f'\ndef {part} : Cert.CPoly := ['+', '.join(f'({int(q*bd)}, {m})' for m,q in ts[k:k+48])+']\n'
            parts.append(part)
        bands.append(f'⟨[{", ".join(parts)}].flatten, {bd}⟩')
    code+=f'\ndef {name} : Form := ⟨{d}, {expr[end]}, ⟨{bands[0]}, {bands[1]}⟩⟩\n'
    return code

def write_h04_chunks():
    """Keep H04's original chunk boundaries so its word decoder checks fit separately."""
    src=read_source()
    chunks=re.findall(r'def R3_H04_terms\d+ : List .*?:=\s*\[(.*?)\]',src,re.S)
    code='module\n\npublic import QS.Defs.CertPoly\n\n'
    code+=f'/-! Generated by lean/gen/collision_horner.py from TStar4.lean (sha256 {SHA256}). -/\n\n'
    code+='@[expose] public section\nnamespace QS.TStar.Grading.CollisionHorner\n'
    names=[]
    for i,chunk in enumerate(chunks):
        layers=[defaultdict(int),defaultdict(int)]
        for coeff,word in re.findall(r'\((-?\d+), (\d+)\)',chunk):
            m=decode(int(word))
            n=V[3]-sum(a*w for a,w in zip(m,VW))
            if n>=2:
                continue
            dz=S[3]-sum(a*w for a,w in zip(m,SW))
            slots=(dz,*m[:3],*m[7:10],*m[3:7],*m[11:24])
            assert n>=0 and min(slots)>=0 and max(slots)<256
            k=sum(a*256**j for j,a in enumerate(slots))
            layers[n][k]+=int(coeff)
        def terms(d):
            return '['+', '.join(f'({a}, {k})' for k,a in sorted(d.items()) if a)+']'
        name=f'h04Chunk{i}'
        code+=f'\ndef {name} : Cert.CPoly × Cert.CPoly := ({terms(layers[0])}, {terms(layers[1])})\n'
        names.append(name)
    code+='\ndef h04Chunks : List (Cert.CPoly × Cert.CPoly) :=\n  ['+', '.join(names)+']\n'
    code+='\nend QS.TStar.Grading.CollisionHorner\n'
    out=ROOT/'lean/QS/Data/CollisionH04Chunks.lean'
    out.write_text(code)
    print(out.name,len(code),sha256(out.read_bytes()).hexdigest(),flush=True)

def test_points():
    # Evaluate the separate signed-exponent expansion, before Horner factoring.
    rows=export()
    rng=Random(125162)
    samples=[]
    def render(q):
        return str(q.numerator) if q.denominator==1 else f'({q.numerator}/{q.denominator})'
    def array(qs):
        return '#['+', '.join(render(q) for q in qs)+']'
    for _ in range(2):
        point=[Q(rng.choice([-3,-2,-1,1,2,3]),rng.randrange(1,4)) for _ in range(26)]
        point[7:10]=[1/v for v in point[:3]]
        point[10]=Q(1)
        letters=point[:7]+point[11:24]
        values=[]
        for i,row in enumerate(rows):
            v = V[i//3] + i%3
            s = S[i//3] + i%3
            values.append(sum(c*prod(a**b for a,b in zip(letters,m))*point[24]**(s-weight(m)-sum(m[:3]))*
                              point[25]**(v-weight(m)) for m,c in row.items()))
        scaled = [6*q for q in point]
        assert all(q.denominator == 1 for q in scaled)
        samples.append('  check '+array(scaled)+'\n    '+array(values))
    imports=[f'QS.Data.CollisionHornerSeed{b}' for b in range(8)]
    pre='module\n\n'+''.join('import '+m+'\nmeta import '+m+'\n' for m in imports)
    pre+='\n/-! Generated by lean/gen/collision_horner.py. Compare the stored forms with two rational\n'
    pre+='evaluations of the separate signed-exponent expansion in collision_rows.py. -/\n'
    pre+='\nopen QS QS.TStar.Grading QS.TStar.Grading.CollisionHorner\n\n'
    pre+='private def forms : Array Form := #['+', '.join(f'Row{i}' for i in range(24))+']\n'
    pre+='''
private def slots : Array Nat := #[24,0,1,2,7,8,9,3,4,5,6,11,12,13,14,15,16,17,18,19,20,21,22,23]

-- All coordinates of the two test points have denominator dividing six.
private def monomial (v : Array ℤ) (code : ℕ) : ℤ × ℕ := Id.run do
  let mut m := code
  let mut value := (1 : ℤ)
  let mut degree := 0
  for j in slots do
    if m=0 then break
    let e := m % 256
    if e ≠ 0 then
      value := value*v[j]!^e
      degree := degree+e
    m := m >>> 8
  return (value,degree)

private def packed (p : QS.Cert.Place.Poly) (v : Array ℤ) : ℚ := Id.run do
  let mut value := (0 : ℤ)
  for (c,m) in p.num do
    let (a,d) := monomial v m
    if d>64 then panic! "unexpected test monomial degree"
    value := value+c*a*6^(64-d)
  return (value : ℚ) / ((p.den : ℚ)*6^64)

private def horner (v : Array ℤ) : Expression → ℤ × ℕ
  | .const c => (c,0)
  | .times j p =>
    let (a,d) := horner v p
    (v[j.val]!*a,d+1)
  | .hor j p q =>
    let (a,d) := horner v p
    let (b,e) := horner v q
    let n := max (d+1) e
    (v[j.val]!*a*6^(n-(d+1))+b*6^(n-e),n)

private def check (v : Array ℤ) (expected : Array ℚ) : IO Unit := do
  unless v.size == 26 && expected.size == forms.size do throw (IO.userError "incorrect collision test dimensions")
  let h := (v[25]! : ℚ) / 6
  let mut j := 0
  for (f,y) in forms.zip expected do
    let bands := packed f.bands.top v + h * packed f.bands.lower v
    let (a,d) := horner v f.num
    let direct := (a : ℚ) / ((f.den : ℚ)*6^d)
    unless bands == y && direct == y do
      throw (IO.userError s!"collision row {j} differs at the rational test point")
    j := j+1

#eval do
'''
    out=ROOT/'lean/QS/Tests/CollisionHorner.lean'
    out.write_text(pre+'\n'.join(samples)+'\n')

def main():
    forms=raw_forms()
    for b in range(8):
        code='module\n\npublic import QS.Defs.CollisionHorner\n\n'
        code+=f'/-! Generated by lean/gen/collision_horner.py from TStar4.lean (sha256 {SHA256})\n'
        code+=f'and TStarUpperCoefficients.lean (sha256 {UPPER_HASH}). -/\n\n'
        code+='@[expose] public section\nnamespace QS.TStar.Grading.CollisionHorner\n'
        if b in (1,2):
            name='Basis'+str(b+3)
            code+=write_form(name,forms[name])
        for i in range(3*b,3*b+3):
            name='Row'+str(i)
            code+=write_form(name,forms[name])
        code+='\nend QS.TStar.Grading.CollisionHorner\n'
        path=ROOT/f'lean/QS/Data/CollisionHornerSeed{b}.lean'
        if not path.exists() or path.read_text()!=code:
            path.write_text(code)
        print(path.name,len(code),sha256(path.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    main()
    write_h04_chunks()
    test_points()
