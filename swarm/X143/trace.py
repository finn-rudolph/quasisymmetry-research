"""Exact pressure traces and phase tests. See calculation.md for conventions."""
import argparse
import hashlib
import sys
import traceback
from math import comb
from laurent import (Q,one,term,filt,exactdeg,cut,mean,dc,ax,acc,add,sc,sub,
                     mul,op,L,M,bb,bx,magnetic,solve)


def ellipse(f, a, b):
    """Substitute y1=r*cos(alpha)/a, y2=r*sin(alpha)/b."""
    if a == b == 1:
        return f
    out = {}
    P,R = (1/a+1/b)/2, (1/a-1/b)/2
    for (d,n,m,h),c in f.items():
        j,k = (d+n)//2, (d-n)//2
        for l in range(j+1):
            for i in range(k+1):
                val = c*comb(j,l)*comb(k,i)*P**(l+k-i)*R**(i+j-l)
                acc(out,term(d,2*(l+i)-d,m,val,h))
    return out


def powers(r,D,K):
    p = [one]
    for j in range(1,K+1):
        p.append(mul(p[-1],r,D))
    return p


def compose(f,pw,D):
    out = {}
    for d in range(D+1):
        acc(out,mul(exactdeg(f,d),pw[d],D))
    return out


def inv(f,D):
    """Here every passed denominator has constant term 1 and positive-degree rest."""
    y = sub(one,f)
    assert not exactdeg(y,0)
    return add(*powers(y,D,D))


def radius(p,D):
    # r=s*R(s,alpha). R through degree D-1 needs p through D+1.
    p2 = mul(exactdeg(p,2),term(-2))
    delta = add(p2,sc(2,one))
    assert all(h for d,n,m,h in delta)
    R = add(one,sc(Q(1,4),delta))
    # derivative of -p(s*R)/(2*s^2) in R at s=0 is 2-delta/2.
    reciprocal = sc(Q(1,2),R)
    for j in range(1,D):
        coeff = exactdeg(compose(p,powers(R,j,j+2),j+2),j+2)
        acc(R,mul(sc(Q(1,2),reciprocal),mul(coeff,term(-2))))
    pw = powers(R,D,D+1)
    assert compose(p,pw,D+1) == term(2,c=-2)
    return R,pw


def harmonic(f,k):
    return {(d,n,0,h):c for (d,n,m,h),c in f.items() if m==k}


def physical(X,p,D,a=Q(1),b=Q(1)):
    p = ellipse(p,a,b)
    R,pw = radius(p,D)
    j = mul(R,op(R,0,1),D-1)
    # Independent identity from r*p_r on p=-2s^2. Here j = r*r_s/s.
    radial = compose(op(p,0),pw,D+1)
    assert mul(j,radial,D+1) == mul(term(2,c=-4),pw[2],D+1)
    J = mul(j,inv(dc(j),D-1),D-1)
    assert dc(J) == one
    U = tuple(compose(ellipse(f,a,b),pw,D) for f in X)
    B = magnetic(U)
    F = bb(B,B,D)
    A = sc(-1,bx(B,tuple(L(f) for f in U),D))
    assert mean(F) == add(one,term(2,c=2))
    assert M(A) == L(F)
    # v in the original alpha from the averaged second equation and winding.
    C = sub(dc(A),sc(Q(1,2),mean(F)))
    v = mul(sub(mul(C,J,D-1),mean(A)),inv(mean(F),D-1),D-1)
    assert dc(v) == sc(Q(-1,2),one)
    assert not mean(cut(sub(add(A,mul(v,F,D)),mul(C,J,D)),D-1))
    # Last assertion concerns the mean only, before imposing the first equation.
    S = add(L(F),mul(v,M(F),D))
    T = add(sub(A,mean(A)),mul(v,sub(F,mean(F)),D))
    assert mean(T) == {}
    assert M(T) == S
    # Phase from harmonic 2, with denominators cleared. Both f2 and f-2
    # start at degree 1, so products are valid through D+1.
    fp,fm = harmonic(F,2),harmonic(F,-2)
    # In the real reference of each run this leading ellipse winds once.
    lead = filt(fp,lambda d,n,m,h: d==1 and h==0)
    assert a>0 and b>0
    assert lead == add(term(1,1,c=-(1/a+1/b)/2),term(1,-1,c=-(1/a-1/b)/2))
    H = mul(fp,fm,D+1)
    phase = add(mul(sc(4,v),H,D+1),sub(mul(fm,L(fp),D+1),mul(fp,L(fm),D+1)))
    assert phase == sub(mul(fm,harmonic(S,2),D+1),mul(fp,harmonic(S,-2),D+1))
    assert L(H) == add(mul(fm,harmonic(S,2),D+1),mul(fp,harmonic(S,-2),D+1))
    return dict(p=p,R=R,J=J,F=F,A=A,v=v,S=S,T=T,amplitude=L(H),phase=phase)


