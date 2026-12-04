"""Keep the strain amplitudes linear over the shape/frequency coefficient ring."""
from polynomial_strain import project
from qslib import singular
from flint import fmpq_mpoly_ctx,nmod_mpoly_ctx
import argparse

def run(a):
    names,eqs,guard=project(a.n,a.prime,'u',a.branch,'nz')
    shape=names[:-1] if a.frequency<0 else names[:-2]
    T=nmod_mpoly_ctx.get(tuple(shape),a.prime) if a.prime else fmpq_mpoly_ctx.get(tuple(shape))
    def component(dic):return singular.poly(T.from_dict(dic),variables=shape,char=a.prime) if dic else '0'
    blocks=[]
    for f in eqs:
        dic=f.to_dict()
        hdeg=int(f.degrees()[-1])
        assert hdeg<=1
        if a.frequency<0:
            blocks.append([component({m[:-1]:c for m,c in dic.items() if m[-1]==i}) for i in range(2)])
        else:
            deg=int(f.degrees()[-2])
            for k in range(a.frequency-deg+1):
                row=[]
                for i in range(2):
                    for j in range(a.frequency+1):
                        row.append(component({m[:-2]:c for m,c in dic.items() if m[-1]==i and j==m[-2]+k}))
                blocks.append(row)
    nc=len(blocks[0])
    print('module shape',len(blocks),nc,'ring',shape,flush=True)
    script=singular.ring(a.prime,shape)+'\nmodule M='+',\n'.join('['+','.join(row)+']' for row in blocks)+';\n'
    script+=f'module G={a.algo}(M);\n'
    if a.frequency<0:
        target=component({m[:-1]:c for m,c in guard.to_dict().items()})
        target='('+target+')^4*gen(1)'
    else:
        # L≠0. Put one L factor in the vector coordinate.
        target=component({m[:-2]:c for m,c in guard.to_dict().items()})
        target='('+target+')^4*gen(2)'
    script+=singular.emit('zero','size(reduce('+target+',G))')
    out=singular.run(script,timeout=a.timeout,max_rss_gb=1.6)
    if not out.ok:
        print(out.reason,out.errors[:300]);raise SystemExit(3)
    print(out.values,flush=True)
    if out.values['zero']!='0':print('not certified');raise SystemExit(3)
    print('PASS')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('branch',choices=['d0','delta0','general'])
    ap.add_argument('n',type=int)
    ap.add_argument('--frequency',type=int,default=-1)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--timeout',type=int,default=50)
    ap.add_argument('--algo',choices=['std','slimgb'],default='std')
    run(ap.parse_args())
