"""Independent coefficient-by-coefficient lift using the four unreduced polynomials in polys/."""
import argparse
from fractions import Fraction
from math import comb, factorial
import random
import re
from flint import nmod_poly
from r4_mod import Model,ROOT,prod_mod,residue


def load_terms(name,p):
    expr=(ROOT/'polys'/(name+'.txt')).read_text().strip().replace(' - ',' + -')
    terms=[]
    for term in expr.split(' + '):
        coefficient=-1 if term.startswith('-') else 1
        factors=[]
        for x in term.lstrip('-').split('*'):
            if x[0].isdigit():
                coefficient=coefficient*residue(x,p)%p
            else:
                mat=re.fullmatch(r'([A-Za-z0-9]+)(?:\^(\d+))?',x)
                assert mat,x
                factors.append((mat[1],int(mat[2] or 1)))
        terms.append((coefficient,factors))
    return terms


def evaluate(terms,env,n,p):
    s=nmod_poly([],p)
    cache={}
    for coeff,factors in terms:
        term=nmod_poly([coeff],p)
        for v,e in factors:
            if (v,e) not in cache:
                cache[v,e]=env[v].pow_trunc(e,n)
            term=term.mul_low(cache[v,e],n)
        s+=term
    return s


def independent(pt,model,kmax):
    p,i=model.p,model.i
    pp={name:load_terms(name,p) for name in ('C3','w11','e03','e12')}
    q=[pt[4],pt[6]]
    qb=[pt[5],pt[7]]
    def series_env(n):
        # Inputs are ordinary s derivatives at zero. First integrate level 2.
        K,Kb,g,gb=([el] for el in pt[:4])
        def conv(a,b,j):
            return sum(comb(j,l)*a[l]*b[j-l] for l in range(j+1))
        for j in range(n-1):
            nextstate=(g[j]-2*conv(Kb,q,j),gb[j]-2*conv(K,qb,j),
                       model.params['hF']*K[j]-2*conv(gb,q,j),model.params['hF']*Kb[j]-2*conv(g,qb,j))
            for dest,v in zip((K,Kb,g,gb),nextstate):
                dest.append(v%p)
        def series(v):
            return nmod_poly([el*pow(factorial(j),-1,p)%p for j,el in enumerate(v[:n])],p)
        env={k:nmod_poly([v],p) for k,v in {**model.params,'I':i,'hFFF':0}.items()}
        for name,ls in zip(('K0','Kb0','g0','gb0'),(K,Kb,g,gb)):
            env[name]=series(ls)
        env['u0']=env['K0'].inverse_series_trunc(n)
        env['ub0']=env['Kb0'].inverse_series_trunc(n)
        for j in range(5):
            env['Q'+str(j)]=series(q[j:])
            env['Qb'+str(j)]=series(qb[j:])
        return env
    for n in range(kmax+3):
        # Solve the top order n+2 with lower jets fixed. Their provisional value is zero.
        env=series_env(n+1)
        residual=int(evaluate(pp['C3'],env,n+1,p)[n])
        symmetric=-residual*factorial(n)*pow(8*pt[0]*pt[1],-1,p)%p
        if n==0:
            antisymmetric=2*i*pt[8]%p
        else:
            residual=int(evaluate(pp['w11'],env,n,p)[n-1])
            antisymmetric=-residual*factorial(n-1)*pow(16*i,-1,p)%p
        q.append((symmetric+antisymmetric)*pow(2*qb[0],-1,p)%p)
        qb.append((symmetric-antisymmetric)*pow(2*q[0],-1,p)%p)
    n=kmax+1
    env=series_env(n)
    assert evaluate(pp['C3'],env,n,p)==0
    assert evaluate(pp['w11'],env,n,p)==0
    e03,e12=(evaluate(pp[key],env,n,p) for key in ('e03','e12'))
    assert (env['K0'].mul_low(e12,n)-3*env['Kb0'].mul_low(e03,n))==0
    output=6*e03.mul_low(env['u0'].pow_trunc(3,n),n)
    return [int(output[j])*factorial(j)%p for j in range(n)]


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--seed',type=int,default=64)
    ap.add_argument('--k',type=int,default=14)
    ap.add_argument('--killing',action='store_true')
    args=ap.parse_args()
    p=args.prime
    raw,quo=(Model(p,args.seed,args.killing,mode) for mode in ('raw','quotient'))
    rng=random.Random(719)
    if args.killing:
        point=raw.killing_point()
        qpoint=quo.killing_point()
    else:
        t,a,c,d,u,v,j=(rng.randrange(1,p) for _ in range(7))
        qpoint=[t,a,c,d,u,v,j]
        b=(a+quo.delta*t)%p
        # Section K=1, followed by a nontrivial frame rotation.
        phase=rng.randrange(1,p)
        section=[1,pow(t,-1,p),a,b*pow(t,-1,p),c*t,d*pow(t,-1,p),
                 c*t*u,d*pow(t,-1,p)*v,c*d*j]
        point=[v*pow(phase,w,p)%p for v,w in zip(section,(1,-1,1,-1,2,-2,2,-2,0))]
    answer=independent(point,raw,args.k)
    if args.killing:
        assert answer==[residue('1424911/21875',p)]+[0]*args.k
    print('p',p,'raw state',point,'quotient state',qpoint,'independent Xi derivatives',answer,flush=True)
    for model,pt in ((raw,point),(quo,qpoint)):
        f,den=model.num0,model.den0
        for k,reference in enumerate(answer):
            if k:
                f,den=model.prolong(f,den)
            val=int(f(*pt))*pow(prod_mod(pt,den,p),-1,p)%p
            assert val==reference,(model.names,k,val,reference)
        print('matched through',args.k,'in',model.names,flush=True)


if __name__=='__main__':
    main()
