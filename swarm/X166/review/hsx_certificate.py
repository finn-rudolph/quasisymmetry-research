"""Rebuild with --export from M182, or check the saved binary64 tables alone.

Uses no X166 function or complex Fourier conversion. The certificate concerns
the specified real cosine polynomials only, with binary64 inputs treated as
exact. Signs and nonzero slopes use Arb enclosures.
"""
from pathlib import Path
import hashlib, sys, time, json, math
from flint import arb, ctx
ctx.prec=112
here=Path(__file__).resolve().parent
dest=here/'hsx_cosines.json'
# Rounded witness lines from topology.md. A sign change at four disjoint
# brackets already refutes the single-well claim.
lines={14:('0.584902864280','0.162429553105',[-.80277,-.72404,-.66231,.73551]),
       42:('1.286959748565','0.162326258043',[-.75538,.98333,1.02473,1.07110])}

def export():
    other=here.parents[1]/'M182'
    sys.path.insert(0,str(other))
    import data
    source=other/'scratch/public/wout_hsx.nc'
    assert hashlib.sha256(source.read_bytes()).hexdigest()=='741daa269a9ff79318a0a2d4589fee56b3be99fb3c3dac6c3e5d23c9ad0716f5'
    tables=[]
    for m,n in [(40,24),(56,32)]:
        for r in data.surfaces('HSX',[.2,.65],mboz=m,nboz=n,check=False):
            assert r['N']==r['nfp']==4 and r['js'] in lines
            assert all(s==0 for i,j,c,s in r['rows'])
            tables.append([m,n,r['js'],r['iota'],[c for i,j,c,s in r['rows']]])
    dest.write_text(json.dumps(tables,separators=(',',':'))+'\n')

def verify(table):
    M,L,js,iota,amplitudes=table
    u,q,centers=lines[js]
    u,q=arb(u),arb(q)
    w=arb(iota)-4
    coeff={(m,4*n):arb(v) for (m,n),v in zip(
        ((m,n) for m in range(M+1) for n in range(-L if m else 0,L+1)), amplitudes,strict=True)}
    # |sin(mt)| <= m sin(t) on (0,pi), first harmonic controls slope.
    target={m:c for (m,n),c in coeff.items() if n==4*m}
    margin=-target[1]-sum(m*m*abs(c) for m,c in target.items() if m>1)
    assert margin>0
    bot=sum(target.values())
    top=sum((-1)**m*c for m,c in target.items())
    assert bot>0 and top>bot and q>arb('.15') and q<arb('.85')
    B00=coeff[0,0]
    assert 2*B00>sum(abs(c) for c in coeff.values())
    y=bot+q*(top-bot)
    # Evaluate directly at theta=t+4*phi, phi=u+t/(iota-4).
    terms=[(c/B00,(m*iota_arb-n)/w,(4*m-n)*u)
           for iota_arb in (arb(iota),) for (m,n),c in coeff.items()]
    def diff(t):
        return sum(c*(a*t+b).cos() for c,a,b in terms)-y/B00
    assert diff(arb(0))<0
    roots=[]
    for j,center in enumerate(centers):
        a,b=center-.0001,center+.0001
        direction=(-1)**(j+1)
        assert direction*diff(arb(a))<0 and direction*diff(arb(b))>0
        for it in range(11):
            mid=(a+b)*.5
            g=direction*diff(arb(mid))
            if g<0: a=mid
            else:
                assert g>0
                b=mid
        ball=arb(a).union(arb(b))
        slope=-sum(c*h*(h*ball+d).sin() for c,h,d in terms)
        assert slope*direction>arb('.002')
        roots.append(ball)
    assert all(l<r for l,r in zip(roots,roots[1:]))
    # Midpoint of the two exhibited roots straddling the center.
    i=next(i for i,r in enumerate(roots) if r>0)
    center=(roots[i-1]+roots[i])/2
    assert all(arb.pi()-abs(t-center)>arb('2.18') for t in roots)
    print('cutoffs',M,L,'js',js,'iota',iota,'u',lines[js][0],'q',lines[js][1])
    print('projection slope margin',margin.str(8),'y/B00',(y/B00).str(10))
    print('certified simple crossings',*[r.str(9) for r in roots])

if __name__=='__main__':
    t=time.monotonic()
    if '--export' in sys.argv: export()
    print('sha256',hashlib.sha256(dest.read_bytes()).hexdigest())
    tables=json.loads(dest.read_text())
    assert len(tables)==4
    for table in tables: verify(table)
    print('PASS finite polynomials only, seconds',round(time.monotonic()-t,3))
