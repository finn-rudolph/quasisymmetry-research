# Last updated 2026-11-27 10:57 by X48
"""Find base-only normal pivots and their overlap on the A1 wall."""
from collections import Counter
from itertools import combinations

from qslib import msolve
from i105_adapted import get_system
from i105_cover import singular_control
from i105_exact import FREE,P,Laurent,SCRATCH,det3
from i105_geometry import primitive,shape
from i105_walls import descend_sign


def main():
    ring=Laurent(FREE,P)
    h,s=ring.v["ph"],ring.v["ps"]
    c,_,x,_=get_system(ring,None)
    images=list(ring.ctx.gens())
    images[ring.names.index("e3_1")]=17*pow(3,-1,P)*h*h*s+8*h*s*s+5*pow(3,-1,P)*s+ring.v["ih"]*s*s

    def at(f):
        return ring.norm(f.compose(*images))

    wall=[[at(f) for f in row[:3]] for row in c]
    R=at(x[-1])
    divided={}
    for ids in combinations(range(len(wall)),3):
        f=det3([wall[i] for i in ids],ring)
        if not f:
            continue
        g,r=ring.divide(f,R)
        assert not r
        g=descend_sign(primitive(g,ring),ring)
        divided[ids]=g
    selected=[(0,4,5),(0,3,4)]
    for ids in selected:
        print("triple",ids,"divided determinant",[(shape(a),e) for a,e in divided[ids].factor()[1]],flush=True)
    common=divided[selected[0]].gcd(divided[selected[1]])
    print("common factor",shape(common),flush=True)
    base=[(ids,f) for ids,f in divided.items() if not any(f.degrees()[4:])]
    print("nonzero divided minors",len(divided),"base-only",len(base),flush=True)
    base.sort(key=lambda item:(item[1].total_degree(),len(item[1]),item[0]))
    for ids,f in base[:12]:
        print("base candidate",ids,"terms",len(f),"degree",f.total_degree(),
              "gcd degree on selected common factor",f.gcd(common).total_degree(),flush=True)
    residual=[(ids,divmod(f,common)[1]) for ids,f in divided.items()]
    residual=[(ids,f) for ids,f in residual if f]
    counts=Counter(tuple(f.degrees()[5:]) for _,f in residual)
    print("pivots surviving modulo L",len(residual),"(B,C) degree counts",sorted(counts.items()),flush=True)
    residual.sort(key=lambda item:(item[1].total_degree(),len(item[1]),item[0]))
    for ids,f in residual[:8]:
        print("pivot modulo L",ids,"terms",len(f),"degree",f.total_degree(),"degrees",f.degrees(),flush=True)
    jc=ring.names.index("e6_4")
    at_zero=list(ring.ctx.gens())
    at_zero[jc]=ring.zero
    affine=[(ids,f.derivative(jc),f.compose(*at_zero)) for ids,f in residual
            if tuple(f.degrees()[5:])==(0,1)]
    ids,a,b=affine[0]
    independent=[]
    for other,d,e in affine[1:]:
        determinant=divmod(a*e-b*d,common)[1]
        if determinant:
            independent.append((determinant.total_degree(),len(determinant),other))
    print("first affine pivot",ids,"other affine pivots with independent C equations on L",
          len(independent),"least degree choices",sorted(independent)[:5],flush=True)
    pivots=[dict(residual)[triple] for triple in [(0,1,5),(0,5,6)]]
    quadratic_guard=32*h*h-16*h-3
    r_guard=descend_sign(primitive(R,ring),ring)
    path=SCRATCH/"i105_a1_pivot_cover.ms"
    equations=[common,*pivots]
    names=["ph","ps","e6_4"]
    guard=h*s*quadratic_guard*r_guard
    w=msolve.write_input(path,equations,P,names,guards=[guard])
    print("pivot-cover input",w.sha256,flush=True)
    answer=msolve.run_msolve(path,timeout=30,threads=4,mode="g2",linalg=2)
    print(answer.summary(),flush=True)
    if answer.answer.ok:
        print("whole pair-failure quotient length",answer.answer.vdim(),flush=True)
    singular_control(path,ring.ctx,equations,guard,names)
    pair=[]
    for i,j in combinations(range(3),2):
        f=primitive(ring.norm(wall[0][i]*wall[4][j]-wall[0][j]*wall[4][i]),ring)
        f=descend_sign(f,ring)
        print("pair (0,4) columns",i,j,"minor factors",[(shape(a),e) for a,e in f.factor()[1]],flush=True)
        pair.append(f)
    print("pair minor common factor",shape(pair[0].gcd(pair[1]).gcd(pair[2])),flush=True)


if __name__=="__main__":
    main()
