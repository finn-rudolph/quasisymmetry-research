"""Nominal first occurrence of each profile in the open depth-two charts.

Weights are taken after collecting the full differential polynomials.
Cancellations upon evaluation in the residue field can increase these orders.
"""
import json
from fractions import Fraction
from pathlib import Path
from collections import defaultdict
import sys

sys.path.insert(0,str(Path("swarm/X78").resolve()))
import logarithmic_faces as log
import irregular_jets as irr

ROWS=["C3","L4_W11","W30","W31"]+[f"H{n}{v}" for n in (3,4) for v in range(n+1)]
OUT=Path(__file__).parent

def names_in(mon,names):
    return ["*"]+[k for k,e in zip(names,mon) if e and k in log.PARAMS]

def pareto(points):
    # First coordinate contributes positively, all others negatively, for
    # nonnegative assigned pole orders. Keep ties' common value only.
    return sorted(p for p in points if not any(q!=p and q[0]<=p[0] and
                  all(b>=a for a,b in zip(p[1:],q[1:])) for q in points))

def format_minima(support, slope):
    result={}
    for k,vals in support.items():
        degree=min(v[0]-sum(a*b for a,b in zip(v[1:],slope)) for v in vals)
        result.setdefault(str(degree),[]).append(k)
    return "  ".join(t+":"+",".join(sorted(ks)) for t,ks in sorted(result.items(),key=lambda item:Fraction(item[0])))

def main():
    ring,g,row=log.build()
    rows={}
    for key in ROWS:
        supp=defaultdict(set)
        for i,f in row(key).items():
            for ex,cf in f.terms():
                if ex[list(g).index('hF')]: continue
                for k in names_in(ex,list(g)):
                    supp[k].add((int(i),int(sum(ex[16:24]))))
        rows[key]={k:pareto(vals) for k,vals in supp.items()}
    # Include every interval boundary determined by the emitted supports;
    # the JSON defines exact weights at arbitrary rational or real w.
    print("Log-regular, hF=0. Weights in units of ord(T); * is the whole row.")
    for w in [0,Fraction(1,2),1,Fraction(3,2)]:
        print("w =",w)
        for key,vals in rows.items():
            print(key,format_minima(vals,(w,)))
    _,raw=irr.exact_rows(ROWS)
    gen=irr.NAMES
    reg={}
    general={}
    for key,f in zip(ROWS,raw):
        all_terms=defaultdict(set)
        supp=defaultdict(set)
        for ex,cf in f.terms():
            # t^i x^a, order-p derivative loss on bounded positions s,y.
            n=sum(j*(ex[gen.index('s'+str(j))]+ex[gen.index('y'+str(j))]) for j in range(1,irr.MAXJET+1))
            v=(int(ex[gen.index('t')]),int(ex[gen.index('x')]),int(n))
            counts=tuple(int(sum(ex[gen.index(name)] for name in [root]+[root+str(j) for j in range(1,irr.MAXJET+1)])) for root in ("s","y"))
            for k in names_in(ex,gen):
                supp[k].add(v)
                all_terms[k].add((*v,*counts))
        general[key]={k:sorted(vals) for k,vals in all_terms.items()}
        reg[key]={k:pareto(vals) for k,vals in supp.items()}
    print("Generic position. Weights in units of ord(t), after X78's pure curvature normalization.")
    for m,p in [(1,1),(Fraction(1,2),1),(Fraction(3,2),2),(0,2)]:
        print("m+,p =",m,p)
        for key,vals in reg.items(): print(key,format_minima(vals,(m,p)))
    # Check the three regimes of the intermediate-centre C3 explicitly.
    for m in (1,2,3):
        layer={}
        level=None
        for ex,coeff in raw[0].terms():
            order=sum(j*(ex[gen.index('s'+str(j))]+ex[gen.index('y'+str(j))]) for j in range(1,irr.MAXJET+1))
            weight=4*ex[gen.index('t')]-m*ex[gen.index('x')]-4*order
            if level is None or weight<level:
                level,layer=weight,{}
            if weight==level: layer[ex]=coeff
        print("critical C3 at m =",m,"/4:",irr.R.from_dict(layer))
    out={"log_regular_h0":rows,"generic_position":reg,"arbitrary_position":general}
    (OUT/"face_weights.json").write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n')
    print("complete")
if __name__=="__main__": main()
