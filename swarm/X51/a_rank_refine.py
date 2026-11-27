# Last updated 2026-11-27 15:14 by X51
"""Refine F's R=0 quadratic compatibility inside an exact projected algebra."""
import argparse
from itertools import combinations
from random import Random
from a_f2 import geometry,P,LANE
from qslib import msolve,singular

BASIS="FR0_plane_12_g1.ms.out"


def main():
    p=argparse.ArgumentParser()
    p.add_argument("normal",type=int,choices=[0,1,2])
    p.add_argument("--timeout",type=int,default=65)
    args=p.parse_args()
    path=LANE/"scratch"/BASIS
    a=msolve.read_answer(path,"g2")
    assert a.ok and not a.is_unit and a.char==P
    r,J,Q,R,labels,v=geometry(P)

    def value(f):
        return singular.poly(r.clear(f)[0],r.names,P)

    # Clear by one Laurent unit per row, to preserve the compatibility minors.
    unit_matrix=[]
    h,s,ih,iss,*_=r.ctx.gens()
    for row,quad in zip(J,Q):
        entries=[*row,quad]
        exps=[mon for f in entries for mon in f.monoms()]
        if not exps:
            continue
        hp=max(e[2] for e in exps)
        sp=max(e[3] for e in exps)
        mul=h**hp*s**sp
        unit_matrix.append([value(r.norm(g*mul)) for i,g in enumerate(entries) if i!=args.normal])
    rows=len(unit_matrix)
    script=singular.ring(P,[*a.variables,"iv"])
    base = "ideal BB="+",".join(a.basis)+";\n"
    script+=base+f'option(redSB); ideal JJ=std(BB+ideal(iv*({value(v[args.normal])})-1));\n'
    script+='print("projected dimension "+string(dim(JJ))); print("projected size "+string(size(JJ)));\n'
    script+='if(dim(JJ)==0){print("projected length "+string(vdim(JJ)));}\n'
    script+=f"matrix MM[{rows}][4]="+",".join(x for row in unit_matrix for x in row)+";\n"
    script+="""
int ii,jj;
for(ii=1;ii<=nrows(MM);ii++){
  for(jj=1;jj<=ncols(MM);jj++){
    MM[ii,jj]=reduce(MM[ii,jj],JJ);
  }
}
print("matrix reduced");
"""
    subsets=list(combinations(range(1,rows+1),4))
    Random(51).shuffle(subsets)
    # Products are reduced inside the finite algebra to avoid expanding all
    # minors as polynomials in the base and inverse coordinates.
    script+=f"intmat subsets[{len(subsets)}][4]="+",".join(str(i) for seq in subsets for i in seq)+";\n"
    script+="""
if(reduce(1,JJ)!=0){
  ideal KK=JJ;
  int a,b,c,d,k;
  poly f;
  for(k=1;k<=nrows(subsets);k++){
    a=subsets[k,1]; b=subsets[k,2]; c=subsets[k,3]; d=subsets[k,4];
    f=reduce(
      reduce(MM[a,1]*MM[b,2]-MM[a,2]*MM[b,1],KK)*reduce(MM[c,3]*MM[d,4]-MM[c,4]*MM[d,3],KK)
     -reduce(MM[a,1]*MM[b,3]-MM[a,3]*MM[b,1],KK)*reduce(MM[c,2]*MM[d,4]-MM[c,4]*MM[d,2],KK)
     +reduce(MM[a,1]*MM[b,4]-MM[a,4]*MM[b,1],KK)*reduce(MM[c,2]*MM[d,3]-MM[c,3]*MM[d,2],KK)
     +reduce(MM[a,2]*MM[b,3]-MM[a,3]*MM[b,2],KK)*reduce(MM[c,1]*MM[d,4]-MM[c,4]*MM[d,1],KK)
     -reduce(MM[a,2]*MM[b,4]-MM[a,4]*MM[b,2],KK)*reduce(MM[c,1]*MM[d,3]-MM[c,3]*MM[d,1],KK)
     +reduce(MM[a,3]*MM[b,4]-MM[a,4]*MM[b,3],KK)*reduce(MM[c,1]*MM[d,2]-MM[c,2]*MM[d,1],KK),KK);
    if(f!=0){
      KK=std(KK+ideal(f));
      print("after minor "+string(k)+" length "+string(vdim(KK)));
      if(reduce(1,KK)==0){break;}
    }
  }
  print("complete dimension "+string(dim(KK)));
  if(dim(KK)==0){print("length "+string(vdim(KK)));}
  if(dim(KK)>-1){
    for(ii=1;ii<=size(KK);ii++){ if(size(KK[ii])<=6){print(KK[ii]);} }
  }
}
"""
    run=singular.run(script,timeout=args.timeout,script_path=path.with_suffix(f".n{args.normal}.sing"))
    print(run.summary(),run.output.strip(),flush=True)
    if not run.ok:
        raise SystemExit(3)


if __name__=="__main__":
    main()
