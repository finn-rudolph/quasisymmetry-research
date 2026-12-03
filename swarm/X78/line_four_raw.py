"""Test a guarded unit by exact membership of a guard power in four variables."""
import argparse
from hashlib import sha256
from pathlib import Path

from flint import nmod_mpoly_ctx
from line_four import HERE
from qslib import msolve,singular


def extract(path):
    src=msolve.parse_input(path.read_text())
    assert src.report.ok and src.variables[0]=='zg0'
    names=src.variables[1:];p=src.char
    R=nmod_mpoly_ctx.get(names,modulus=p)
    fs=[]
    for terms in src.polys[:-1]:
        assert all(e[0]==0 for e in terms)
        fs.append(R.from_dict({m[1:]:c for m,c in terms.items()}))
    mask=src.polys[-1];powers={e[0] for e in mask if e[0]>0}
    assert len(powers)==1 and mask[(0,)*len(src.variables)]%p==p-1
    g=R.from_dict({m[1:]:c for m,c in mask.items() if m[0]})
    return R,p,fs,g


def run(path,timeout):
    R,p,fs,g=extract(path);names=R.names()
    raw=path.with_suffix('.raw.in')
    msolve.write_input(raw,fs,p,variables=names,keep_unused=True)
    outfile=path.with_suffix('.raw.g2.out')
    ret=msolve.run_msolve(raw,outfile,mode='g2',threads=4,linalg=2,timeout=timeout,
                          max_rss_gb=1.6,verbose=2,log_path=path.with_suffix('.raw.log'))
    print(ret.summary(),flush=True)
    if not ret.answer.ok:
        print(ret.stderr_tail[-650:],flush=True);raise SystemExit(3)
    if ret.answer.is_unit:print('The unguarded ideal is the unit ideal.');return
    print('basis output bytes',outfile.stat().st_size,'sha256',sha256(outfile.read_bytes()).hexdigest(),flush=True)
    body=singular.ring(p,names)+'\n'+singular.ideal(ret.answer.basis,variables=names,char=p,name='A')+'\n'
    body+='attrib(A,"isSB",1); poly f='+singular.poly(g,variables=names,char=p)+';\n'
    body+='int n=1; f=reduce(f,A); while((f!=0)&&(n<128)){f=reduce(f*f,A);n=2*n;}\n'
    body+=singular.emit('unrestricted_dim','dim(A)')+'\n'+singular.emit('power','n')+'\n'+singular.emit('remainder_terms','size(f)')+'\n'
    ans=singular.run(body,timeout=45,max_rss_gb=1.4)
    print(ans.summary(),flush=True)
    if not ans.ok: print(ans.error_lines[:3]);raise SystemExit(3)
    print(ans.values,flush=True)
    if ans.values['remainder_terms']=='0':
        print('Guard power belongs to the unguarded ideal. The guarded slice is empty.',flush=True)
    else:print('Chosen exponent did not certify a guarded unit.')


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('input',type=Path)
    ap.add_argument('--timeout',type=int,default=55)
    ns=ap.parse_args();run(ns.input,ns.timeout)
