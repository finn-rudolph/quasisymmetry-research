"""Leading velocity equations when the Frenet positions (t,c,d) are constrained.

Case 'curve' uses y=Dt/t and an entire one-dimensional velocity fiber at a fixed
point. Case 'surface' uses velocity in q=cd with Dt=0 on a dominant two-velocity
fiber over (t,q). This program reads raw, unreduced hierarchy rows.
"""
from pathlib import Path
import argparse
import sys

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'X73'))
from pole_symbols import RESIDUALS, PARAMS, initial


def cylinder(rows,curve=False):
    """Assume c is algebraic in t, d and both base velocities free on the surface."""
    names = ('t','ti','c','ci','d','y','w','delta')+tuple(f'c{i}' for i in range(1,9))+tuple(sorted(PARAMS))+('d0','dR')
    ring = fmpq_mpoly_ctx.get(names)
    vs = dict(zip(names,ring.gens()))
    t,ti,c,ci,d,y,w,delta = ring.gens()[:8]
    def reduce(poly):
        raw={}
        for ex,co in poly.terms():
            e=list(ex)
            for j in (0,2):
                n=min(e[j],e[j+1]);e[j]-=n;e[j+1]-=n
            e=tuple(e)
            raw[e]=raw.get(e,0)+co
        return ring.from_dict(raw)
    if curve:
        d=vs['d0']+vs['dR']*ti
        w=-vs['dR']*ti*y
        for i in range(1,9):vs[f'c{i}']=ring.constant(0)
    a=c+d-delta*t*fmpq(1,2)-y*fmpq(1,2)
    ab=a+delta*t
    rot=2*(a-2*c)
    dy=2*(y*vs['c1']+w-delta*t*y*fmpq(1,2)-vs['hF']+a*a+2*delta*t*c)
    dw=ring.constant(0)
    def D(f):
        val=(f.derivative(0)*t-f.derivative(1)*ti)*y
        val+=(f.derivative(2)-f.derivative(3)*ci**2)*vs['c1']*y
        val+=f.derivative(4)*w+f.derivative(5)*dy+f.derivative(6)*dw
        for j in range(1,8):
            val+=f.derivative(7+j)*vs[f'c{j+1}']*y
        return reduce(val)
    env=dict(vs,K0=ring.constant(1),Kb0=ti,u0=ring.constant(1),ub0=t,g0=a,gb0=reduce(ab*ti),Q0=t*c,Qb0=ti*d)
    def jets(n):
        for j in range(1,n+1):
            for key,sign in [('Q',1),('Qb',-1)]:
                f=env[key+str(j-1)]
                env[key+str(j)]=reduce(D(f)+sign*rot*f)
    def row(name):
        total=ring.constant(0)
        for num,den,mon in RESIDUALS[name]:
            val=ring.constant(fmpq(num,den))
            for key,e in mon:
                if key=='I':
                    assert e%2 == int('_W' in name)
                    val*=(-1)**(e//2)
                else:
                    val*=env[key]**e
            total+=val
        return reduce(total)
    if not curve:
        jets(2)
        c30=row('C3')
        dw=reduce(-t*ci*c30*fmpq(1,8))
        print('D(w) degree in w',dw.degrees()[6], 'terms',len(dw),flush=True)
        jets(2)
        assert not row('C3')
    jets(max(int(v[2:] if v.startswith('Qb') else v[1:]) for name in rows for _,_,mon in RESIDUALS[name] for v,e in mon if v.startswith('Q')))
    for name in rows:
        pol=row(name)
        if curve:
            coefs={}
            for ex,co in pol.terms():
                key=(ex[0]-ex[1],ex[5]);e=list(ex);e[0]=e[1]=e[5]=0
                coefs.setdefault(key,{})[tuple(e)]=co
            for key in sorted(coefs):
                if len(coefs[key])>70:continue
                expr=sp.sympify(str(ring.from_dict(coefs[key])).replace('^','**')).subs({'ci':1/sp.Symbol('c')})
                print(name,'[t^%s y^%s]' % key,sp.factor(expr),flush=True)
            if name=='C3':
                assert ring.from_dict(coefs[(1,0)])==-4*vs['c']*vs['d0']*delta**2
            if name=='L4_W11':
                assert ring.from_dict(coefs[(-2,2)])==72*vs['c']*vs['dR']**2
            continue
        degree=pol.degrees()[6]
        for z in range(degree,max(degree-2,-1),-1):
            top={}
            for ex,co in pol.terms():
                if ex[6]!=z:continue
                e=list(ex);e[6]=0;top[tuple(e)]=co
            expr=sp.sympify(str(ring.from_dict(top)).replace('^','**')).subs({'ti':1/sp.Symbol('t'),'ci':1/sp.Symbol('c')})
            if name=='L4_W11' and z in (1,2):
                cx,c1x,dx=sp.symbols('c c1 d')
                if z==2:assert sp.expand(expr-64*(cx+2*c1x))==0
                else:assert sp.expand(expr).coeff(dx,2).subs(c1x,-cx/2).expand()==-392*cx
            if len(top)<200:
                print(name,'[w^',z,']',sp.factor(expr),flush=True)
            else:
                print(name,'[w^',z,']',len(top),'terms; y=0:',sp.factor(expr.subs('y',0)),flush=True)


def main(kind):
    weights = {x:0 for x in PARAMS}
    values = {x:sp.Symbol(x) for x in PARAMS}
    t,c,d,q,delta = sp.symbols('t c d q delta',nonzero=True)
    values.update(I=sp.I,K0=1,Kb0=1/t,u0=1,ub0=t)
    weights.update({x:0 for x in values})
    if kind == 'curve':
        weights.update(g0=1,gb0=1)
        values.update(g0=-sp.Rational(1,2),gb0=-1/(2*t))
        # cj, dj denote E^j(c),E^j(d), E=t d/dt.
        cs = (c,)+sp.symbols('c1:8')
        ds = (d,)+sp.symbols('d1:8')
        for name,seq,fr in [('Q',cs,t),('Qb',ds,1/t)]:
            val=seq[0]
            for j in range(7):
                weights[name+str(j)] = j
                values[name+str(j)] = fr*val
                val=sp.expand(sum(val.diff(seq[i])*seq[i+1] for i in range(j+1))+sp.Rational(j,2)*val)
    else:
        # Along this homogeneous velocity ray the parameter is q=cd itself.
        # hj = (q*d/dq)^j(q*c_q/c); d=q/c.
        h=sp.symbols('h0:8')
        center = c+q/c
        values.update(g0=center-delta*t/2, gb0=(center+delta*t/2)/t)
        weights.update(g0=0,gb0=0)
        for name,slope,fr in [('Q',h[0],t*c),('Qb',1-h[0],q/(t*c))]:
            val=sp.Integer(1)
            for j in range(7):
                weights[name+str(j)] = j
                values[name+str(j)] = fr*val/q**j
                val=sp.expand(sum(val.diff(h[i])*h[i+1] for i in range(j))+(slope-j)*val)
    for name,terms in RESIDUALS.items():
        top,n,co,pars=initial(terms,weights,values)
        print(name,top,n,pars,co,flush=True)
        if kind=='curve' and name in ('C3','L4_W11'):
            def E(f):return sum(f.diff(seq[i])*seq[i+1] for seq in (cs,ds) for i in range(7))
            if name=='C3':
                expected=(8*E(E(c*d))+2*E(c*d)+(1-values['omF']/4)/t)/t
            else:
                L=c*E(d)-d*E(c)
                expected=-4*sp.I*(4*E(E(L))+11*E(L)+7*L)
            assert sp.expand(co-expected)==0
        if kind=='surface' and name in ('L4_W11','L4_H03'):
            if name=='L4_W11':
                assert sp.expand(co+32*sp.I*(h[1]-h[2])/q**2)==0
            else:
                reduced=co.subs({h[2]:h[1],h[3]:h[1]})
                assert sp.expand(reduced+8*t**2*(h[0]-h[1])*(h[0]-h[1]-1)/(3*q**3))==0


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind',choices=('curve','surface','cylinder','affine'))
    p.add_argument('rows',nargs='*',default=['L4_W11'])
    opts=p.parse_args()
    if opts.kind in ('cylinder','affine'):cylinder(opts.rows or ['L4_W11'],opts.kind=='affine')
    else:main(opts.kind)
