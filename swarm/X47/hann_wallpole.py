# Last updated 2026-11-27 06:29 by X47
"""Exact graph restrictions for the remaining P/h pole at z=1/24."""
import argparse
from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular
from structure import polynomials

P_PRIME=65521

def test(path):
    _,R,fs=polynomials(path)
    x,z,w,h,s,a=R.gens()
    P=768*z**3*s+64*z*s**2*a-256*z*w*s+16*z**2*a-2*s**2*a+3*s*a**2+8*w*s-2*z*a
    c=fmpq(1,24)
    U=[f.subs({'h':0})/P for f in fs]
    V=[f.derivative(3).subs({'h':0}) for f in fs]
    assert all(int(q.q)%P_PRIME for f in U+V for q in f.coeffs())
    T=fmpq_mpoly_ctx.get(('x','s'),ordering='degrevlex')
    X,S=T.gens()
    def on_graph(f):
        fs0=f.subs({'z':c})
        d=max((2*m[2]+m[5] for m in fs0.monoms()),default=0)
        return sum((q*X**m[0]*S**(m[4]+d-2*m[2]-m[5])*
                    (1+5*S**2)**m[2]*fmpq(1,432)**m[2]*fmpq(-1,27)**m[5]
                    for m,q in fs0.terms()),T.constant(0)),int(d)
    assert all(not on_graph(f)[0] for f in U)
    checks=[on_graph(f)[0] for f in V]
    zeros=[i for i,f in enumerate(checks) if not f]
    print('source indices in hfirst order for rows vanishing identically on the full pole chart graph',zeros,flush=True)
    print('h-coefficient restrictions, terms',list(map(len,checks)),flush=True)
    sc=[singular.ring(P_PRIME,['x','s','iv']),singular.ideal(checks,char=P_PRIME),
        'ideal J=I,iv*s-1;option(redSB);ideal B=std(J);',
        singular.emit('finite_ratio_graph_dim','dim(B)'),
        singular.emit('finite_ratio_graph_length','vdim(B)'),
        singular.emit('finite_ratio_graph_basis','string(B)')]
    g=singular.run('\n'.join(sc),timeout=10,max_rss_gb=0.15,cores='4-7')
    print('finite ratio on the graph',g.summary(),g.values if g.ok else g.reason,flush=True)
    assert g.ok
    K=46656*X*S**3-68688*S**4+1944*X*S-2874*S**2+289
    factor=checks[0]/K
    assert factor and len(factor)==1 and not factor.degrees()[0]
    scalar=factor.leading_coefficient()
    assert int(scalar.p)%P_PRIME and int(scalar.q)%P_PRIME
    A=K.derivative(0);C=K-A*X
    from functools import reduce
    assert not C.degrees()[0] and C.gcd(A).is_constant()
    # At K=0 with s a unit, the x coefficient can only vanish at 24s^2+1=0.
    # There C is 579/2, which is a p-unit.
    assert C % (24*S**2+1)==fmpq(579,2)
    projected=[]
    for f in checks:
        if not f:continue
        n=int(f.degrees()[0])
        q=sum((T.from_dict({(0,m[1]):c for m,c in f.terms() if m[0]==j})*(-C)**j*A**(n-j)
               for j in range(n+1)),T.constant(0))
        assert all(int(c.q)%P_PRIME for c in q.coeffs())
        if q:
            for u in [S,24*S**2+1]:
                while not q%u:q=q/u
            projected.append(q)
    exact=reduce(lambda a,b:a.gcd(b),projected)
    print('finite ratio graph after exact x elimination, univariate gcd',exact.factor(),flush=True)
    # At d=0 the p-integral pole equations vanish identically on the graph.
    # Their normal variables are z-c, w-w0(s), a-a0(s) and d=h/P.
    from itertools import combinations
    M=[]
    scales=[]
    for i in range(len(U)):
        entries=[on_graph(U[i].derivative(j)) for j in (1,2,5)]+[on_graph(V[i])]
        d=max(degree for _,degree in entries)
        scales.append(d)
        M.append([G*S**(d-degree) for G,degree in entries])
    def det(A):
        if len(A)==1:return A[0][0]
        return sum(((-1)**j*v*det([r[:j]+r[j+1:] for r in A[1:]])
                    for j,v in enumerate(A[0]) if v),T.constant(0))
    minors={}
    for rows in combinations(M,4):
        q=det(rows)
        if q:
            e=q.term_content().monoms()[0][1]
            q=q/S**e
            minors[str(q)]=q
    print('nonzero exact normal 4x4 minors after stripping s powers',len(minors),flush=True)
    assert all(int(c.q)%P_PRIME for f in minors.values() for c in f.coeffs())
    print('of these, nonzero mod p',sum(any(int(c.p)%P_PRIME for c in f.coeffs()) for f in minors.values()),flush=True)
    triples=[]
    for ids in combinations(range(len(M)),3):
        q=det([M[i][:3] for i in ids])
        if q:
            exp=q.term_content().monoms()[0][1]
            triples.append((len(q),ids,q/S**exp))
    n,ids,pivot=min(triples,key=lambda t:(t[0],t[1]))
    print('smallest exact 3x3 pivot in z,w,a',ids,'after removing s powers',str(pivot)[:700],flush=True)
    # Regular pivot gives the first Taylor coefficient of (z-c,w-w0,a-a0) in d.
    def cramer(matrix,right):
        D=det(matrix)
        assert D
        return D,[det([row[:j]+[t]+row[j+1:] for row,t in zip(matrix,right)]) for j in range(3)]
    D,linear=cramer([M[i][:3] for i in ids],[-M[i][3] for i in ids])
    assert len(D)==1 and int(D.leading_coefficient().p)%P_PRIME and int(D.leading_coefficient().q)%P_PRIME
    assert all(sum((v*u for v,u in zip(row,linear)),T.constant(0))+D*row[3]==0 for row in M)
    # Compute s^l * D^2 times the quadratic residual of U+d*V0 along the first lift.
    next_matrix=[]
    quadratic=[]
    z_wa=(1,2,5)
    for i in range(len(U)):
        taylor=[]
        for j,v in enumerate(z_wa):
            G,e=on_graph(V[i].derivative(v))
            taylor.append((G*D*linear[j],e))
            for k,t in enumerate(z_wa):
                G,e=on_graph(U[i].derivative(v).derivative(t))
                taylor.append((G*linear[j]*linear[k]/2,e))
        scale=max([scales[i]]+[e for G,e in taylor if G])
        next_matrix.append([c*S**(scale-scales[i]) for c in M[i][:3]])
        quadratic.append(sum((G*S**(scale-e) for G,e in taylor if G),T.constant(0)))
    D2,correction=cramer([next_matrix[i] for i in ids],[-quadratic[i] for i in ids])
    assert len(D2)==1 and int(D2.leading_coefficient().p)%P_PRIME and int(D2.leading_coefficient().q)%P_PRIME
    obstructions={}
    for row,b in zip(next_matrix,quadratic):
        r=D2*b+sum((c*v for c,v in zip(row,correction)),T.constant(0))
        if not r:continue
        r=r/S**r.term_content().monoms()[0][1]
        lc=r.leading_coefficient()
        if int(lc.p)%P_PRIME:
            r=r/lc
        obstructions[str(r)]=r
    P_taylor=[]
    P_quad=[]
    for j,v in enumerate(z_wa):
        G,e=on_graph(P.derivative(v))
        P_taylor.append((G*linear[j],e))
        P_quad.append((G*correction[j],e))
        for k,t in enumerate(z_wa):
            G,e=on_graph(P.derivative(v).derivative(t))
            P_quad.append((G*D2*linear[j]*linear[k]/2,e))
    def diagnostic(entries):
        m=max(degree for _,degree in entries)
        f=sum((G*S**(m-e) for G,e in entries),T.constant(0))
        return str(f/S**f.term_content().monoms()[0][1]) if f else '0'
    print('scaled P along pivot root at orders d,d^2',diagnostic(P_taylor),diagnostic(P_quad),flush=True)
    print('quadratic compatibility on graph',len(obstructions),'equations, lengths',sorted(map(len,obstructions.values())),flush=True)
    assert all(int(c.q)%P_PRIME for f in obstructions.values() for c in f.coeffs())
    if obstructions:
        sc=[singular.ring(P_PRIME,['x','s','iv']),singular.ideal(list(obstructions.values()),char=P_PRIME),
            'ideal J=I,iv*s-1;ideal B=std(J);',singular.emit('dim','dim(B)'),
            singular.emit('size','size(B)'),singular.emit('first','string(B[1])')]
        ans=singular.run('\n'.join(sc),timeout=10,max_rss_gb=0.25,cores='4-7')
        print(ans.summary(),ans.values if ans.ok else ans.reason,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('rows');test(p.parse_args().rows)
