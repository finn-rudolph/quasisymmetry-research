"""Read-only re-derivation of the bands stored by X106. Also compare each original M152 top form."""
import json
import math
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"lean/gen"))
from stored_weighted import module_name, pack, ratio, reader, weight


def stored(parts, archived):
    """Read both components of every block in file and declaration order."""
    sources,bands=[],[]
    for p in parts:
        text=(subprocess.check_output(["git","show","5f535a9:"+p.relative_to(ROOT).as_posix()],
                                      cwd=ROOT,text=True) if archived else p.read_text())
        blocks=re.findall(r"def (band\d+) : Poly × Poly :=\s+\(⟨(\[.*?\]), (\d+)⟩, ⟨(\[.*?\]), (\d+)⟩\)",text,re.S)
        assert blocks
        for name,source,den,ls,sd in blocks:
            assert sd==den
            sources.append((name,source,den))
            for a,b,m in re.findall(r"\(Int\.(?:ofNat \(nat_lit (\d+)\)|negSucc \(nat_lit (\d+)\)), nat_lit (\d+)\)",ls):
                bands.append((int(a) if a else -int(b)-1,int(m)))
    return sources,bands


def inspect(path):
    data=json.loads(path.read_text())
    items=iter(i for i in data["residuals"] if "weights" in i)
    expects={s["eq"]:s["value"] for s in data["steps"] if s["op"]=="expect"}
    base=module_name(path)+"Weights"

    class Probe(reader(path)):
        def say(self,*args):
            pass
        def top_form(self,f,w):
            top,form=super().top_form(f,w)
            item=next(items)
            name=item["name"]
            assert ratio(top)==Fraction(item["top_weight"])
            if name in expects:
                assert form==self.poly(expects[name])
            ws=[ratio(w[n]) if n in w else 0 for n in self.vars]
            k=math.lcm(*(v.denominator for v in ws))
            ws=[int(k*v) for v in ws]
            d=k*ratio(top)
            assert d.denominator==1
            den,terms=pack(f)
            original=[(c,m) for c,m in terms if weight(ws,m)==d]
            mathematical=[(c,m) for c,m in terms if int(weight(ws,m))==int(d)]
            ed,expected=pack(form)
            assert [(c*ed,int(m)) for c,m in mathematical]==[(c*den,int(m)) for c,m in expected]
            # Read the actual second components of the emitted blocks, in chunk order.
            parts=sorted((ROOT/"lean/QS/Data").glob(base+name+"Part*.lean"),
                         key=lambda p:int(p.stem.split("Part")[-1]))
            assert parts
            old_src,before=stored(parts,True)
            new_src,after=stored(parts,False)
            assert old_src==new_src and all(int(sd)==den for _,_,sd in new_src)
            assert before==[(c,int(m)) for c,m in original]
            assert after==[(c,int(m)) for c,m in mathematical]
            m=mathematical[0][1]
            actual=weight(ws,m)
            print(f"{base}.{name}\t{len(before)}\t{len(after)}\t{len(mathematical)}\t{type(actual).__name__}({actual})"
                  f" == Fraction({d},1): {actual==d}\t{actual==int(d)}")
            return top,form

    checker=Probe(path)
    checker.load_inputs()
    checker.make_ring()
    checker.chart_static(data["chart"])
    checker.residuals()


print("row\tX106 band terms\tX118 band terms\tM152 top terms\tX106 comparison\tcomparison with integer degree")
for path in sorted((ROOT/"swarm/M152/cert").glob("static*.json")):
    inspect(path)
