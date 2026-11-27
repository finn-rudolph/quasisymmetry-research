# Last updated 2026-11-27 07:58 by X47
"""Check the height of the four-generator wall-32 coefficient ideal on z=1/32."""
import argparse
from flint import fmpq, nmod_mpoly_ctx
from qslib import singular
from structure import polynomials
from hregci import remove, normal
from h32flat import projection_w

def run(path):
    ns,R,fs=polynomials(path)
    x,z,w,h,s,a=R.gens()
    xs=[f.subs({'z':fmpq(1,32)}) for f in fs]
    # These equations are the section of the exact ideal, not a claim of fibrewise T2 transfer.
    ns=['x','w','s','g','iv']
    sc=[singular.ring(65521,ns),singular.ideal(xs,char=65521),
        'ideal J=I,iv*s-1; ideal B=std(J);',
        singular.emit('dim','dim(B)'),singular.emit('size','size(B)'),singular.emit('length','vdim(B)')]
    ans=singular.run('\n'.join(sc),timeout=50,max_rss_gb=2.5,cores='4-7')
    print(ans.summary(),ans.values if ans.ok else (ans.reason,ans.output[-350:]),flush=True)
    if not ans.ok or int(ans.values['dim'])>1:raise SystemExit(3)

    P=fs[0];L=P.derivative('w')
    gs=projection_w(R,fs[1:],P-L*w,L)
    units=[s,z,8*z-1,24*z-1,32*z-1]
    E=normal(gs[0],units)
    bs=[normal(f,units) for f in gs[1:]]
    D=E.derivative('x');C=E-x*D
    px=normal(D,units)
    pq=[]
    for f in bs:
        d=max(f.degrees()[0],0)
        parts={}
        for m,c in f.terms():parts.setdefault(int(m[0]),{})[(0,)+m[1:]]=c
        p=sum((R.from_dict(row)*(-C)**i*D**(d-i) for i,row in parts.items()),R.constant(0))
        pq.append(normal(p,units+[px]))
    M=nmod_mpoly_ctx.get(('z','s','a'),65521,ordering='degrevlex')
    def mod(f):
        assert not any(f.degrees()[i] for i in [0,2,3])
        return M.from_dict({(m[1],m[4],m[5]):int(c.p)*pow(int(c.q),-1,65521)%65521 for m,c in f.terms()})
    common=mod(pq[0]).gcd(mod(pq[1]))
    print('off the w wall and x-pivot locus, projected gcd mod p',common,flush=True)
    assert common.is_constant()
    ns=['x','z','s','g','iv']
    g=s*z*(8*z-1)*(24*z-1)*(32*z-1)
    sc=[singular.ring(65521,ns),singular.ideal([E]+bs+[D],char=65521),
        'ideal J=I,iv*('+singular.poly(g,char=65521)+')-1; ideal B=std(J);',
        singular.emit('dim','dim(B)'),singular.emit('size','size(B)'),singular.emit('length','vdim(B)')]
    ans=singular.run('\n'.join(sc),timeout=50,max_rss_gb=2.5,cores='4-7')
    print('off the w wall at x-pivot=0',ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok or int(ans.values['dim'])>1:raise SystemExit(3)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('base');run(p.parse_args().base)
