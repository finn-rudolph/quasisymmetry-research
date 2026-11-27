# Last updated 2026-11-27 10:30 by X48
"""Check full A1 compatibility over the finite algebra cut out by the two projected triples."""
from functools import lru_cache
from itertools import combinations

from flint import fmpz_mod_poly_ctx,fq_default_ctx
from qslib import msolve,weights
from i105_exact import P,FREE,Laurent,SCRATCH
from i105_adapted import get_system


def rank(matrix):
    M=[row.copy() for row in matrix]
    j=0
    for i in range(len(M[0])):
        k=next((k for k in range(j,len(M)) if not M[k][i].is_zero()),None)
        if k is None:
            continue
        M[j],M[k]=M[k],M[j]
        z=M[j][i].inverse()
        for k in range(j+1,len(M)):
            if not M[k][i].is_zero():
                f=M[k][i]*z
                M[k]=[a-f*b for a,b in zip(M[k],M[j])]
        j+=1
    return j


def main():
    path=SCRATCH/"i105_wall_A1_p2_g1_62912_1281_57139_12968.ms"
    parsed,sha=weights.read_input(path)
    gb=msolve.parse_answer(path.with_suffix(".ms.out").read_text(),mode="g2")
    assert gb.ok and gb.vdim()==36
    r=msolve.run_msolve(path,output_path=path.with_suffix(".rur.out"),mode="solve",
                        timeout=60,linalg=2,threads=4,param=1)
    print(r.summary(),flush=True)
    if not r.answer.ok:
        raise SystemExit(3)
    par=r.answer.parametrization()
    assert par and par.degree==36
    orbits=msolve.galois_orbits(par,check=parsed.polys,variables=parsed.variables)
    print("projection length",gb.vdim(),"distinct points",par.n_points,
          "orbit degrees",[o.degree for o in orbits],flush=True)
    ring=Laurent(FREE,P)
    C,q,n,_=get_system(ring,None)
    bad=0
    hits={}
    for k,o in enumerate(orbits):
        field=fq_default_ctx(modulus=fmpz_mod_poly_ctx(P)(list(o.factor)))
        pm={name:field(val) for name,val in o.coordinates.items()}
        t=pm["ph"]
        h,s=62912+1281*t,57139+12968*t
        a=(17*h**3*s+24*h*h*s*s+5*h*s+3*s*s)/(3*h)
        vals=[h,s,h.inverse(),s.inverse(),a,pm["e5_1"],pm["e6_4"]]

        @lru_cache(maxsize=None)
        def powerval(i,e):
            return vals[i]**e

        def evaluate(f):
            acc=field(0)
            for m,b in f.to_dict().items():
                term=field(int(b))
                for i,e in enumerate(m):
                    if e:
                        term*=powerval(i,e)
                acc+=term
            return acc

        assert evaluate(n[-1])
        M=[[evaluate(f) for f in row[:3]] for row in C]
        Q=[evaluate(f) for f in q]
        r0,r1=rank(M),rank([row+[f] for row,f in zip(M,Q)])
        print("orbit degree",o.degree,"rank C, augmented",r0,r1,flush=True)
        assert r0==3
        if r0==r1:
            bad+=o.degree
        A=[row+[f] for row,f in zip(M,Q)]
        for ids in combinations(range(len(A)),4):
            if rank([A[i] for i in ids])==4:
                hits.setdefault(ids,set()).add(k)
    print("compatible projected points",bad,flush=True)
    todo=set(range(len(orbits)))
    extra=[]
    while todo:
        ids=min(hits,key=lambda seq:(-len(hits[seq]&todo),
                                    sum(len(q[i])+sum(len(f) for f in C[i][:3]) for i in seq)))
        covered=hits[ids]&todo
        if not covered:
            break
        todo-=covered
        extra.append(ids)
    print("extra minors covering all false points",extra,"uncovered orbits",sorted(todo),flush=True)


if __name__=="__main__":
    main()
