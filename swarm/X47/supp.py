# Last updated 2026-11-27 00:17 by X47
"""K65 probe with the target t (or 1) using qslib.singular. Emit the supports to the lane scratch directory."""
import sys,json,hashlib,pickle,argparse
from pathlib import Path
from qslib import singular
from scaled import scale,polynomials
from flint import fmpq_mpoly_ctx,fmpq
from fractions import Fraction
from math import prod

def data_b(path):
    _,_,ps=polynomials(path)
    _,rows=scale(ps)
    return ['t','u','v'],[{(int(m[-1]),tuple(int(i) for i in m[:-1])):Fraction(int(c.p),int(c.q)) for m,c in f.terms()} for f in rows[:-1]],(1,0,0)

def data_a(path, power=0):
    # h=3, s is the line parameter. On the function field Q(s) only g1 needs an inverse.
    ds=pickle.loads(Path(path).read_bytes())
    assert ds['names']==['k3v1','k3v3','k4v4','h','s','g1']
    rows=[]
    for d in ds['polys']:
        poly={}
        for m,c in d.items():
            x,y,w,h,s,g=map(int,m)
            key=(s,(x,y,w,g,0))
            poly[key]=poly.get(key,0)+Fraction(*c)*3**h
        rows.append({k:c for k,c in poly.items() if c})
    if power:
        rows=[{(k,m[:-1]):c for (k,m),c in f.items()} for f in rows]
        return ['x','y','w','g'],rows,(0,0,0,power)
    rows.append({(0,(0,0,0,1,1)):1,(0,(0,0,0,0,0)):-1})
    return ['x','y','w','g','iv'],rows,(0,)*5

def run(a):
    src=Path(a.path).read_bytes()
    names,rows,target=data_b(a.path) if a.case=='B' else data_a(a.path,a.power)
    p=2147483629
    ctx=fmpq_mpoly_ctx.get(tuple(names),ordering='degrevlex')
    point=[]
    for row in rows:
        d={}
        for (k,m),c in row.items():
            d[m]=(d.get(m,0)+int(c.numerator)*pow(int(c.denominator),-1,p)*pow(a.at,k,p))%p
        point.append(ctx.from_dict(d))
    target_poly=ctx.from_dict({target:1})
    sc=[singular.ring(p,names),singular.ideal(point,char=p),
        'poly goal='+singular.poly(target_poly)+';', 'matrix L=lift(I,ideal(goal));',
        'int i; poly acc=0; for(i=1;i<=nrows(L);i++){acc=acc+L[i,1]*I[i];}',singular.emit('valid','acc==goal')]
    for i in range(len(rows)):
        sc += [singular.emit('L%d'%i,'string(L[%d,1])'%(i+1))]
    ans=singular.run('\n'.join(sc),timeout=a.timeout,max_rss_gb=2.7)
    print(a.case,'source',hashlib.sha256(src).hexdigest(),'p',p,'parameter',a.at,ans.summary(),flush=True)
    if not ans.ok or ans.values['valid']!='1':
        print('unfinished',ans.reason,flush=True)
        raise SystemExit(3)
    from qslib.msolve import parse_polynomial
    supp=[]
    for i in range(len(rows)):
        expr=ans.values['L%d'%i]
        d={} if expr=='0' else parse_polynomial(expr,names)
        supp.append([tuple(map(int,m)) for m,v in d.items() if v])
    path=Path(a.save)
    path.write_text(json.dumps(supp))
    print('terms',sum(map(len,supp)),'per row',list(map(len,supp)),'support hash',hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('case',choices=['A','B'])
    ap.add_argument('path')
    ap.add_argument('save')
    ap.add_argument('--power',type=int,default=0)
    ap.add_argument('--at',type=int,default=177)
    ap.add_argument('--timeout',type=int,default=180)
    run(ap.parse_args())
