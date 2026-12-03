"""Projective fibers in the four velocities of the full fixed-profile hierarchy.

First take X73's state scaling at fixed delta. Taylor integrate in the Bishop
frame over a polynomial ring. Homogenize each output by its full velocity
degree before taking a hyperplane or the affine chart. z^2 = J/(Q0*Qb0).
"""
from functools import lru_cache
from math import factorial
from pathlib import Path
import argparse
import sys

from flint import nmod_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X73"))
sys.path.insert(0, str(HERE.parents[1]))
from fiber_rank import principal_part, rt
from qslib import singular


class Taylor:
    def __init__(self, state, ring, prime, params):
        self.state = state
        self.ring = ring
        self.prime = prime
        self.params = params

    @lru_cache(None)
    def product(self, factors, order):
        if not factors:
            return self.ring.constant(int(order == 0))
        if len(factors) == 1:
            return self.state[factors[0]][order]
        var, rest = factors[0], factors[1:]
        return sum((self.state[var][j] * self.product(rest, order-j)
                    for j in range(order+1)), self.ring.constant(0))

    def prepare(self, terms, imaginary):
        out = []
        for num, den, mon in terms:
            co = num*pow(den, -1, self.prime) % self.prime
            factors = []
            for var, e in mon:
                if var == 'I':
                    co = co*pow(imaginary, e, self.prime) % self.prime
                elif var in self.params:
                    co = co*pow(self.params[var],e,self.prime) % self.prime
                else:
                    factors.extend([var]*e)
            if co:
                out.append((tuple(factors), co))
        return out

    def evaluate(self, terms, order):
        return sum((self.product(m, order)*c for m, c in terms), self.ring.constant(0))


def velocity_degree(terms):
    def wt(k):
        if k in ('g0','gb0'):
            return 1
        if k=='J':
            return 2
        if k.startswith(('Q','Qb')):
            return int(k.lstrip('Qb'))
        return 0
    return max(sum(wt(k)*e for k,e in mon) for _, _, mon in terms)


def calculate(prime, n, positions, full=False):
    from sympy import sqrt_mod
    i = int(sqrt_mod(-1, prime))
    inv = lambda v: pow(v % prime, -1, prime)
    sring=nmod_mpoly_ctx.get(('a','u','v','z'),modulus=prime)
    a,u,v,z=sring.gens()
    t,c,d=positions
    init=(1, inv(t), a, a*inv(t)+1, t*c, d*inv(t), t*c*u,
          d*inv(t)*v, c*d*z*z)
    state={k:[x if hasattr(x,'context') else sring.constant(x)] for k,x in zip(rt.STATE,init)}
    units=dict(u0='K0',ub0='Kb0',q0='Q0',qb0='Qb0')
    flow, rows=principal_part(rt.DATA,rt.RES)
    params=dict.fromkeys([*rt.CONSTS4,*rt.NEW,'hFFF'],0)
    if full:
        params={v:7+3*j for j,v in enumerate(params)}
        flow={key:rt.DATA[key] for key in flow}
        rows={key:rt.RES[key] for key in rows}
    ts=Taylor(state,sring,prime,params)
    eq={k:ts.prepare(row,i) for k,row in flow.items()}
    for yat in range(n+7):
        for unit,k in units.items():
            if yat==0:
                state[unit]=[sring.constant(inv(int(state[k][0].to_dict()[(0,0,0,0)])))]
            else:
                total=sum((state[k][b]*state[unit][yat-b] for b in range(1,yat+1)),sring.constant(0))
                state[unit].append(-total*state[unit][0])
        if yat==n+6:
            break
        q2,qb2,im3=(ts.evaluate(eq[k],yat) for k in ('Q2','Qb2','ImQQ3'))
        state.setdefault('Q2',[]).append(q2)
        state.setdefault('Qb2',[]).append(qb2)
        pr=lambda *f: ts.product(tuple(f),yat)
        rhs=(pr('g0')-2*pr('Kb0','Q0'), pr('gb0')-2*pr('K0','Qb0'),
             params['hF']*pr('K0')-2*pr('gb0','Q0'),params['hF']*pr('Kb0')-2*pr('g0','Qb0'),pr('Q1'),pr('Qb1'),q2,qb2,
             (pr('Q2','Qb1')-pr('Qb2','Q1'))*inv(2*i)+im3)
        for k,val in zip(rt.STATE,rhs):
            state[k].append(val*inv(yat+1))
    for base in ('Q','Qb'):
        for j in range(2,7):
            vals=[state[base+'0'][k+j]*(factorial(k+j)//factorial(k)) for k in range(n+1)]
            if j==2:
                assert vals==state[base+'2'][:n+1]
            state[base+str(j)]=vals
    main={k:(row,rt.RES[k]) for k,row in rows.items()}
    main['Xi']=(flow['Xi'],rt.DATA['Xi'])
    ring=nmod_mpoly_ctx.get(('a','u','v','z','h'),modulus=prime)
    pol=[]
    for name,(selected,full) in main.items():
        inp=ts.prepare(selected,i)
        maxdeg=velocity_degree(full)
        for j in range(n+1):
            f=ts.evaluate(inp,j)
            if name=='Xi' and j==0:
                f-=params['hFFF']
            assert all(sum(e)<=maxdeg+j for e,co in f.terms())
            g=ring.from_dict({(*e,maxdeg+j-sum(e)):int(co) for e,co in f.terms()})
            pol.append(g)
            print(name,j,'degree',maxdeg+j,'terms',len(g),flush=True)
    return ring,pol,i


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--order',type=int,default=2)
    ap.add_argument('--positions',type=int,nargs=3,default=(1,3,5))
    ap.add_argument('--full',action='store_true')
    args=ap.parse_args()
    ring,pol,i=calculate(args.prime,args.order,args.positions,args.full)
    names=ring.names()
    src=singular.ring(args.prime,names)+'\n'+singular.ideal(pol,variables=names,char=args.prime)+'\n'
    src+='ideal G=std(I); ideal A=I,h-1; ideal B=I,h; ideal Bg=std(B);\n'
    for label, expr in [('cone','dim(G)'),('affine','dim(std(A))'),('boundary','dim(Bg)')]:
        src+=singular.emit(label,expr)+'\n'
    src+=singular.emit('hilb_full','hilb(G,2)')+'\n'+singular.emit('hilb_boundary','hilb(Bg,2)')+'\n'
    src+='ideal L=I,a+2*u+v+3*z-7*h,u-1; ideal Lb=L,h;\n'
    src+=singular.emit('slice','vdim(std(L))')+'\n'+singular.emit('boundary_slice','vdim(std(Lb))')+'\n'
    src+='ideal U=h,a,('+str(i)+'*z^2-u*(u+v))*('+str(i)+'*z^2+v*(u+v)); ideal GU=std(U);\n'
    src+=singular.emit('contains_full_conics','size(reduce(I,GU))')+'\n'
    res=singular.run(src,timeout=130,max_rss_gb=2)
    print(res.summary(),res.values,flush=True)
    if not res.ok:
        print(res.error_lines[:3],flush=True)
        raise SystemExit(3)
    assert res.values['cone']==res.values['boundary']=='2' and res.values['affine']=='-1'
    assert res.values['contains_full_conics']=='0' and res.values['slice']==res.values['boundary_slice']=='4'
    for label in ('hilb_full','hilb_boundary'):
        cf=list(map(int,res.values[label].split(',')))
        print(label,'linear coefficient',sum(cf),'constant term',sum((1-j)*v for j,v in enumerate(cf)),flush=True)


if __name__=='__main__':
    main()
