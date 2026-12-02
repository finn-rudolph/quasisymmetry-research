"""Constant curvature branch at one fixed t, delta, and seven constants.

On the section use the jet of a=g/K as the single unknown function. This is
a separate necessary system, not a generic t slice of moving-curvature data.
"""
import argparse
from flint import nmod_mpoly_ctx
from r4_mod import Model
from verify_r4 import load_terms
from torus_r4 import solve


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--seed',type=int,default=64)
    ap.add_argument('--t',type=int,default=65233)
    ap.add_argument('--killing',action='store_true')
    ap.add_argument('--k',type=int,default=4)
    ap.add_argument('--fix-a',type=int)
    ap.add_argument('--seconds',type=int,default=140)
    ap.add_argument('--mib',type=int,default=500)
    ap.add_argument('--threads',type=int,default=1)
    args=ap.parse_args()
    m=Model(args.prime,args.seed,args.killing)
    p,t,h,delta=m.p,args.t%args.prime,m.params['hF'],m.delta
    names=('a','x','y','n','m')
    ring=nmod_mpoly_ctx.get(names,modulus=p)
    a,x,y,n,mm=ring.gens()
    def der(f):
        return sum((f.derivative(i)*ring.gen(i+1) for i in range(4)),ring.constant(0))
    b=a+delta*t
    ih=pow(2*delta*t,-1,p)
    c=(h-a*a-x)*ih
    d=(b*b-h+x)*ih
    A=a-2*c
    env={'K0':1,'Kb0':pow(t,-1,p),'g0':a,'gb0':b*pow(t,-1,p),
         'u0':1,'ub0':t,**m.params,'I':m.i}
    q=c*t;qb=d*pow(t,-1,p)
    for j in range(4):
        env['Q'+str(j)]=q;env['Qb'+str(j)]=qb
        q,qb=der(q)+2*A*q,der(qb)-2*A*qb
    def get(label):
        out=ring.constant(0)
        for coeff,fac in load_terms(label,p):
            term=ring.constant(coeff%p)
            for v,e in fac:
                term*=env[v]**e
            out+=term
        return out
    C3,w=get('C3'),get('w11')
    l=C3.derivative('n')
    r=C3-l*n
    assert r.degrees()[3:]==(0,0) and l and l.degrees()[2:]==(0,0,0)
    assert (l//(c-d)).is_constant() and not (l%(c-d))
    sub=nmod_mpoly_ctx.get(('a','x','y'),modulus=p)
    aa,xx,yy=sub.gens()
    # On c=d identically, x=H(a). Check C3 on the uniquely determined jets.
    H=h-(a*a+b*b)*pow(2,-1,p)
    hy=H.derivative('a')*H
    hn=hy.derivative('a')*H
    univ=C3.compose(a,H,hy,hn,ring.constant(0))
    print('p,t,delta',p,t,delta,'c=d branch C3 degree',univ.degrees(),flush=True)
    assert univ and univ.degrees()[1:]==(0,0,0,0) and univ.degrees()[0]<p
    r,l,c,d=(z.project_to_context(sub) for z in (r,l,c,d))
    vec=(l*xx,l*yy,-r)
    def Y(f):
        return sum((f.derivative(i)*v for i,v in enumerate(vec)),sub.constant(0))
    # a'''=-r/l, a''''=(-Y(r) l + r Y(l))/l^3
    n4=r*Y(l)-l*Y(r)
    j3=-r
    denom=max(e[3]+3*e[4] for e,_ in w.terms())
    polys=[]
    f=sub.constant(0)
    for (ea,ex,ey,en,em),cf in w.terms():
        mon=sub.term(coeff=int(cf),exp_vec=(ea,ex,ey))
        f.iadd(mon*j3**en*n4**em*l**(denom-en-3*em))
    for k in range(args.k):
        if k:
            f=Y(f)
        # Replacing a residual by its product with a localized unit before
        # differentiation yields the same flag of prolonged ideals.
        for unit in (c,d,l,xx):
            while f and not f%unit:
                f//=unit
        assert f
        polys.append(f)
    guard=c*d*l*xx
    if args.fix_a is not None:
        polys=[f.subs({'a':args.fix_a}) for f in polys]
        guard=guard.subs({'a':args.fix_a})
        coords=['x','y','z']
    else:
        coords=['a','x','y','z']
    out=nmod_mpoly_ctx.get(tuple(coords),modulus=p)
    ps=[out.gen(len(coords)-1)*guard.project_to_context(out)-1]+[f.project_to_context(out) for f in polys]
    print('c!=d and x!=0 guarded equations (terms,degree)',[(len(f),f.total_degree()) for f in ps],flush=True)
    unit=solve(coords,ps,p,args.threads,args.seconds,args.mib,1,'f4')
    if (p,t,delta,args.k,args.fix_a)==(65537,65233,19325,5,None):
        assert unit


if __name__=='__main__':
    main()
