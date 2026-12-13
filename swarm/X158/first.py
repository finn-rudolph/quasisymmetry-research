"""Changes at the signed section with the unscaled tilt bounded and beta_1 active."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X152'))
from rates import build
from transfer import delta
from flint import fmpq_mpoly_ctx


def check():
    r,R=build()
    rows={'alpha':(r.d['A'],2),'s':(r.d['W1'],3),'R':(r.red(R*r.k**2*r.g['Gi']),4)}
    names='t a b s Y C D H'.split()
    q=fmpq_mpoly_ctx.get(names)
    t,a,b,s,Y,C,D,H=q.gens()
    for name,(p,d) in rows.items():
        p=delta(r,p,'a b')
        total=q.constant(0)
        counts={}
        for m,co in p.to_dict().items():
            w={j:i for j,i in zip(r.names,m) if i}
            i,k,z=w.pop('Gi',0),w.pop('k',0),w.pop('L',0)
            assert not (k-z)%2
            n=w.pop('a',0); l=w.pop('b',0)
            assert n+l>0
            v,A,B,S=[w.pop(nm,0) for nm in ('Y','A','W','W1')]
            t0=d-w.pop('p',0)-v-A-B-2*S-n-l
            l0=i-(k-z)//2
            y0=i-n-l
            pairs=max(-y0,-l0,0)
            assert t0>=2*pairs,(name,t0,l0,y0,str(w))
            t0-=2*pairs;l0+=pairs;y0+=pairs
            if name!='R':
                # For the fast projection retain x=rX and ell times
                # each first amplitude. Neither F nor X is required.
                assert n+l==1 and l0>=1 and 'X' not in w
            counts[t0,l0]=counts.get((t0,l0),0)+1
            if t0 or l0:continue
            x=w.pop('X',0)
            assert x==w.pop('h',0)
            assert not w,w
            # jT/p=t, -j beta/p=b, -j D beta/p^2=s.
            jexp=v+B+S
            assert jexp%2
            total+=(-1)**(v+jexp//2)*co*t**v*a**A*b**B*s**S*C**n*D**l*H**x*Y**y0*(1-t*t)**pairs
        print(name,len(p),'terms, counts by residual exponents r,ell',sorted(counts.items()),flush=True)
        print('section / j',total,flush=True)
        if name=='R':
            assert total==(C*H-D)*(t*t*b*Y/4-t*a*a-t*a*Y/4+t*b*b-2*a*b+2*b-s)
            print(total.factor(),flush=True)
            print('P',total.subs(dict(t=1,a=0,b=2,s=-4,Y=0)),flush=True)
        else:assert not total


if __name__=='__main__':check()
