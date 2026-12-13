"""k=infinity, bounded free tilt. Verify the fast spin lemma.

Uses the accepted Cartesian exporter and its differential combinations.
The N, A, B combinations are discarded. No special profiles.
"""
import sys
import traceback
import sympy as sy

sys.path.insert(0, 'swarm/X162')
import cartesian as c
from faces import terms, degree


def grade(rows):
    # After normalizing, each term has weight i + j*m + l*r.
    # l counts x as r, as well as p,h and their jets.
    y = c.g['T0']
    tests = [('Q', rows['Q'], 0, 2), ('M', rows['M'], -2, 4),
             ('F', c.red(rows['C']-3*y*rows['Q']/2), 0, 3)]
    keep = {}
    for name, row, vk, vy in tests:
        retained = {}
        for mon, coeff in terms(row):
            k, l, ny = degree(mon)
            j = ny-vy
            i = k-vk+2*j
            key = (i,j,l)
            if key in [(0,0,2),(0,1,0)] or (name=='F' and key==(-4,-2,4)):
                retained[key] = retained.get(key,c.zero) + coeff*sy.prod(
                    c.g[t]**e for t,e in mon.items())
                continue
            # Strictly below m for F, 2r for Q and M, m/2<=r<=m.
            b,d = (j-1,l) if name=='F' else (j,l-2)
            ends = [2*b+d,b+d]
            assert i<=0 and max(ends)<=0 and (i<0 or max(ends)<0), (name,key)
        print(name, 'terms', len(row))
        for key, value in retained.items():
            print(' ',key,value)
        keep[name] = retained
    # Exact comparison before substituting the normalized jets.
    q,m,f = (keep[s] for s in 'QMF')
    u,up,upp,uppp = [c.g['P'+str(i)] for i in range(4)]
    y1,y2,y3 = [c.g['T'+str(i)] for i in range(1,4)]
    x,n,L = c.x,c.n,c.ki
    assert q[0,1,0]==-4*n*L**2*y**3 and m[0,1,0]==-186*n*L**4*y**5
    assert 3*q[0,0,2]==-4*x*(u*y+y1)*y-16*u*y*y1+8*(y*y2+y1**2)
    assert m[0,0,2]==L**2*y**2*((-21*x**2-82*x*u+32*u*u-8*up)*y*y
        +(-88*x-296*u)*y*y1+124*y*y2+188*y1*y1)
    assert f[0,1,0]==-5*n*L**2*y**4
    assert 2*f[0,0,2]==-5*x*x*y**3-13*x*y*y*y1
    assert f[-4,-2,4].subs({'x':0})==(-2*u*u*y2-2*u*up*y1+2*u*upp*y-u*y3
                                       +2*up*up*y-up*y2+upp*y1+uppp*y)


def obstruction():
    u,v,r,z,w = sy.symbols('u v r z w')
    flow = {u:4*u*u-6*u*v+8*v*v,v:2*u*v-2*v*v,r:2*z,z:(v-2*u)*z,w:-2*v*w}
    def D(f):
        return sy.expand(sum(f.diff(i)*a for i,a in flow.items()))
    p1 = D(u)
    p2 = D(p1)
    p3 = D(p2)
    y2 = D(v)+v*v
    y3 = D(y2)+v*y2
    K = sy.expand(-2*u*u*y2-2*u*p1*v+2*u*p2-u*y3+2*p1*p1-p1*y2+p2*v+p3)
    print('K',K)
    assert K==480*u**4-1680*u**3*v+3548*u**2*v**2-3529*u*v**3+1688*v**4
    rows = [-5*z-sy.Rational(13,2)*r*v+K*w]
    for _ in range(3):
        rows.append(D(rows[-1]))
    a,b = sy.linear_eq_to_matrix(rows,[z,r,w])
    assert not any(b)
    m0 = a.subs({v:0,u:1})[:2,:]
    print('u=1, v=0 rows',m0)
    assert m0[:,1]==sy.zeros(2,1) and m0[:,[0,2]].det()!=0
    minors = [a[[0,1,j],:].det().subs(v,1).expand() for j in (2,3)]
    print('v=1 minors',*[sy.factor(f) for f in minors])
    common = sy.gcd(*minors)
    print('gcd',common)
    assert common and not common.free_symbols


if __name__=='__main__':
    try:
        grade(c.reduced(c.raw(),width=4))
        obstruction()
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