def even_data(case,D):
    data,desc = [],{}
    a,b = Q(1),Q(1)
    def real(N,k,c):
        data.extend([(N,k,1,c,0),(N,-k,-1,c,0)])
    if case == "linear":
        for N in range(2,D+2):
            for k in (-4,-2,0,2,4):
                for s in (1,-1):
                    h = len(data)+1
                    data.append((N,k,s,1,h))
                    desc[h] = (N,k,s)
    elif case == "control":
        real(2,0,Q(1,5))
        real(3,0,Q(-1,4))
    elif case == "mixed":
        for N,k,c in [(2,-2,Q(1,3)),(2,2,Q(1,5)),(3,-4,Q(-1,7)),
                      (3,4,Q(1,2)),(2,0,Q(1,6))]:
            real(N,k,c)
    elif case == "ellipse":
        a,b = Q(31,25),Q(17,25)
        assert a*a+b*b==2
        for k,c in [(-4,Q(3,4)*(a*a-1)),(-2,Q(1,3)),(2,Q(1,5)),(4,Q(1,7))]:
            real(2,k,c)
    else:
        raise ValueError(case)
    return data,desc,a,b


def inspect(case,traces,desc,D):
    S = traces["S"]
    if desc:
        assert dc(traces["J"]) == one
        # Test both signs, all through D, including zero responses from degree D+1.
        for name,f in traces.items():
            assert all((0 if h==0 else desc[h][1])==m-2*n for d,n,m,h in f), name
        for tag,(N,k,s) in desc.items():
            f = filt(S,lambda d,n,m,h: h==tag)
            m = k+2*s*N
            if k==0 or N>D:
                assert not f
                continue
            d0 = N-1 if m==0 else N
            first = exactdeg(f,d0)
            assert first and cut(f,d0)==first
            if m==0:
                assert first == term(d0,s*(N-1),-2*s,Q(2*s*N,3),tag)
            elif m==2*s:
                assert first == add(term(N,s*N,2*s,2*s,tag),
                                    term(N,s*(N-2),-2*s,-2*s*N*N,tag))
            else:
                assert first.get((N,s*N,m,tag)) == k
    else:
        for name,f in traces.items():
            assert {(d,-n,-m,h):c for (d,n,m,h),c in f.items()} == (sc(-1,f) if name in ("S","amplitude") else f),name
    if case=="control":
        assert not S and not traces["T"] and ax(traces["F"]) == traces["F"]
    if case=="mixed":
        assert not cut(S,1) and exactdeg(S,2)
    if case=="ellipse":
        assert exactdeg(S,1)


def report(case,traces,desc,D,dump):
    print("case",case,"strength order",D,"pressure order",D+1)
    print("exact Jbulk, force, mean F, contour, density, winding and trace identities passed")
    print("table columns: d n m tag coefficient")
    for name,f in traces.items():
        rows = ''.join(f'{d} {n} {m} {h} {c}\n' for (d,n,m,h),c in sorted(f.items()))
        print(name,len(f),"terms",hashlib.sha256(rows.encode()).hexdigest())
        if dump:
            sys.stdout.write(rows)
    S = traces["S"]
    print("S counts by degree (orders 1 to D)")
    for j in range(1,D+1):
        e = exactdeg(S,j)
        print(j,len(e),"time",sorted({m for d,n,m,h in e}))
    if desc:
        print("tag N k sign   (d,n,m,coefficient) in first nonzero S degree")
        for tag,(N,k,s) in desc.items():
            f = filt(S,lambda d,n,m,h: h==tag)
            first = exactdeg(f,min((d for d,n,m,h in f),default=-1))
            print(tag,N,k,s,*(f"({d},{n},{m},{c})" for (d,n,m,h),c in sorted(first.items())))
    else:
        print("first S",exactdeg(S,min((d for d,n,m,h in S),default=-1)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("case", choices=("linear","control","mixed","ellipse"))
    ap.add_argument("order",type=int)
    ap.add_argument("--dump",action="store_true",help="include all coefficients")
    args = ap.parse_args()
    D,case = args.order,args.case
    assert D>=3
    data,desc,a,b = even_data(case,D)
    X,B,p = solve(data,D+1)
    traces = physical(X,p,D,a,b)
    inspect(case,traces,desc,D)
    report(case,traces,desc,D,args.dump)


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
