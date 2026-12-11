"""Regenerate bounded proofs for the large stored clearing and resultant checks.

    swarm/sw run X134 lean/gen/stored_checker_replay.py

Only public proof files are written. Frozen statements, certificates and their
source provenance remain the input to the replay.
"""
import ast
import math
import re
from pathlib import Path

from series_windows import TERM

LEAN = Path(__file__).resolve().parents[1]
CLEARINGS = {"M155Clearing"+r for r in ("R3H04","R4H13","R5H22","R6H31","R7H40")}
COLUMN_GRIDS = {"M164RA","M164RB"}
GRIDS = {
    "M152ElimRUY3PY34", "M152ElimRUY3PY45", "M152ElimRVY34", "M152ElimRVY3P",
    "M152ElimRVY45", "M152ElimY45", "M152Elimr1", "M155ElimG1", "M155ElimG2", "M155ElimH",
}


def direct(mod):
    st = mod+"Accept"
    return (f"namespace QS\n\npublic theorem {st}.proof : {st} := by\n"
            f"  unfold {st}\n  decide +kernel\n\nend QS", [])


def join_intervals(c, pieces):
    if len(pieces)==1:
        return pieces[0][2]
    mid = len(pieces)//2
    a,b,end = pieces[0][0],pieces[mid][0],pieces[-1][1]
    return (f"(join {c} {a} {b-a} {end-b}\n    "
            +join_intervals(c,pieces[:mid])+"\n    "+join_intervals(c,pieces[mid:])+")")


def clearing_proof(mod, count):
    st = mod + "Accept"
    if mod not in CLEARINGS:
        return direct(mod)
    c = "Cert.Data."+mod+".cert"
    pieces = []
    lines = ["namespace QS", "open Cert.Place.ClearingReplay", "set_option Elab.async false",
             "set_option maxRecDepth 32000"]
    for start in range(0,count,32):
        n = min(32,count-start)
        name = "terms"+str(start)
        lines.append(f"private theorem {name} : interval {c} {start} {n} = true := by decide +kernel")
        pieces.append((start,start+n,name))

    lines += [f"private theorem allTerms : interval {c} 0 {count} = true :=\n  "+join_intervals(c,pieces),
              f"public theorem {st}.proof : {st} := by\n  unfold {st} Cert.Place.checkClearing\n"
              f"  rw [substitute {c} {count} (by decide +kernel) allTerms]\n  decide +kernel",
              "end QS"]
    return "\n\n".join(lines), ["QS.Lib.CertClearingReplay"]


def grid_proof(mod, bounds, modulus_exponent):
    if mod in COLUMN_GRIDS:
        st = mod + "Accept"
        return (f"namespace QS\n\npublic theorem {st}.proof : {st} :=\n"
                f"  Cert.{mod}Columns.accepted\n\nend QS", ["QS.Proofs."+mod+"Columns"])
    if mod not in GRIDS:
        return direct(mod)
    st = mod+"Accept"
    c = "Cert.Data."+mod+".cert"
    ds = "["+", ".join(map(str,bounds))+"]"
    count = math.prod(d+1 for d in bounds)
    chunk = 12 if modulus_exponent>=9000 else 32
    pieces = []
    lines = ["namespace QS","open Cert.ElimReplay","set_option Elab.async false",
             "set_option maxRecDepth 32000"]
    for start in range(0,count,chunk):
        n = min(chunk,count-start)
        name = "points"+str(start)
        lines.append(f"private theorem {name} : interval {c} {ds} {start} {n} = true := by decide +kernel")
        pieces.append((start,start+n,name))
    args = c+" "+ds
    lines += [f"private theorem allPoints : interval {args} 0 {count} = true :=\n  "+join_intervals(args,pieces),
              f"public theorem {st}.proof : {st} :=\n  ⟨by decide +kernel, "
              f"cover {args} {count} (by decide +kernel) (by decide +kernel) allPoints⟩",
              "end QS"]
    return "\n\n".join(lines), ["QS.Lib.CertGridReplay"]


def frozen_grid(src):
    num_vars = int(re.search(r"^  r := (\d+)",src,re.M)[1])
    def operand(field):
        row = re.search(r"^  "+field+r" := (.+)$",src,re.M)[1]
        # Only the monomial codes enter the individual variable degree bounds.
        return ast.literal_eval(TERM.sub(lambda m: "(0,"+m[3]+")",row))
    f,g = operand("f"),operand("g")
    def degree(p,i):
        return max(((m>>(8*i))&255 for q in p for _,m in q), default=0)
    bounds = [(len(g)-1)*degree(f,i)+(len(f)-1)*degree(g,i) for i in range(num_vars)]
    return bounds,int(re.search(r"^  K := (\d+)",src,re.M)[1])


def main():
    for mod in sorted(CLEARINGS | GRIDS | COLUMN_GRIDS):
        src = (LEAN/"QS/Data"/(mod+".lean")).read_text()
        if mod in CLEARINGS:
            table = src[src.index("def sourceNum_0 "):src.index("def sourceNum :")]
            content,imports = clearing_proof(mod,len(TERM.findall(table)))
        else:
            content,imports = grid_proof(mod,*frozen_grid(src))
        st = mod+"Accept"
        path = LEAN/"QS/Proofs"/(st+".lean")
        old = path.read_text()
        header = old.split("public import ")[0]
        text = (header+"public import QS.Statements."+st+"\n"
                +"".join("import "+m+"\n" for m in imports)+"\n"+content+"\n")
        if text!=old:
            path.write_text(text)


if __name__=="__main__":
    main()
