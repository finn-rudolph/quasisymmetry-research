"""Test the two residual fixed-strength modular factors at a larger Macaulay degree."""
import argparse
from flint import nmod_mat,nmod_poly
from real_fibre import run

def main(a):
    p=40009
    _,rows,cols,_,d=run(a.n,a.d,[1,1,2],p)
    rank=len(cols)-d
    x=nmod_poly([0,1],p)
    for f in [nmod_poly([13626,1],p),nmod_poly([6531,23640,1],p)]:
        q=f.degree()
        ix=x.xgcd(f)[1]%f
        assert (x*ix)%f==1
        s=x+1;E=ix*4
        powers={}
        def val(i,j):
            if (i,j) not in powers:
                powers[i,j]=pow(s,i,f)*pow(E,j,f)%f
            return powers[i,j]
        reps={}
        for r in rows:
            for pp in r.values():
                if id(pp) in reps:continue
                v=nmod_poly([],p)
                for (i,j),co in pp.terms():
                    c=int(co.p)*pow(int(co.q),-1,p)%p
                    v+=val(int(i),int(j))*c
                arr=[[0]*q for _ in range(q)]
                for j in range(q):
                    for i,c in enumerate(v):arr[i][j]=int(c)
                    v=v*x%f
                reps[id(pp)]=arr
        null=[[0]*q for _ in range(q)]
        mat=[]
        for r in rows:
            b=[reps[id(r[c])] if c in r else null for c in cols]
            mat.extend([[v for bb in b for v in bb[i]] for i in range(q)])
        rv=nmod_mat(mat,p).rank()
        print('factor',f,'rank',rv,'target',q*rank,flush=True)
        if rv!=q*rank:
            print('UNRESOLVED under this certificate.',flush=True);return 3
    print('PASS: all nonzero fixed-strength spectral candidates ruled out via the larger-degree matrix.',flush=True)
    return 0
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=9);ap.add_argument('--d',type=int,default=9)
    raise SystemExit(main(ap.parse_args()))
