# Last updated 2026-11-27 06:22 by X47
"""Order-four membership on the open w-pivot chart, reduced to an ideal modulo H^2."""
import argparse
from pathlib import Path
from flint import fmpq

from hcjets import P, residue, slices, expand, strip_units
from hthick import polynomial_data
from qslib import msolve, singular

def thin_rows(coeffs, guards):
    assert all(len(row)==3 for row in coeffs)
    F=coeffs[5]
    E=strip_units(F[:1],guards)[0]
    c=F[0]/E
    assert strip_units([c],guards)[0].is_constant()
    rows=[strip_units(F[:2],guards)]
    for i,g in enumerate(coeffs):
        if i==5:continue
        q=g[0]/E
        assert c*g[0]==q*F[0]
        f=strip_units([c*g[j]-q*F[j] for j in (1,2)],guards)
        if any(f) and f not in rows:rows.append(f)
    return rows

def write(rows,R,names,guards,path,guard_weight):
    scales={'x':3,'s':2,'a':2,'z':1}
    variables=names+['iv','H']
    def mon(m,iv=0,h=0):return tuple(int(d)*scales[n] for n,d in zip(names,m))+(iv,h)
    ps=[{mon(m,h=k):int(c) for k,f in enumerate(row) for m,c in f.terms()} for row in rows]
    g=R.constant(1)
    for f in guards:g*=f
    row={mon(m,iv=guard_weight):int(c) for m,c in g.terms()}
    row[(0,)*len(variables)]=-1
    H2=(0,)*(len(variables)-1)+(2,)
    info=msolve.write_input(path,ps+[row,{H2:1}],P,variables,keep_unused=True)
    print('H^2 truncated, thin equations',len(ps),'row lengths',[len(f) for f in ps], 'input',info.sha256,flush=True)
    return variables

def run(a):
    ctx,strict=polynomial_data(a.hchart,4)
    R,names,data=slices(ctx,strict,a.z)
    variables=dict(zip(names,R.gens()))
    s=variables['s'];z=variables.get('z')
    guards=[s] if z is None else [s,z,8*z-1,24*z-1,32*z-1]
    if a.z is not None:
        q=residue(a.z)
        assert q*(8*q-1)*(24*q-1)*(32*q-1)%P
    init=expand(R,data,guards,4)
    B=thin_rows(init,guards)
    names=write(B,R,names,guards,a.out,a.guard_weight)
    if a.write_only:return
    ans=msolve.run_msolve(a.out,mode='g2',linalg=2,threads=a.threads,max_pairs=300,timeout=a.seconds,max_rss_gb=a.gb)
    print(ans.summary(),flush=True)
    if not ans.answer.ok:raise SystemExit(3)
    sc=[singular.ring(P,names),'ideal B='+',\n'.join(ans.answer.basis)+';', 'attrib(B,"isSB",1);',
        singular.emit('T1_order4','reduce(H,B)==0'),singular.emit('schematic_dimension','dim(B)')]
    q=singular.run('\n'.join(sc),timeout=70,max_rss_gb=a.gb)
    print(q.summary(),q.values if q.ok else q.reason,flush=True)
    if not q.ok:raise SystemExit(3)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('hchart');p.add_argument('out',type=Path)
    p.add_argument('--z',type=fmpq);p.add_argument('--guard-weight',type=int,default=4);p.add_argument('--threads',type=int,default=4)
    p.add_argument('--seconds',type=int,default=110);p.add_argument('--gb',type=float,default=2.7)
    p.add_argument('--write-only',action='store_true');run(p.parse_args())
