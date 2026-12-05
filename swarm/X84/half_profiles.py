"""Determine the profile monomials in each ordinary half-wall cubic."""
from halfwall import run
from contextlib import redirect_stdout
from io import StringIO
def main(engine):
    with redirect_stdout(StringIO()):r,H,fs=run(engine,'full')
    inds=[i for i,k in enumerate(r.names()) if k not in ['c','ic','d','id','r','h','tau','omF']]
    for k,y in fs.items():
        if not y.n:continue
        v=sorted({tuple((r.names()[i],e[i]) for i in inds if e[i]) for e,cf in y.n.terms()})
        print(k,v,flush=True)
    print('complete')
if __name__=='__main__':
    import sys
    main(sys.argv[1])
