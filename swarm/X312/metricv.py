"""Exact coefficient test. Metric rows vs the reduced V equations."""
import sys
import traceback
from swarm.X312.metric import rankone

sys.path.insert(0,"swarm/X157")
from vcheck import pull, jet
from vrows import source


def targets(r):
    a,out=source()
    P,I,j,t,p,e,H04,H13,H22,d,P1,A1,H40,H05,H14,H23=r.get(
        'P I j t0 p0 e H04 H13 H22 d P1 A1 H40 H05 H14 H23')
    env=dict(c30=H22/3-d*j/12,c21=H13-e*j/12,c12=3*H04-7*j*j/72-P/2,
             I4=(P**2-P1-A1)/8,j4=H40-d*d/8,
             e13=-P*j/6+5*j**3/108-2*j*H04+4*H05,
             e22=(-17*P*e/60+P/10+2*e*j**2/45-8*e*H04/5-4*j*H13/15+8*H14/5)*15/16,
             e31=(-4*d*H04/5+e*e*j/40-e*H13/5+2*H23/5)*5/3)
    return {name:r.sub(pull(r,a,f),**env) for name,f in out.items()}


def test():
    r,m=rankone('V',extra='c30 c21 c12 I4 e31 e13 e22 j4')
    m.run()
    t=targets(r)
    print("TARGET",[(n,len(z)) for n,z in t.items()])
    C,M,Q,N=(t[x] for x in "CMQN")
    assert Q==m.rows[2,0]/3
    rC=m.rows[3,2]/4
    rM=m.rows[3,0]/2
    rN=m.rows[4,3]/5
    p,y=r.get("p0 t0")
    G=p*p+y*y
    for name,z in [('C',rC-C),('M',rM-M),('N',rN-N)]:
        print(name,len(z))
        for n in range(5,1,-1):
            if name=="N" and n==4:
                z=r.red(z+2*r.K*jet(r,M,1)/15)
            if name=="N" and n==3:
                z=r.red(z-2*r.K*(r.X+2*p)*M/15)
            if n==2:
                s=max(0,z.degrees()[r.idx['r']])
                q=r.red(Q*r.K**2)
                f=r.red(z*r.K**s)
                a,b=divmod(f,q)
                print("Q0",len(a),r.red(a*r.r**(s-2)),"remainder",len(b))
                assert not b and s>=2
                assert z==r.red(r.red(a*r.r**(s-2))*Q)
                z=b
                break
            A,B=r.diff(z,'p'+str(n)),r.diff(z,'t'+str(n))
            if not (A or B):
                continue
            L,E=divmod(r.red(A*p+B*y),G)
            R,S=divmod(r.red(A*y-B*p),G)
            assert not E and not S
            L=r.red(L*3/8)
            print("degree",n,"Q",len(L),str(L)[:400],"C",len(R),str(R)[:400])
            z=r.red(z-L*jet(r,Q,n-2)-(R*jet(r,C,n-3) if n>=3 else r.zero))
        print('remainder',len(z))
        assert not z
    print("PASS. Metric V rows give all four corrected equations by exact multiplication.")


if __name__=="__main__":
    try:
        test()
    except Exception:
        traceback.print_exc()
        print("FAIL. Metric V reduction unfinished.")
        sys.exit(3)
