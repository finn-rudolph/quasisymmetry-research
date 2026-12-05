"""Exact characteristic-zero angular elimination from a completed coefficient transcript."""
from pathlib import Path
import sys
import sympy as s
from qslib import singular as sg


def main(source,guard,*extra):
    eq=[]
    for file in source.split(","):
        lines=Path(__file__).with_name(file).read_text().splitlines()
        assert lines[-1]=="complete"
        for line in lines:
            if " position coefficients " in line:
                eq.extend(s.sympify(line.split(" position coefficients ",1)[1]))
    assert eq
    z=s.Symbol("zi")
    eq.append(z*s.sympify(guard)-1)
    eq.extend(s.sympify(p) for p in extra)
    names=sorted(set().union(*(v.free_symbols for v in eq)),key=lambda p:(p.name in ("r","h","w"),p.name))
    ns=list(map(str,names))
    code=[sg.ring(0,ns,order="lp",name="rateRing"),sg.ideal(eq,ns),"option(redSB); ideal G=std(I);",
          sg.emit("size","size(G)"),sg.emit("dimension","dim(G)"),sg.emit("basis","G")]
    ret=sg.run("\n".join(code),timeout=180,max_rss_gb=2)
    if not ret.ok:
        print("unfinished",ret.reason)
        return 3
    print("input",source,"guard",guard,"variables",ns,"equations",len(eq))
    if extra:print("additional equations",list(extra))
    for k in ("size","dimension","basis"):print(k,ret.values[k])
    print("complete")
    return 0


if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
