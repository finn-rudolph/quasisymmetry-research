"""Prove the structural lower k order by assigning grades to the fixed inputs.
swarm/sw run X324 -u swarm/X324/valuation.py

Grade γ through degree m means each k exponent p obeys
p+4m-2i >= γ, congruent to γ modulo 2, at disk v-index i.
This gives a pair of honest K-polynomials, including at the internal gates.
"""
import traceback
import sys
import adjoint as ad
from brief import lean_rows as r
from raw_contract import data
from factors import factors

# Uniform grades after the pullback u=k^4 U, v=k^2 V.
GRADE = dict(E=4,G=2,J=0,C=-2,t=4,N=1,L=1,u=-1,v=-1,c=-4,Q=-20)
DEG = {'V':(3,3,4),'F':(1,1,2),'W':(1,1,2)}


def base(h,i):
    return GRADE[h]-4*ad.DIM[h]+2*i


def orders(f,m,grade):
    lifts = []
    for t in f.to_dict():
        i = t[r.IX['v']]
        assert t[r.IX['u']]+i==m and t[r.IX['b']]<=1
        p = int(t[r.IX['k']]-t[r.IX['ki']])
        lift = p+4*m-2*i-grade
        assert lift>=0 and lift%2==0, (m,i,p,grade)
        lifts.append(lift//2)
    return (len(lifts),min(lifts),max(lifts)) if lifts else (0,None,None)


def check_lower(a,p,X):
    print('Type',a,'lower grades, measured min and max K indices after shifting by grade')
    for tag,Y in [('V',X),('F',p.Xl(X)),('W',p.W(X))]:
        for m in range(1,6 if tag=='W' else 5):
            out = []
            for z,g in zip(Y,DEG[tag]):
                n,low,hi = orders(z.p.get(m,r.ZERO),m,g)
                out.append(f'{n}:{low}..{hi}' if n else '-')
            print(' ',tag,m,' '.join(out))
    for z in (p.density,p.density*p.radial,p.density*p.longitudinal,p.density*p.angular):
        for m,F in z.p.items():
            orders(F,m,2*m)
    # Check every signed product before allowing any reduction or cancellation.
    lead = {'qSB3':10, 'SG5':10, 'S4':8, 'RSB4':8, 'SJ4':8}
    counts = {}
    back = {q:h for h,(q,c) in ad.CONVERSION.items()}
    for tag,c,fs in factors(p,X,metric=False,pruned=False):
        h = back[tag]
        if not all(z for n,m,z in fs):
            continue
        assert sum(m for n,m,z in fs)==ad.DIM[h]
        total = 0
        for n,m,z in fs:
            if n in lead:
                g = lead[n]
            else:
                g = 0 if n=='F0.t' else DEG[n[-4]]['NLt'.index(n[-1])]
                g -= 4 if n.startswith('du.') else 2 if n.startswith('dv.') else 0
            orders(z,m,g)
            total += g
        assert total>=GRADE[h] and (total-GRADE[h])%2==0
        counts[h] = counts.get(h,0)+1
    print('  all contributing lower products satisfy the grades',counts)


def adjacency(a):
    print('  normalized linear edges, number of monomials and range of required extra K powers')
    tot = 0
    for h in reversed(ad.LEVELS):
        shifts = []
        for i in range(ad.DIM[h]+1):
            for src,j,terms,der in ad.edges(a,h,i):
                for p,e,c in terms:
                    lift = base(src,j)+p-2*int(der)-base(h,i)
                    assert lift>=0 and lift%2==0, (h,i,src,j,p,der)
                    shifts.append(lift//2)
        print(' ',h,len(shifts),min(shifts),max(shifts))
        tot += len(shifts)
    print('  total edges',tot,'base Q,c0,c1,c2,c3 =',
          base('Q',0),*(base('c',i) for i in range(4)))
    for n in ('HL' if a==1 else 'B'):
        trace = {}
        w = ad.weights(n,trace)
        off = {k:z for k,z in w.items() if 2*k[2]<base(*k[:2])}
        print(' ',n,'weights below grade',len(off))
        for h,t in trace.items():
            assert all(p>=base(h,i) for i,p,e in t), (h,t)


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    for a in (1,2):
        p,X = data(a)
        check_lower(a,p,X)
        adjacency(a)
    print('PASS. All gates need only nonnegative polynomial shifts. K^10 suffices without tail cancellation.')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
