# Last updated 2026-11-27 00:17 by X47
"""Bounded a=(sg+16z²-2z)/h chart. Test the h-nilpotence order or write the complete thick family."""
import argparse
from fractions import Fraction
from pathlib import Path
from flint import fmpq
from qslib import msolve, singular
from structure import polynomials
from hstrict import strict

def polynomial_data(path,k):
    _,ctx,fs=polynomials(path)
    fs=strict(ctx,fs,'finite')
    trunc=[ctx.from_dict({m:c for m,c in f.terms() if m[3]<=k}) for f in fs]
    return ctx,trunc

def point(ctx,fs,s,z,k):
    assert s*z*(8*z-1)
    rows=[f.subs({'s':s,'z':z}) for f in fs]
    sc=[singular.ring(65521,['x','w','g','h']),singular.ideal(rows,char=65521),
        f'ideal T=I,h^{k+1};ideal B=std(T);',
        f'int i;int k0=-1;for(i=1;i<={k+1};i++){{if(reduce(h^i,B)==0){{k0=i;break;}}}}',
        singular.emit('order','k0'),singular.emit('dim','dim(B)'),singular.emit('size','size(B)')]
    ans=singular.run('\n'.join(sc),timeout=45,cores='4-7',max_rss_gb=2.5)
    print('point (s,z)',s,z,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok: raise SystemExit(3)

def write(path,ctx,fs,k,gw):
    p=65521
    names=['x','w','a','s','z','iv','h']
    def ex(m,i=0): return int(m[0])*3,int(m[2])*4,int(m[5])*2,int(m[4]),int(m[1]),i,int(m[3])
    def mod(c):return int(c.p)*pow(int(c.q),-1,p)%p
    x,z,w,h,s,a=ctx.gens()
    ps=[{ex(m):mod(c) for m,c in f.terms()} for f in fs]
    guard={ex(m,gw):mod(c) for m,c in (s*z*(8*z-1)).terms()}
    guard[(0,)*7]=-1
    ps += [guard,{(0,0,0,0,0,0,k+1):1}]
    info=msolve.write_input(path,ps,p,names,keep_unused=True)
    print('whole strict family',names,'k',k,'gw',gw,info.sha256,flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('input');ap.add_argument('--k',type=int,default=7)
    ap.add_argument('--point',action='append',default=[]);ap.add_argument('--write');ap.add_argument('--gw',type=int,default=4)
    a=ap.parse_args();ctx,fs=polynomial_data(a.input,a.k)
    for value in a.point:
        s,z=[Fraction(i) for i in value.split(',')];point(ctx,fs,fmpq(s.numerator,s.denominator),fmpq(z.numerator,z.denominator),a.k)
    if a.write:write(a.write,ctx,fs,a.k,a.gw)
