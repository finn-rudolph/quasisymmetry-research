"""A rational resultant certificate for the arclength pole obstruction.

Run via SW_THREADS=1 swarm/sw run X140 swarm/X140/pole_tri.py.
No library for differential or series algebra, no Groebner basis computation.
"""
import sys
import pole_time as pt
from pole_time import ctx,A1,S1,E1,V,G,h,one,zero

def subs(F,ind,p,q=one):
    """q^deg(F) * F(...,p/q,...), with degree measured in variable ind."""
    n = max(0,F.degrees()[ind])
    out = zero
    for a,c in F.to_dict().items():
        j = a[ind]
        m = a[:ind]+(0,)+a[ind+1:]
        out += ctx.from_dict({m:c})*p**j*q**(n-j)
    return out

def clean(f):
    """Strip factors consisting only of V or h, both units on this branch."""
    assert f
    d = f.term_content()
    assert len(d)==1 and all(d.degrees()[i]==0 for i in [0,1,2,4])
    return f/d

def constant_pivots(r):
    print('V = 0')
    z = [subs(f,3,zero) for f in r]
    for j,i in enumerate([2,4,5,1,0],1):
        c = z[j].derivative(i)
        assert c and c.is_constant()
        a = -subs(z[j],i,zero)/c
        assert a.is_constant()
        print('R'+str(j), 'forces',ctx.gens()[i],'=',a)
        z = [subs(f,i,a) for f in z]
        assert not z[j]
    assert z[6] and z[6].is_constant()
    print('Contradiction, R6 =',z[6])

def eliminate(r):
    print('V != 0, h != 0')
    s = V*h
    e = -2*subs(r[1],2,zero)/3
    p = 4*subs(subs(r[2],2,e),1,zero)/3
    k = subs(subs(subs(r[3],2,e),1,p,s),0,zero)/(2*s)
    print('E1 =',e)
    print('V h S1 =',p)
    print('V h A1 =',k)
    # Verify the actual pivots. Only nonzero factors V and h are used.
    assert r[1] == 3*(E1-e)/2
    assert subs(r[2],2,e) == -3*(s*S1-p)/4
    assert subs(subs(r[3],2,e),1,p,s) == -2*s*(s*A1-k)
    for q in (e,p,k):
        assert max(q.degrees()[:3])==0
    t = [subs(subs(subs(f,0,k,s),1,p,s),2,e) for f in r]
    assert not any(t[1:4])
    F = {i:clean(t[i]) for i in range(4,8)}
    for i,f in F.items():
        print('F'+str(i),len(f),'terms, degrees (V,G,h)',f.degrees()[3:])
    P = {}
    for i,j in [(4,5),(4,7),(5,6)]:
        P[i,j] = clean(F[i].resultant(F[j],4))
        f = P[i,j]
        assert f.degrees()[4]==0
        print('P'+str(i)+str(j),len(f),'terms, degrees (V,h)',f.degrees()[3::2])
    a = clean(P[4,5].resultant(P[4,7],5))
    b = clean(P[4,5].resultant(P[5,6],5))
    d = a.gcd(b)
    print('Final V degrees',a.degrees()[3],b.degrees()[3])
    print('Monic gcd over Q[V]',d)
    assert d == (V-5*one/96)**4
    # No conclusion from a vanishing leading coefficient. Check the single
    # possible V exactly using the original bivariate resultants.
    p45,p47 = [subs(P[4,j],3,5*one/96) for j in (5,7)]
    g = p45.gcd(p47)
    print('At V=5/96 the monic gcd in Q[h] is',g)
    assert clean(g).is_constant()
    print('Contradiction since h != 0.')

def main():
    r = pt.derive(7)
    print('PASS defining equations in arclength up to order',pt.N)
    constant_pivots(r)
    eliminate(r)
    print('PASS no simultaneous zero of R1 through R7 with h != 0.')

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:', exc, file=sys.stderr)
        sys.exit(3)
