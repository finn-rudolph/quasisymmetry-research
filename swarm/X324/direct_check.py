"""Check 19π in the orthonormal frame. Run with
swarm/sw run X324 -u swarm/X324/direct_check.py

Includes all profile variables through step five, then signed rational cases.
Specialize only *after* taking the arclength derivatives and Laurent coefficients.
"""
from collections import defaultdict
from random import Random
import sys
import traceback
import hashlib

import adjoint as ad
from brief import lean_rows as r
from brief.lean_rows import A, b, k, ki, om, g, ZERO, ONE, IX, normal, Dc, Q, K_form
from chain_check import lower, subst
from emit_values import raw_lean


def coef(f,m,i):
    return r.P({m:f}).coeff(m-i,i)


def forward(a, forces):
    """Untransposed linearization in orthonormal columns."""
    d = {(h,i):coef(z,ad.DIM[h],i) for h,z in forces.items() for i in range(ad.DIM[h]+1)}
    for h in reversed(ad.LEVELS):
        for i in range(ad.DIM[h]+1):
            t = ZERO
            for src,j,terms,der in ad.edges(a,h,i):
                z = sum((c * (k**p if p>=0 else ki**(-p))*b**e for p,e,c in terms),ZERO)
                f = d[src,j]
                t += z * (Dc(f) if der else f)
            d[h,i] = normal(t)
    return d


def check_direct(a,p,forces,raw):
    """Gate-by-gate comparison with Pressure.beforeFree, W, terminal, free, advance."""
    X = p.shape[4]
    Y = p.beforeFree(5,X)
    lin = forward(a,forces)
    for h,z in zip('NLt',Y):
        for i in range(6):
            assert lin[h,i] == z.coeff(5-i,i), (h,i)
    assert not lin['L',0]
    for h,f0,f1 in zip('uv',p.W(X),p.W(Y)):
        for i in range(6):
            assert lin[h,i] == f1.coeff(5-i,i) - f0.coeff(5-i,i), (h,i)
    pre = p.terminal(Y,5)
    for i in range(5):
        assert lin['c',i] == 6*pre.coeff(4-i,i), i
    F = p.free(5,Y)
    assert normal(20*p.n*k*F-lin['c',1])==0
    assert p.shape[5][1].coeff(5,0)==F
    assert lin['Q',0] == p.rows['Q5']
    assert all(lin['c',i]==6*p.rows[f'C5{i}'] for i in (2,3,4))
    # Invariant with an arbitrary nonconstant smooth test coefficient replacing free.
    alt = k**3*om*b + A*ki**4
    other = (Y[0],Y[1]+r.P.of(alt*r.u**5),Y[2])
    dc = p.terminal(other,5) - pre
    assert normal(6*dc.coeff(4,0)-5*(k*Dc(alt)+(2*p.n*k*p.sigma-Dc(k))*alt))==0
    assert normal(6*dc.coeff(3,1)+20*p.n*k*alt)==0
    assert all(not dc.coeff(4-i,i) for i in range(2,5))
    assert normal(4*p.n*dc.coeff(4,0) + Dc(dc.coeff(3,1)) + 2*(p.n-om)*p.sigma*dc.coeff(3,1))==0
    print('  homogeneous increments N,L,t; W; pre-curl; two free choices; post Q,C2,C3,C4 passed')
    slots = ad.split_forcing(forces)
    for h in ad.NAMES:
        ends = {i:min([int(j) for h0,l,j,e in slots if h==h0 and i==l],default=None)
                for i in range(ad.DIM[h]+1)}
        print(' ',h,'min K by v index:',*ends.values())
    for name,y in r.tests(a,p.rows).items():
        w = ad.weights(name)
        z = ad.contract(w,slots)
        assert z == y == raw[name]
        used = set(slots) & set(w)
        print(' ',name,'matches direct / statement',len(y),'terms;',len(used),'used weighted slots,',
              sum(len(slots[key]) for key in used),'terms across these slots')
    return slots


def value(f,point):
    """All variables rational. Do not rely on the evaluator of the reference code."""
    acc = Q(0)
    for m,c in f.to_dict().items():
        for j,e in enumerate(m):
            if e: c *= point[r.names[j]]**int(e)
        acc += c
    return acc


def rational(a,p,slots,raw):
    _,_,_,pivots,_ = lower(a)
    rng = Random(32400+a)
    expected = raw_lean()
    types = ['V0','j0','generic'] if a==1 else ['V0','active','generic']
    cases = 0
    digest = hashlib.sha256()
    def rand(nonzero=False):
        z = rng.randint(-7,7)
        if nonzero and not z: z = 1
        return Q(z,rng.randint(1,5))
    for branch in types:
        for i in range(4):
            pt = {key:rand(True) for key in r.names}
            k0 = (Q(3,2),Q(2,3),Q(5,4),Q(4,5))[i]
            b0 = rand(True) if i else Q(0)
            A0 = (k0**4 + b0**2 + 1)/(2*k0**2)
            w = ((-1)**i)*abs(rand(True))
            assert A0>1 and w
            pt.update(k=k0,ki=1/k0,b=b0,A=A0,Ai=1/A0,om=w,omi=1/w,c03=Q(0))
            # Include I=0 controls (no division by I) as well as both speed signs.
            if i==2: pt['I2']=Q(0)
            if branch == 'V0':
                pt['V']=Q(0)
            if branch == 'j0':
                pt['V']=w*(1-2*A0*pt['I2']**2)/4
            if branch == 'generic':
                # Active lower wave including U and both quartic oscillators.
                pt['j2']=pt['j4']=Q(0)
            else:
                for key,z in pivots.items():
                    pt[key] = value(z,pt)
                if pt['j2']:
                    for key in ('a2','b2','a4','b4'):
                        pt[key] = Q(0)
                else:
                    pt['j4'] = Q(0)
            # Pivots alone are not all of P5. The identities being checked are pre-P5.
            if a==1 and branch!='generic': assert not pt['j2']*pt['V']
            for row in ('Q5','C52','C53'):
                direct_value = value(p.rows[row],pt)
                assembled = sum((value(c,pt)*(k0**2)**int(j)*b0**int(e)
                                 for (j,e),c in K_form(p.rows[row]).items()),Q(0))
                assert direct_value==assembled
                digest.update(f'{row}={direct_value}\n'.encode())
            for name,test in raw.items():
                y = sum((value(z,pt)*value(slots.get(key,ZERO),pt)
                         for key,z in ad.weights(name).items()),Q(0))
                assert y==value(test,pt)==value(expected[name],pt)
                digest.update(f'{name}={y}\n'.encode())
            cases += 1
    print('  rational cases',cases,'branches',types,'turns and both signs; sha256',digest.hexdigest())


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    raw = raw_lean()
    for a in (1,2):
        print('Type',a)
        p = r.Lean(a,c03=False).run()
        forces = ad.forcing(p,p.shape[4])
        slots = check_direct(a,p,forces,raw)
        rational(a,p,slots,r.tests(a,p.rows))
    print('PASS. Raw orthonormal contraction, actual pre- and post-free solves and rational specializations.')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
