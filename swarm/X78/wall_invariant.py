"""Stationary square-root wall, including derivatives tangent to the residue divisor."""
import argparse
from functools import lru_cache
import sympy as sp
from square_wall import initial,solve_tp
from qslib import singular

B,L,P,u,v=sp.symbols('B L P u v')
u1,v1=sp.symbols('du dv')

def num(f):return sp.fraction(sp.factor(f))[0]
def code(f):return str(f).replace('**','^')
def make():
    rows=initial();C,W,M,N=[rows[k] for k in ('C3','L4_W11','W30','W31')]
    det,fu,fv=solve_tp(W,M,u,v)
    assert sp.expand(det+B*(B-4)*(B-1))==0
    scale=4*B*(B-4)*(B-1)
    rhs=[sp.expand(B*(2*P-L)*scale),sp.cancel(fu*scale),sp.cancel(fv*scale)]
    def D(f):return sum(sp.diff(f,z)*dz for z,dz in zip((B,L,P),rhs))
    ret=lambda f:sp.cancel(f.subs({u:fu,v:fv},simultaneous=True))
    N0=num(ret(N.subs({u1:D(fu)/scale,v1:D(fv)/scale})))
    factors=[f for f,k in sp.factor_list(N0)[1] if f.has(L,P)]
    factors.sort(key=lambda f:sp.Poly(f,L,P).total_degree())
    assert [sp.Poly(f,L,P).total_degree() for f in factors]==[1,2]
    C0=ret(C)
    dc=num(D(C0))
    assert not dc.free_symbols-{B,L,P}
    return rows,D,rhs,factors,dc

def run(branch,p=0,steps=2):
    rows,D,rhs,nf,dc=make()
    if branch=='exceptional':
        for b in (1,4):
            fix={B:b,P:L/2,v:u/2,v1:u1/2}
            out={n:sp.factor(f.subs(fix,simultaneous=True)) for n,f in rows.items()}
            print('B',b,'wall identities',out,flush=True)
        return
    if branch=='stationary':
        # B prime is zero, which forces P=L/2; its derivative forces 2v-u=0.
        con=sp.factor((2*rhs[2]-rhs[1]).subs(P,L/2))
        print('stationary compatibility',con,flush=True)
        print('stationary velocity',sp.factor(rhs[1].subs(P,L/2)),flush=True)
        for j,f in enumerate(nf):print('stationary N',j,sp.factor(f.subs(P,L/2)),flush=True)
        print('stationary DC',sp.factor(dc.subs(P,L/2)),flush=True)
        return
    f=nf[int(branch)-1]
    # Differentiate polynomial identities in the full state ring first,
    # then treat the freely varying B as a coefficient.
    names=('B','L','P')
    body=singular.ring(p,names)+'\n'
    body+='poly f='+code(f)+'; poly C='+code(dc)+'; ideal rhs='+','.join(code(r) for r in rhs)+';\n'
    body+='proc D(poly f){return(diff(f,B)*rhs[1]+diff(f,L)*rhs[2]+diff(f,P)*rhs[3]);}\n'
    body+='ideal I=f,C; poly fn=f; poly cn=C;\n'
    for j in range(steps):
        body+='fn=D(fn);cn=D(cn);I=I,fn,cn;\n'
    body+='ring Q=('+str(p)+',B),(L,P),dp; short=0; map ep=r,B,L,P; ideal J=ep(I);\n'
    body+='option(redSB);ideal G=std(J);\n'
    body+=singular.emit('dim','dim(G)')+'\n'+singular.emit('size','size(G)')+'\n'
    body+='int i;for(i=1;i<=size(G);i++){print("BASIS "+string(G[i]));}'
    ret=singular.run(body,timeout=120,max_rss_gb=2)
    print(ret.summary(),flush=True)
    if not ret.ok:print(ret.error_lines[:5]);raise SystemExit(3)
    print(ret.values,[s for s in ret.output.splitlines() if s.startswith('BASIS')],flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('branch',choices=['1','2','stationary','exceptional'])
    ap.add_argument('--prime',type=int,default=0);ap.add_argument('--steps',type=int,default=1)
    a=ap.parse_args();run(a.branch,a.prime,a.steps)
