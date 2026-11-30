"""M120 referee: every term of every selected equation (a = 0) contains a deviation r_k, i_k or t_k (result.md Sec. 5)."""
import json, re, sys
for f in sys.argv[1:]:
    d = json.load(open(f))
    bad = 0; n = 0
    for grp, polys in d["groups"].items():
        for p in polys:
            for term in re.findall(r"[+-]?[^+-]+", p):
                n += 1
                vs = {fac.split("^")[0] for fac in term.lstrip("+-").split("*") if not fac[0].isdigit()}
                if not any(re.fullmatch(r"[ri]\d+|t\d+j1", v) for v in vs):
                    bad += 1
    print(f"{f}: {n} terms, {bad} without a deviation")
