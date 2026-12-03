"""The Greek constants are recovered fibrewise, with all four velocities free."""
import argparse
from collections import defaultdict
from hashlib import sha256
from itertools import permutations
from math import factorial
from pathlib import Path
from random import Random
import sys

from flint import nmod_mpoly_ctx
from sympy import sqrt_mod

HERE=Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'X75'))
from mixed_velocity import Taylor, rt
from qslib import msolve

POSITIONS=(2,3,5)
LOWER=(7,11,13,17,19,23,29)
NAMES=('a','u','v','e')


def sample(seed):
    if seed is None: return LOWER,POSITIONS
    rng=Random(seed)
    return tuple(rng.randrange(2,1001) for _ in range(7)),tuple(rng.randrange(2,1001) for _ in range(3))


def prefix(p,seed):
    return f'fibre_{p}' + (f'_s{seed}' if seed is not None else '')


def orbit(p, positions, lower, order=2, max_jet=8):
    i=int(sqrt_mod(-1,p))
    R=nmod_mpoly_ctx.get(NAMES,modulus=p)
    inv_unit=lambda f:R.constant(pow(int(f.leading_coefficient()),-1,p))
    return orbit_ring(R,p,i,positions,lower,order,max_jet,inv_unit)


def orbit_ring(R,p,i,positions,lower,order,max_jet,inv_unit):
    a,u,v,e=R.gens()[:4]
    inv=lambda x:pow(x%p,-1,p)
    t,c,d=(v if hasattr(v,'context') else R.constant(v) for v in positions)
    it=inv_unit(t)
    ini=(1,it,a,a*it+1,t*c,d*it,t*c*u,d*it*v,c*d*inv(i)*e)
    state={k:[x if hasattr(x,'context') else R.constant(x)] for k,x in zip(rt.STATE,ini)}
    params=dict(zip(rt.CONSTS4,lower))
    ts=Taylor(state,R,p,params)
    rhs_poly={k:ts.prepare(rt.DATA[k],i) for k in ('Q2','Qb2','ImQQ3')}
    zero=R.constant(0)
    for q in range(order+max_jet+1):
        for unit,key in dict(u0='K0',ub0='Kb0',q0='Q0',qb0='Qb0').items():
            if q==0:
                state[unit]=[inv_unit(state[key][0])]
            else:
                state[unit].append(-state[unit][0]*sum((state[key][j]*state[unit][q-j] for j in range(1,q+1)),zero))
        if q==order+max_jet: break
        q2,b2,im=(ts.evaluate(rhs_poly[k],q) for k in ('Q2','Qb2','ImQQ3'))
        state.setdefault('Q2',[]).append(q2)
        state.setdefault('Qb2',[]).append(b2)
        P=lambda *ks:ts.product(tuple(ks),q)
        rhs=(P('g0')-2*P('Kb0','Q0'),P('gb0')-2*P('K0','Qb0'),
             params['hF']*P('K0')-2*P('gb0','Q0'),params['hF']*P('Kb0')-2*P('g0','Qb0'),
             P('Q1'),P('Qb1'),q2,b2,(P('Q2','Qb1')-P('Qb2','Q1'))*inv(2*i)+im)
        for k,val in zip(rt.STATE,rhs): state[k].append(val*inv(q+1))
    for base in ('Q','Qb'):
        for j in range(2,max_jet+1):
            vals=[state[base+'0'][q+j]*(factorial(q+j)//factorial(q)) for q in range(order+1)]
            if j==2: assert vals==state[base+'2'][:order+1]
            state[base+str(j)]=vals
    return R,ts,i


def grouped(terms,ts,i,upper,order):
    """Taylor coefficients before substitution of frozen Xi, linear upper unknowns."""
    buckets=defaultdict(list)
    for n,d,mon in terms:
        factors=[]
        name=''
        xp=0
        for k,e in mon:
            if k in upper:
                assert not name and e==1,(k,mon)
                name=k
            elif k=='hFFF': xp=e
            else: factors.append((k,e))
        buckets[name,xp].append((n,d,factors))
    prepared={key:ts.prepare(terms,i) for key,terms in buckets.items()}
    return [{key:ts.evaluate(val,q) for key,val in prepared.items()} for q in range(order+1)]


def determinant(A):
    d=len(A)
    val=A[0][0].context().constant(0)
    for perm in permutations(range(d)):
        sign=(-1)**sum(perm[i]>perm[j] for j in range(d) for i in range(j))
        term=sign*A[0][perm[0]]
        for j in range(1,d): term=term*A[j][perm[j]]
        val+=term
    return val


def fibre(p,positions=POSITIONS,lower=LOWER,order=2,max_jet=8):
    R,ts,i=orbit(p,positions,lower,order,max_jet)
    data=recovery(R,ts,i,positions,lower)
    a=R.gens()[0]
    t,c,d=positions
    ga=lower[0]-a*a-2*t*c
    gb=lower[0]-(a+t)**2+2*t*d
    guard=ga*gb
    den=data['det']
    assert den and not den%guard and (den//guard).is_constant(),str(den)
    assert data['h4'][1]//den and (data['h4'][1]//den).is_constant()
    def clean_guard(f):
        while True:
            common=guard.gcd(f)
            if common.is_constant(): return f*pow(int(f.leading_coefficient()),-1,p)
            f=f//common
    data.update(G=[clean_guard(f) for f in data['rawG']],guard=guard)
    return data


def recovery(R,ts,i,positions,lower):
    p=ts.prime
    zero=R.constant(0)
    a=R.gens()[0]
    xi,dxi,d2xi=(ts.evaluate(ts.prepare(rt.DATA['Xi'],i),q) for q in range(3))
    names=('L5_W12','L5_W21','L5_H22')
    rows={}
    for label in names:
        parts=grouped(rt.RES[label],ts,i,rt.NEW,2 if 'W' in label else 1)
        for j,coefs in enumerate(parts):
            out={name:zero for name in ('',*rt.NEW)}
            for (name,xp),f in coefs.items(): out[name]=out[name]+f*xi**xp
            rows[label,j]=out
    keys=[(label,j) for j in (0,1) for label in names[:2]]
    A=[[rows[key][n] for n in rt.NEW_W] for key in keys]
    b=[-rows[key][''] for key in keys]
    den=determinant(A)
    nums=[]
    for j in range(4):
        mat=[row[:] for row in A]
        for k in range(4): mat[k][j]=b[k]
        nums.append(determinant(mat))
    def fill(row):
        return den*row['']+sum((nm*row[k] for k,nm in zip(rt.NEW_W,nums)),zero)
    hrow=rows[names[2],0]
    hnum=-fill(hrow)
    hden=den*hrow['hFFFF']
    assert hrow['hFFFF']
    assert all(not rows[key]['hFFFF'] for key in keys)
    h1=rows[names[2],1]
    G=[dxi,*[fill(rows[n,2]) for n in names[:2]],hrow['hFFFF']*fill(h1)+h1['hFFFF']*hnum]
    return dict(p=p,R=R,ts=ts,i=i,Xi=xi,m={k:(x,den) for k,x in zip(rt.NEW_W,nums)},
                h4=(hnum,hden),rawG=G,det=den,d2xi=d2xi,positions=positions,lower=lower)



def output_inputs(out,weight,withpsi=False,seed=None):
    if withpsi:
        from slice_psi import psi
        num,den=psi(out,out["positions"],out["lower"])
        support=den
        while not support.is_constant():
            fac=support.gcd(out["guard"])
            assert not fac.is_constant(),support
            support=support//fac
        out["G"].append(num)
    p=out['p']
    path=HERE/'scratch'/(prefix(p,seed)+'_%s_w%d.in'%('GP' if withpsi else 'G',weight))
    G=out['G']
    print('prime',p,'seed',seed,'lower',out['lower'],'positions',out['positions'],flush=True)
    for j,f in enumerate(G):
        print('row',j,'nterms',len(f),'degree',f.total_degree(),'multi',f.degrees(),flush=True)
    print('guard',out['guard'],flush=True)
    msolve.write_input(path,G,p,variables=NAMES,guards=[out['guard']],guard_weight=weight)
    print('input',path.name,'sha256',sha256(path.read_bytes()).hexdigest(),flush=True)
    return path


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--seed',type=int)
    ap.add_argument('--weight',type=int,default=1)
    ap.add_argument('--psi',action='store_true')
    args=ap.parse_args()
    lower,pos=sample(args.seed)
    output_inputs(fibre(args.prime,pos,lower),args.weight,args.psi,args.seed)


if __name__=='__main__':main()
