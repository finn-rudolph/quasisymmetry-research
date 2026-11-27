# Last updated 2026-11-27 02:23 by X47
"""Price the z-unit g-edge residual after the common-x and quadratic reductions on h-fibres."""
import argparse
from pathlib import Path
from flint import nmod_mpoly_ctx,nmod_poly
from qslib import msolve,singular

P=65521

def make(path,samples):
    pin=msolve.parse_input(Path(path).read_text())
    assert tuple(pin.variables)==('Y','z','h','s','iv') and pin.char==P
    R=nmod_mpoly_ctx.get(('Y','z','s','iv'),P,ordering='degrevlex')
    for h in samples:
        fs=[]
        for f in pin.polys:
            ds={}
            for (y,z,hpow,s,iv),c in f.items():
                assert y%4==0 and z%2==0 and iv%4==0
                m=(y//4,z//2,s,iv//4)
                ds[m]=(ds.get(m,0)+int(c)*pow(h,hpow,P))%P
            fs.append(R.from_dict(ds))
        sc=[singular.ring(P,['Y','z','s','iv'],name='rd'),singular.ideal(fs,char=P),
            'option(redSB);ideal G=std(I);',
            singular.emit('dim','dim(G)'),singular.emit('vdim','vdim(G)'),
            'if(dim(G)==0){ring rl=65521,(iv,Y,z,s),lp;ideal L=fglm(rd,G);',
            singular.emit('s_polynomial','string(L[1])'),'}']
        ans=singular.run('\n'.join(sc),timeout=40,max_rss_gb=2.5,cores='4-7')
        print('h fixed',h,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
        if ans.ok and 's_polynomial' in ans.values:
            q=nmod_poly([0],P)
            for e,c in msolve.parse_polynomial(ans.values['s_polynomial'],['s']).items():q[e[0]]=int(c)%P
            print('s factors at h',h,[(str(f),int(k)) for f,k in q.factor()[1]],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('samples',nargs='+',type=int)
    a=p.parse_args();make(a.input,a.samples)
