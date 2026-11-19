# Last updated 2026-11-18 22:48 by X37
"""Compute necessary univariate eliminants on the diagonal chart r2=r3=0."""
import argparse
import contextlib
import hashlib
import io
import json
import math
from pathlib import Path
from itertools import combinations
from conditional import system_on_diagonal
from parity import simplify

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--level",type=int,choices=[9,10],default=9)
ap.add_argument("--direct-b",action="store_true")
ap.add_argument("--export",type=Path,help="write the primitive integer input to an independent checker")
args = ap.parse_args()
with contextlib.redirect_stdout(io.StringIO()):
    original_names, original_rows = system_on_diagonal(True,args.level)
names, rows, scaling = simplify(original_names,original_rows)
print("Variables",names,"scaling",scaling,"inverted B",not args.direct_b,flush=True)
ih,ib,iw = map(names.index,("H","B","W"))
ctx = rows[0][2].context()


def strip(f, units):
    if not f:
        return f
    divisor = tuple(e if i in units else 0 for i,e in enumerate(f.term_content().degrees()))
    if any(divisor):
        f = f // ctx.term(exp_vec=divisor)
    return f/f.leading_coefficient()


first = []
for _,lab,f in rows:
    if not args.direct_b:
        d = f.degrees()[ib]
        f = ctx.from_dict({tuple(d-e if i==ib else e for i,e in enumerate(m)):c for m,c in f.to_dict().items()})
    first.append((lab,strip(f,(ih,ib))))
if args.export:
    encoded = {}
    for lab,f in first:
        den = math.lcm(*(int(c.q) for c in f.coeffs()))
        dictionary = [(list(map(int,m)),int(c*den)) for m,c in f.to_dict().items()]
        content = math.gcd(*(c for _,c in dictionary))
        encoded[lab] = [[m,str(c//content)] for m,c in sorted(dictionary)]
    data = dict(level=args.level, scaling=scaling, names=names,
                inverse_b=not args.direct_b, equations=encoded)
    args.export.write_text(json.dumps(data,separators=(",",":"))+"\n")
# If the input rows have a common zero, each retained nonzero Sylvester resultant vanishes there.
second = [(lab,f) for lab,f in first if not f.degrees()[ib]]
for (left,f),(right,g) in combinations(first,2):
    if not (f.degrees()[ib] or g.degrees()[ib]):
        continue
    out = strip(f.resultant(g,ib),(ih,))
    if out and not any(out == v for _,v in second):
        second.append((f"{left}/{right}",out))

second.sort(key=lambda item:item[1].total_degree())
print("After B, degrees (H,W)",[(int(f.degrees()[ih]),int(f.degrees()[iw])) for _,f in second],flush=True)
gcd = None
degrees = []


def accumulate(label,f):
    global gcd
    if not f:
        return
    assert not f.degrees()[iw] and not f.degrees()[ib]
    f = strip(f,(ih,))
    gcd = f if gcd is None else gcd.gcd(f)
    degrees.append((int(f.total_degree()),int(gcd.total_degree())))
    digest = hashlib.sha256(str(f).encode()).hexdigest()
    print(label,"degree",f.total_degree(),"sha256",digest,"gcd degree",gcd.total_degree(),flush=True)


for lab,f in second:
    if not f.degrees()[iw]:
        accumulate(lab,f)
for (a,f),(b,g) in combinations(second,2):
    if gcd is not None and gcd.is_constant():
        break
    if f.degrees()[iw] or g.degrees()[iw]:
        accumulate(a+" ; "+b,f.resultant(g,iw))
if gcd is None or not gcd.is_constant():
    print("Unresolved H factor",str(gcd)[:500])
    raise SystemExit(1)
else:
    if args.level == 9 and not args.direct_b:
        assert degrees == [(31,31),(33,8),(51,0)], degrees
    print("EXACT: no simultaneous zero with h*b1 nonzero")
