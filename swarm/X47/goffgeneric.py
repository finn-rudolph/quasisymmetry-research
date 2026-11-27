# Last updated 2026-11-27 02:27 by X47
"""Test the z-unit g-face projection over the generic h of the residue field."""
import argparse
from pathlib import Path
from qslib import msolve,singular
from flint import nmod_mpoly_ctx

P=65521
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input');a=p.parse_args()
    pin=msolve.parse_input(Path(a.input).read_text())
    names=['Y','z','h','s','iv']
    assert list(pin.variables)==names and pin.char==P
    R=nmod_mpoly_ctx.get(tuple(names),P,ordering='degrevlex')
    forms=[]
    for f in pin.polys:
        d={}
        for (y,z,h,s,iv),c in f.items():
            assert not(y%4 or z%2 or iv%4)
            d[y//4,z//2,h,s,iv//4]=int(c)%P
        forms.append(R.from_dict(d))
    ring=singular.ring(P,['Y','z','s','iv'],params=['h'])
    cs=[ring,singular.ideal(forms,char=P),'option(redSB); ideal B=std(I);',
        singular.emit('unit','reduce(1,B)==0'),singular.emit('dim','dim(B)'),singular.emit('size','size(B)')]
    result=singular.run('\n'.join(cs),timeout=65,max_rss_gb=2.4,cores='4-7')
    print('generic h', result.summary(),result.values if result.ok else result.reason,flush=True)
