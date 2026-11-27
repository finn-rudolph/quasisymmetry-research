# Last updated 2026-11-26 23:45 by X47
"""Export the native stage-9 equations at h=0 over Q and inspect their triangular structure."""
import hashlib
import pickle
import sys
from pathlib import Path
from flint import fmpq_mpoly_ctx
sys.path.insert(0, 'swarm/M48')
import j48

def strip(f, ctx, parameters):
    if not f:
        return f, None
    e = tuple(v if i in parameters else 0 for i, v in enumerate(f.term_content().monoms()[0]))
    monomial = ctx.from_dict({e: 1})
    return (f / monomial) / f.leading_coefficient(), e if any(e) else None

def core(stage=9):
    j48.strip_par_content = strip
    ctx, names, rows, par, _ = j48.build_raw(stage, '0', 'sym', 0, quiet=True)
    rows, pivots, guards, _ = j48.eliminate(rows, ctx, names, par, verbose=False)
    print('pivots', pivots, 'guards', guards)
    variables = j48.active(rows, names)
    indices = [names.index(n) for n in variables]
    forms = [{tuple(m[i] for i in indices): (int(c.p), int(c.q)) for m,c in f.terms()} for f in rows]
    print('variables',variables,'row hash',hashlib.sha256(repr([sorted(d.items()) for d in forms]).encode()).hexdigest())
    return variables, forms

if __name__ == '__main__':
    names, forms = core(int(sys.argv[2]) if len(sys.argv)>2 else 9)
    ctx = fmpq_mpoly_ctx.get(tuple(names), ordering='degrevlex')
    from flint import fmpq
    for i,d in enumerate(forms):
        f = ctx.from_dict({m:fmpq(*c) for m,c in d.items()})
        print(i, len(f), [n for n,deg in zip(names,f.degrees()) if deg], str(f) if len(f)<17 else '')
    dest = Path(sys.argv[1])
    dest.write_bytes(pickle.dumps((names,forms)))
