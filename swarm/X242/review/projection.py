"""Cross-check projections via numeric matrices over the two residue fields.
Inputs from direct.py, no X152 or X242 eliminator imports. This is separate
from the exact bound and multiplicity checks in the writer's determinants.py.
"""
from direct import *
from flint import nmod_poly, nmod_mat, fmpz
from itertools import product

def newton(values,p):
    x = nmod_poly([0,1],p)
    r = nmod_poly([],p)
    factors = nmod_poly([1],p)
    v = [int(a) for a in values]
    for i in range(len(values)):
        r += factors*v[0]
        if len(v)>1:
            factors = factors*(x-i)*pow(i+1,-1,p)
            v = [(z-y)%p for y,z in zip(v,v[1:])]
    return r

def sylvester(f,h,bound,p,factor=None):
    m,n = len(f)-1,len(h)-1
    def det(d):
        rows = []
        for v,r in ((f,n),(h,m)):
            c = [int(a(d)) for a in v]
            rows.extend([0]*j+c+[0]*(r-j-1) for j in range(r))
            if factor is not None:
                q,rem = divmod(v[-1],factor)
                assert not rem
                rows[-1][-1] = int(q(d))
        return nmod_mat(rows,p).det()
    z = newton([det(i) for i in range(bound+1)],p)
    assert z(-1)==det(-1)
    if factor is not None:
        for root,order in factor.roots():
            assert order==1 and z(root)==det(root)
    return z

