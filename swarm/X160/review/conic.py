"""Referee test of both exceptional limits by a 16-variable series solve.

Keep P0 and Q1 as unknowns and append the two normalizing equations.
Use S=u-e here, so iu is 1/(S+e). d=d0+eps*Ac.
Input frozen rows only need degree two in the sources. At degree three
read ONLY Ac^2 times a single source, since pure source cubics were dropped.
"""
from functools import lru_cache
from math import comb
from flint import fmpq, fmpq_mat
from disk import equations
from scaling import Weights

def test(w,rows,d0):
    eq={}
    for s,last in zip('QCMN',[5,4,4,1]):
        p=w.trunc(rows[s].subs({'u':1}))
        for i in range(last+1):
            if i: p=w.D(p)
            eq[s+str(i)]=p
    one,zero=w.one,w.zero
    P,Q,P1,Q1,D,v,z,u,iu,e,h,F,L=w.get('P0 Q0 P1 Q1 Ac v z u iu e h F T')
    x,y=fmpq(3,4),fmpq(5,4)
    ps,ts=[x],[y]
    for i in range(7):
        def rhs(vals):
            return -2*sum(comb(i,k)*vals[k]*(ts[i-k]-(d0 if i==k else 0)) for k in range(i+1))
        a,b=rhs(ts),rhs(ps)
        ps.append(a)
        ts.append(b)
    eq['norm']=P**2-y**2+1-v*v*h*h/4
    eq['speed']=P1-Q1+2*P*(y-d0-D)
    piv=[s for s in eq if s not in ['M3','M4','N0','N1']]
    slots=[f'P{i}' for i in range(8)]+[f'Q{i}' for i in range(1,8)]+['A']
    assert len(piv)==len(slots)==16
    base=[*ps,*[ps[k]-ts[k] for k in range(1,8)],(4-8*d0*d0)/(y-d0)]
    vals={name:[one*a] for name,a in zip(slots,base)}
    # Collect the Taylor coefficients of all 20 residuals by products.
    # v,z count as half order and appear in pairs.
    terms={}
    for tag,p in eq.items():
        terms[tag]=[]
        for m,a in p.to_dict().items():
            assert m[0]==0 and (m[1]+m[2])%2==0
            j=(m[1]+m[2])//2
            key=[]
            for name,k in zip(w.names[3:],m[3:]):
                if name in ['Ac','F','T']: j+=k
                if k: key.extend([name]*k)
            terms[tag].append((j,a*v**m[1]*z**m[2],tuple(key)))

    def coeff(order):
        env={name:[g] for name,g in w.g.items()}
        env.update(vals)
        env['Q0']=[vals['P0'][0]-y]+vals['P0'][1:]
        env['A']=[-iu*g for g in vals['A']]
        env['S']=[u-e]
        env['F']=[-iu*F]
        @lru_cache(maxsize=20000)
        def product(key,j):
            if not key: return one if j==0 else zero
            ds=env[key[-1]]
            return w.red(sum((d*product(key[:-1],j-k) for k,d in enumerate(ds[:j+1]) if d),zero))
        out={s:w.red(sum((a*product(key,order-j) for j,a,key in data if j<=order),zero))
             for s,data in terms.items()}
        product.cache_clear()
        return out

    def scalar(x):
        assert x.is_constant(),x
        return next(iter(x.to_dict().values()),fmpq(0))

    assert not any(coeff(0).values())
    for k in slots: vals[k].append(w.g[k])
    lin=coeff(1)
    mat=fmpq_mat([[scalar(lin[s].derivative(w.names.index(k))) for k in slots] for s in piv])
    inv=mat.inv().tolist()
    print('d0',d0,'16x16 determinant',mat.det(),flush=True)
    for k in slots: vals[k].pop()
    out={}
    for order in range(1,2 if d0==0 else 4):
        rhs=coeff(order)
        for k,row in zip(slots,inv):
            vals[k].append(w.red(-sum(q*rhs[s] for q,s in zip(row,piv))))
        solved=coeff(order)
        assert all(not solved[s] for s in piv)
        out[order]={s:p for s,p in solved.items() if s not in piv}

    def extract(tag,order,power):
        p=out[order][tag]
        for i in range(power): p=p.derivative(w.names.index('Ac'))/(i+1)
        return p.subs({'Ac':0})
    c,ell,H,S,B=v*z,z**2*iu,h*h*v*v,u-e,h*h*iu
    if not d0:
        assert not w.red(extract('M3',1,0)+192*S*c/19+4608*ell/95)
        assert extract('N1',1,0).derivative(w.names.index('F'))==32*one/55
        assert extract('N0',1,0).derivative(w.names.index('T'))==3*one/5
        print('d0=0 columns for c, ell, F, L verified')
        return
    for s in out[1]:
        assert out[1][s]==(3*L/5 if s=='N0' else zero)
    a=448*S*c/195+16*F/39-512*ell/65
    b=-5184*S*c/65-1728*F/65+13824*ell/13
    assert not w.red(extract('N0',2,1)-2*a)
    for s,p in [('M3',b),('M4',-5*b/2),('N1',896*S*c/65+32*F/13-3072*ell/65)]:
        assert not extract(s,2,1)
        assert not w.red(extract(s,3,2)-4*p)
    print('d0=1 mixed coefficients of (d-1) and (d-1)^2 verified')
    m,r,n=[extract(s,2,0) for s in ['M3','M4','N1']]
    assert n.derivative(w.names.index('T'))==9*e*c/5
    def part(p,**degree):
        for k,i in degree.items():
            for j in range(i): p=p.derivative(w.names.index(k))/(j+1)
        return p.subs(dict.fromkeys(['v','z','F','T'],0))
    assert part(m,z=4)==2752928*iu**2/169
    det=part(m,F=2)*part(r,v=2,F=1)-part(r,F=2)*part(m,v=2,F=1)
    assert w.red(det)==-404991*h**2/4394
    det=S*(-5184*part(n,v=3,z=1)-896*part(m,v=3,z=1))/65
    assert not w.red(det-5056128*h*h*S**2/4225)
    print('ell^2 and both two-column determinants verified')
    m,r,n=[p.subs({'F':0,'T':0}) for p in (m,r,n)]
    assert not w.red(r+5*m/2-((-128720*S**2*c**2+1189184*S*c*ell-2620704*ell**2)/507
                                -124*e*c*ell+16*c**2))
    assert not w.red(n-(-4144*S**2*c**2/507+378*S*H*c/65+12800*S*c*ell/169
                        -1296*B*c**2/65-27648*ell**2/169))
    print('both tie polynomials verified, free S, n and both e')

if __name__=='__main__':
    try:
        r,source=equations()
        w=Weights(r)
        rows=w.rows(source)
        for d in (0,1): test(w,rows,d)
        print('Conic checks passed.')
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
