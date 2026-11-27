# Last updated 2026-11-27 04:08 by X47
"""Compatibility on the exact artificial divisor P=0 of the z=1/24 P/h pole chart."""
import argparse
from functools import reduce

from flint import fmpq, fmpq_mpoly_ctx
from structure import polynomials
from qslib import singular

P_PRIME=65521

def run(path):
    _,R,fs=polynomials(path)
    x,z,w,h,s,a=R.gens()
    P=768*z**3*s+64*z*s**2*a-256*z*w*s+16*z**2*a-2*s**2*a+3*s*a**2+8*w*s-2*z*a
    U=[f.subs({'h':0})/P for f in fs]
    V=[f.derivative(3).subs({'h':0}) for f in fs]
    T=fmpq_mpoly_ctx.get(('x','z','s','a'),ordering='degrevlex')
    X,Z,S,A=T.gens()
    c=fmpq(1,24)
    def eliminate_w(f,d):
        w_coef=8*S*(1-32*Z)
        w_const=768*Z**3*S+64*Z*S**2*A+16*Z**2*A-2*S**2*A+3*S*A**2-2*Z*A
        pieces={}
        for (x,z,w,h,s,a),q in f.terms():
            assert h==0
            pieces.setdefault(int(w),{})[x,z,s,a]=q
        return sum((T.from_dict(coeff)*(-w_const)**i*w_coef**(d-i)
                    for i,coeff in pieces.items()),T.constant(0))
    W=[max(u.degrees()[2],v.degrees()[2]) for u,v in zip(U,V)]
    UU=[eliminate_w(u,d) for u,d in zip(U,W)]
    VV=[eliminate_w(v,d) for v,d in zip(V,W)]
    comp=[UU[i]*VV[0]-UU[0]*VV[i] for i in range(1,len(UU))]
    nonzero=[f for f in comp if f]
    G=reduce(lambda a,b:a.gcd(b),nonzero)
    print('compatibility lengths after w pivot',list(map(len,comp)),flush=True)
    print('exact common gcd factors',[(str(q) if len(q)<18 else (len(q),q.degrees()),e)
                                    for q,e in G.factor()[1]],flush=True)
    E=G
    units=(S,Z,8*Z-1,32*Z-1)
    for unit in units:
        while not E%unit:E=E/unit
    lc=E.leading_coefficient()
    assert int(lc.p)%P_PRIME and int(lc.q)%P_PRIME
    E=E/lc
    assert all(int(q.q)%P_PRIME for f in [E]+UU+VV+[f/E for f in nonzero] for q in f.coeffs())
    B=fmpq_mpoly_ctx.get(('x','s'),ordering='degrevlex')
    x0,s0=B.gens()
    def graph(f):
        f=f.subs({'z':c})
        d=max((m[3] for m in f.monoms()),default=0)
        return sum((q*x0**m[0]*s0**(m[2]+d-m[3])*fmpq(-1,27)**m[3]
                    for m,q in f.terms()),B.constant(0))
    assert not graph(E)
    val=graph(VV[0])
    ea=graph(E.derivative(3))
    def factor(f):
        return [(str(q) if len(q)<16 else (len(q),q.degrees()),e) for q,e in f.factor()[1]]
    print('P=0 divisor E terms and degrees',len(E),E.degrees(),flush=True)
    print('V0 on graph factors',factor(val),flush=True)
    print('Ea on graph factors',factor(ea),flush=True)
    assert val and ea
    K=46656*x0*s0**3-68688*s0**4+1944*x0*s0-2874*s0**2+289
    def strip_s(q):
        return q/s0**q.term_content().monoms()[0][1] if q else q
    for f in (val,ea):
        unit=strip_s(f)/K
        assert unit.is_constant()
        scalar=unit.leading_coefficient()
        assert int(scalar.p)%P_PRIME and int(scalar.q)%P_PRIME
    all_v=[i for i,f in enumerate(VV) if not graph(f)%K]
    ez=graph(E.derivative(1))
    print('V rows on graph divisible by K',all_v,'of',len(VV),flush=True)
    print('Ez at graph divisible by K',not ez%K,'size',len(ez),flush=True)
    assert not UU[0].subs({'z':c})
    d=graph(UU[0].derivative(1))
    assert strip_s(d).is_constant()
    d=strip_s(d).leading_coefficient()
    assert int(d.p)%P_PRIME and int(d.q)%P_PRIME
    tests=[strip_s(f) for f in (val,ea)]
    vs=['x','s','iv']
    sc=[singular.ring(P_PRIME,vs),singular.ideal(tests,char=P_PRIME),
        'ideal G=std(I),iv*s-1;G=std(G);',
        singular.emit('intersection_dimension','dim(G)'),
        singular.emit('intersection_basis_first','string(G[1])')]
    check=singular.run('\n'.join(sc),timeout=10,max_rss_gb=0.25,cores='4-7')
    print(check.summary(),check.values if check.ok else check.reason,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('rows');run(parser.parse_args().rows)