def check(case,unified=False):
    data,A,B = derive(case)
    p,u = {3:(65519,30538),1:(65449,28575)}[case]
    quad = 1228*g*g-172*g-3 if case==3 else 8497225*g*g+14984849*g+5666416
    beta = (98-70610*g)/3597 if case==3 else (668749130-2433226290*g)/2188184501
    def red(v):return v % quad
    def residue(v):
        assert all(not e or k=='g' for k,e in zip(names,v.degrees()))
        return sum(int(c.p)*pow(int(c.q),-1,p)*u**int(m[1]) for m,c in v.to_dict().items())%p
    assert fmpz(p).is_prime() and not residue(quad)
    aa = -residue(part(A,'D',0))*pow(residue(part(A,'D',1)),-1,p)%p
    bb = residue(beta)
    assert aa!=bb
    print(case,'mod',p,'g',u,'exceptions',aa,bb,flush=True)
    # Writer clears E first. In the unified variant reduce by M3 first.
    num,den = -part(data['Q3'],'E',0),part(data['Q3'],'E',1)
    def replace(v):
        d = int(v.degrees()[5])
        return red(sum(part(v,'E',j)*num**j*den**(d-j) for j in range(d+1)))
    polys = [data[k] for k in ['M3','M4','H4','M5','H5','M6','H6']]
    if not unified:
        polys = [replace(v) for v in polys]
    pivot = part(part(polys[0],'R',1),'C',1)
    for i in range(1,len(polys)):
        for _ in range(1+(i>=5)):
            polys[i] = red(polys[i]*pivot-polys[0]*(polys[i]//(R*C)))
    if unified:
        # R = (num|R=0 - den*T)/(Q3_R+Q3_E/2). Store T in R.
        lin = red(part(data['Q3'],'R',1)+den/2)
        assert all(not e or k=='g' for k,e in zip(names,lin.degrees()))
        a,b,c = (part(quad,'g',j) for j in range(3))
        star = part(lin,'g',0)-part(lin,'g',1)*(g+b//c)
        norm = red(lin*star)
        assert norm and norm.is_constant()
        r = red((part(num,'R',0)-den*R)*star//norm)
        def sub(v):
            return red(v.compose(*(r if s=='R' else R+r/2 if s=='E' else var[s] for s in names)))
        assert not sub(data['Q3'])
        polys = [sub(v) for v in polys]
        print(case,'unified, constant pivot',lin,flush=True)
    eq = [v*t for v in polys[:5] for t in (one,F,C,R)]+polys[5:]
    cols = sorted(m for m in product(range(4),repeat=3) if sum(m)<=3)
    def cells(v):
        out = [[] for _ in cols]
        for m,c in v.to_dict().items():
            assert all(not k or h in 'gDWRCF' for h,k in zip(names,m))
            col = cols.index((m[7],m[8],m[6]))
            out[col].append((int(m[2]),int(m[3]),residue(c*g**int(m[1]))))
        return out
    mat = [cells(v) for v in eq]
    specialized = [red(v.compose(*(beta if s=='D' else var[s] for s in names))) for v in eq]
    used = {cols.index((m[7],m[8],m[6])) for v in specialized for m in v.to_dict()}
    drop = cols.index((0,0,3))
    assert set(range(20))-used=={drop}
    print('exact missing column at beta',cols[drop],flush=True)
    if unified:
        # Execute column division before taking any determinants.
        for row in mat:
            assert all(i<=1 and not j for i,j,c in row[drop])
            row[drop] = [(0,0,c) for i,j,c in row[drop] if i]
    def minor(omit,exc=False):
        tab = [[v for j,v in enumerate(row) if not exc or j!=drop]
               for i,row in enumerate(mat) if i not in omit]
        degD,degW = [sum(max(m[k] for v in row for m in v) for row in tab) for k in [0,1]]
        def det_at(d):
            def cell(v):
                if not v:return None
                coeff = [0]*(1+max(j for i,j,c in v))
                for i,j,c in v:
                    coeff[j] += c*pow(d,i,p)
                return nmod_poly([t%p for t in coeff],p)
            ev = [[cell(v) for v in row] for row in tab]
            def sample(w):
                return nmod_mat([[int(v(w)) if v is not None else 0 for v in row] for row in ev],p).det()
            h = newton([sample(w) for w in range(degW+1)],p)
            assert h(-1)==sample(-1)
            return h
        if exc:return det_at(bb)
        vals = [det_at(d) for d in range(degD+1)]
        x = nmod_poly([0,1],p)
        fac = (x-aa)**42*(x-bb) if not unified else nmod_poly([1],p)
        q = []
        for j in range(max(h.degree() for h in vals)+1):
            t = newton([v[j] for v in vals],p)
            a,r = divmod(t,fac)
            assert not r
            q.append(a)
        total = max(f.degree()+j for j,f in enumerate(q) if f)
        print('omitted',omit,'input bounds',degD,degW,'mod degrees',total,len(q)-1,flush=True)
        return q
    if unified:
        f,h,k = (minor(omit) for omit in ((20,21),(2,6),(18,21)))
        x = nmod_poly([0,1],p)
        factor = (x-aa)*(x-bb)
        r1 = sylvester(f,h,1250-2,p,factor)
        r2 = sylvester(f,k,1188-2,p,factor)
        assert (r1.degree(),r2.degree(),r1.gcd(r2).degree())==(1248,1184,0)
        print(case,'scaled Sylvester degrees',r1.degree(),r2.degree(),'gcd',r1.gcd(r2),flush=True)
        return
    l,r = minor((19,20,21),True),minor((0,1,2),True)
    assert (l.degree(),r.degree(),l.gcd(r).degree())==(26,29,0)
    print('exceptional W degrees 26 29 gcd 1',flush=True)
    f,h,k = (minor(omit) for omit in ((20,21),(0,1),(18,21)))
    r1 = sylvester(f,h,1449,p)
    r2 = sylvester(f,k,1213,p)
    x = nmod_poly([0,1],p)
    assert (r1.degree(),r2.degree())==(1449,1211)
    assert r1.gcd(r2)==(x-aa)**2*(x-bb)
    print(case,'Sylvester degrees',r1.degree(),r2.degree(),'gcd',r1.gcd(r2),flush=True)

if __name__=='__main__':
    for mode in (False,True):
        for c in (3,1): check(c,mode)
