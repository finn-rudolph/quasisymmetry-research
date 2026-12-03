"""Certify emptiness of a generic (h,g) fibre via maximal minors in j.

The necessary rational pressure formula is substituted over Q before computing
supports. A single degree-preserving minor controls escape to infinity;
possible C=0 is divided only at a certified characteristic-zero valuation.
"""
import argparse
from collections import defaultdict
from itertools import combinations
from random import Random
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import nmod_mat,nmod_poly,fmpq_mpoly_ctx
from fibre import multiples, remove_pressure
from rotation_round import build

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--h',type=int,default=1);ap.add_argument('--g',type=int,default=3)
    ap.add_argument('--p',type=int,default=40009);ap.add_argument('--n',type=int,default=9)
    ap.add_argument('--tries',type=int,default=20)
    ap.add_argument('--weight',type=int,default=3)
    ap.add_argument('--exact-endpoint',action='store_true')
    args=ap.parse_args();p=args.p
    _,raw=build(args.n,0);eq=remove_pressure([f.num for f in raw]);ctx=eq[0].context()
    H,G,J,V,K,S=ctx.gens();C=G*(H*H+8)-2*H*J
    rand=Random(713)
    def red(q):return int(q.p)*pow(int(q.q),-1,p)%p
    def get_data(q):
        original=q
        coef=defaultdict(int);degree=0
        for (i,l,j,_,_,_),v in q.terms():
            degree=max(degree,j)
            coef[j]=(coef[j]+red(v)*pow(args.h,i,p)*pow(args.g,l,p))%p
        ord_c=0
        while True:
            q,r=divmod(q,C)
            if r:break
            ord_c+=1
        f=nmod_poly([coef[i] for i in range(degree+1)],p)
        return degree,ord_c,f,original
    rows=[];cols=set()
    for q in eq:
        coeffs=defaultdict(dict)
        for e,v in q.terms():coeffs[e[4:]][tuple(e[:4])+(0,0)]=v
        deg=max(sum(e) for e in coeffs)
        if deg>args.weight:continue
        data={e:get_data(ctx.from_dict(cs)) for e,cs in coeffs.items()}
        for a,b in multiples((1,1),args.weight-deg):
            row={(k+a,s+b):v for (k,s),v in data.items()};rows.append(row);cols.update(row)
    cols=sorted(cols);assert (0,0) in cols
    print('matrix',len(rows),len(cols),'parameters',args.h,args.g,'prime',p,flush=True)
    if len(rows)<len(cols):return 3
    size=len(cols);D=1000000
    high=np.array([[-int(r[c][0]) if c in r else D for c in cols] for r in rows],dtype=np.int64)
    low=np.array([[r[c][1] if c in r else D for c in cols] for r in rows],dtype=np.int64)
    rg=range(len(rows));minors=[]
    # Select degree-maximizing and direct rank-witness minors as well as random ones.
    for sign in (high,low):
        for _ in range(6):
            jit=np.array([[rand.randrange(1000) for c in cols] for _ in rows]);rs,_=linear_sum_assignment(100000*sign+jit);minors.append(tuple(sorted(rs)))
    for _ in range(args.tries):minors.append(tuple(sorted(rand.sample(list(rg),size))))
    minors=list(dict.fromkeys(minors));data=[]
    def cost(M,rs):
        sq=M[list(rs),:];ii,jj=linear_sum_assignment(sq);return int(sum(sq[ii,jj]))
    for rs in minors:
        d=-cost(high,rs);l=cost(low,rs)
        if d>=0:data.append((rs,d,l))
    assert data
    maxd=max(d for _,d,_ in data)
    mats=[]
    for x in range(maxd+1):mats.append([[int(r[c][2](x)) if c in r else 0 for c in cols] for r in rows])
    def interpolate(y):
        f=nmod_poly([],p);b=nmod_poly([1],p)
        for i in range(len(y)):
            f+=b*y[0];y=[(t-s)%p for s,t in zip(y,y[1:])];b=b*nmod_poly([-i,1],p)*pow(i+1,-1,p)
        return f
    def endpoint(rows_i,d,gap):
        """Compute the missing leading determinant slots identically over Q[h,g]."""
        assert 0<gap<=12
        sq=high[list(rows_i),:]
        ii,jj=linear_sum_assignment(sq)
        assigned=sq[ii,jj]
        b=np.zeros(size,dtype=np.int64)
        while True:
            a=assigned-b[jj];nb=np.minimum(b,(sq-a[:,None]).min(axis=0))
            if np.array_equal(nb,b):break
            b=nb
        offset=-a[:,None]-b[None,:]
        assert -sum(assigned)==d
        ring=fmpq_mpoly_ctx.get(('h','g'));zero=ring.constant(0);one=ring.constant(1)
        mat=[]
        for ii,i in enumerate(rows_i):
            line=[]
            for j,c in enumerate(cols):
                dd=[{} for _ in range(gap)]
                if c in rows[i]:
                    for e0,v0 in rows[i][c][3].terms():
                        slot=int(offset[ii,j])-int(e0[2])
                        assert slot>=0
                        if slot<gap:dd[slot][e0[:2]]=v0
                line.append([ring.from_dict(q) for q in dd])
            mat.append(line)
        # Strip any parameter factors shared by a row/column of these leading slots.
        for part in (mat,list(zip(*mat))):
            for line in part:
                divisor=None
                for entry in line:
                    for f in entry:
                        if f:
                            divisor=f if divisor is None else divisor.gcd(f)
                            if divisor.is_constant():break
                    if divisor is not None and divisor.is_constant():break
                if divisor is not None and not divisor.is_constant():
                    for entry in line:
                        for l,f in enumerate(entry):
                            if f:entry[l]=f//divisor
        dp={0:[one]+[zero]*(gap-1)}
        for i in range(size):
            nxt={}
            for bits,cur in dp.items():
                for j,e in enumerate(mat[i]):
                    if bits>>j&1:continue
                    kk=bits|1<<j;out=nxt.setdefault(kk,[zero]*gap)
                    sign=(-1)**((bits>>(j+1)).bit_count())
                    for s0,x in enumerate(cur):
                        if x:
                            for s1,y in enumerate(e[:gap-s0]):
                                if y:out[s0+s1]=out[s0+s1]+sign*x*y
            dp={bits:val for bits,val in nxt.items() if any(val)}
        val=dp.get((1<<size)-1,[])
        print('exact symbolic leading coefficients', [bool(v) for v in val] if val else [False]*gap, flush=True)
        return not any(val)
    cc=nmod_poly([args.g*(args.h**2+8),-2*args.h],p)
    assert cc
    gcd=None;degree_witness=False
    for rs,d,l in data:
        vals=[int(nmod_mat([M[i] for i in rs],p).det()) for M in mats[:d+1]]
        f=interpolate(vals)
        if not f:continue
        f,r=divmod(f,cc**l);assert not r
        expected=d-(l if args.h%p else 0)
        if not degree_witness and args.exact_endpoint and f.degree()<expected and expected-f.degree()<=12:
            if endpoint(rs,d,expected-f.degree()):degree_witness=True
        if f.degree()==expected and expected>0:degree_witness=True
        gcd=f if gcd is None else gcd.gcd(f)
        print('rows',','.join(map(str,rs)),'upper',d,'C divisor',l,'normalized degree',f.degree(),'gcd degree',gcd.degree(),flush=True)
        if not gcd.degree() and degree_witness:
            print('PASS: generic (h,g) has no rotational Jordan solution for any (j,v,k,s).');return 0
    print('UNFINISHED: endpoint or residual gcd',gcd,'degree witness',degree_witness,flush=True);return 3
if __name__=='__main__':raise SystemExit(main())
