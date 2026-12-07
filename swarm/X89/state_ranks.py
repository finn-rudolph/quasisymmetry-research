"""Integer minors for the global bound and rational jet ranks in the two special fibres."""
import hashlib
import json
from math import gcd,lcm

from flint import fmpq_mpoly_ctx, fmpz_mat, nmod_mat

from generators import HERE, chart
from lifts import sources,corrected


def mons(weights,degree,exact):
    def recur(i,n):
        if i==len(weights):
            if not exact or n==0:
                yield ()
            return
        for j in range(n//weights[i]+1):
            for m in recur(i+1,n-weights[i]*j):
                yield (j,*m)
    return list(recur(0,degree))


def macaulay(fs,weights,n,graded):
    target=mons(weights,n,graded)
    index={m:j for j,m in enumerate(target)}
    rows=[]
    for f in fs:
        if not f:
            continue
        terms=[(tuple(map(int,m)),c) for m,c in f.terms()]
        deg=lambda m:sum(k*v for k,v in zip(weights,m))
        d=min(deg(m) for m,c in terms)
        if graded:
            assert all(deg(m)==d for m,c in terms)
        den=lcm(*(int(c.q) for m,c in terms))
        terms=[(m,int(c.p)*(den//int(c.q))) for m,c in terms]
        content=gcd(*(c for m,c in terms))
        for ex in mons(weights,n-d,graded) if n>=d else []:
            row={}
            for m,c in terms:
                j=index.get(tuple(x+y for x,y in zip(m,ex)))
                if j is not None:
                    row[j]=c//content
            if row:
                rows.append(row)
    return rows,len(target)


def integer_matrix(rows,ncols):
    mat=fmpz_mat(len(rows),ncols)
    for i,row in enumerate(rows):
        for j,c in row.items():
            mat[i,j]=c
    return mat


def columns(matrix):
    reduced,rank=matrix.rref()
    piv=[]
    j=0
    for i in range(rank):
        while not reduced[i,j]:
            j+=1
        piv.append(j)
        j+=1
    return piv


def find_minor(rows,ncols,wanted):
    p=65521  # Only used in discovery mode to select indices.
    mod=nmod_mat(len(rows),ncols,p)
    for i,row in enumerate(rows):
        for j,c in row.items():
            mod[i,j]=c%p
    cols=columns(mod)[:wanted]
    assert len(cols)==wanted
    tr=nmod_mat(wanted,len(rows),p)
    for i,jrow in enumerate(cols):
        for j in range(len(rows)):
            tr[i,j]=mod[j,jrow]
    indices=columns(tr)
    assert len(indices)==wanted
    return {"rows":indices,"omit_columns":sorted(set(range(ncols))-set(cols))}


def certify_minor(fs,weights,n,wanted,witness):
    rows,ncols=macaulay(fs,weights,n,True)
    if witness is None:
        witness=find_minor(rows,ncols,wanted)
    indices=witness["rows"]
    cols=sorted(set(range(ncols))-set(witness["omit_columns"]))
    assert len(indices)==len(set(indices))==len(cols)==wanted
    assert min(indices)>=0 and max(indices)<len(rows)
    M=fmpz_mat([[rows[i].get(j,0) for j in cols] for i in indices])
    det=int(M.det())
    assert det!=0
    size=det.bit_length()
    digest=hashlib.sha256(abs(det).to_bytes((size+7)//8,"big")).hexdigest()
    print(f"degree {n}, matrix {len(rows)} x {ncols}, integer minor {wanted} x {wanted}, "
          f"{size} bits, residue {det%65521} mod 65521, unsigned sha256 {digest}",flush=True)
    return witness


def main(discover=False):
    path=HERE/"state_minors.json"
    witnesses=[None,None,None] if discover else json.loads(path.read_text())
    rels=json.loads((HERE/"lifts.json").read_text())
    for pos in ((1,3,5),(1,2,3)):
        bs,fs=sources(pos)
        allrows=fs+[corrected(r,bs,fs) for r in rels]
        print("direction",pos,"five verified lift sizes",list(map(len,rels)),flush=True)
        witnesses[0]=certify_minor(allrows,(1,1,1,2,1),9,399,witnesses[0])
        R=fmpq_mpoly_ctx.get(("u","v","e","h"))
        u,v,e,h=R.gens()
        hyper=[f.compose(-u-v,u,v,e,h,ctx=R) for f in allrows]
        witnesses[1]=certify_minor(hyper,(1,1,2,1),10,161,witnesses[1])
        witnesses[2]=certify_minor(hyper,(1,1,2,1),11,203,witnesses[2])
        for centre,n in (("u",4),("v",4),("a",5)):
            loc=chart(fs,centre)
            h=loc[0].context().gen(3)
            assert loc[0].context().names()[3]=="h"
            dims=[]
            for j in range(4):
                rows,N=macaulay(loc+([h**j] if j else []),(1,1,1,1),n,False)
                dims.append(N-integer_matrix(rows,N).rank())
            print("centre",centre,"columns",N,"dimensions (whole, mod h, h^2, h^3)",dims,flush=True)
            assert dims==([9,2,4,6] if centre=="a" else [17,10,16,17])
    if discover:
        path.write_text(json.dumps(witnesses,indent=None)+"\n")


if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--find-minors",action="store_true")
    main(ap.parse_args().find_minors)
