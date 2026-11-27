# Last updated 2026-11-26 23:46 by X47
"""On h=0, eliminate g1 and higher coordinates with guarded pivots in s,z. Decide each stated chart by exact std."""
import argparse
import hashlib
import pickle
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
from qslib import singular
from native import j48

def norm(f):
    return f / f.leading_coefficient() if f else f

def interreduce(rows, guards):
    basis = {}
    for f in sorted(rows, key=len):
        while f:
            for g in guards:
                while not f % g:
                    f = f / g
            m = f.monoms()[0]
            if m not in basis:
                basis[m] = norm(f)
                break
            f = f - basis[m] * f.leading_coefficient()
    return list(basis.values())

def eliminate(rows, ctx, names, s, z, guards):
    gens = ctx.gens()
    rows = interreduce(rows, guards)
    while True:
        options = []
        for i, f in enumerate(rows):
            for v,d in enumerate(f.degrees()):
                if d != 1 or gens[v] in (s,z):
                    continue
                cf = f.derivative(v)
                if any(deg and gens[j] not in (s,z) for j,deg in enumerate(cf.degrees())):
                    continue
                factors = [norm(g) for g,_ in cf.factor()[1]]
                new = [g for g in factors if g not in guards]
                if any(g.degrees()[names.index('s')] for g in new):
                    continue
                key = (names[v]!='g1', bool(new), len(new), -int(names[v][1]) if names[v].startswith('k') else 0, len(f))
                options.append((key, i, v, cf, new))
        if not options:
            return rows
        _, i, v, cf, new = min(options, key=lambda entry: entry[0])
        nr = cf*gens[v]-rows[i]
        guards.extend(new)
        print('solve', names[v], 'coeff', cf, 'new guards', list(map(str,new)), flush=True)
        out = []
        for j,f in enumerate(rows):
            if j == i:
                continue
            d = f.degrees()[v]
            if d:
                parts = j48.split_var(f, v, ctx)
                f = sum((c*nr**k*cf**(d-k) for k,c in parts.items()), ctx.constant(0))
            out.append(f)
        rows = interreduce(out, guards)

def run(args):
    src = Path(args.core).read_bytes()
    names, dicts = pickle.loads(src)
    ctx = fmpq_mpoly_ctx.get(tuple(names), ordering='degrevlex')
    rows = [ctx.from_dict({m:fmpq(*c) for m,c in d.items()}) for d in dicts]
    s,z,g1 = (ctx.gen(names.index(n)) for n in ('s','k3v3','g1'))
    assert any(f == s*g1 + 16*z*z - 2*z for f in rows)
    print('input',args.core, hashlib.sha256(src).hexdigest(), 'chart',args.z,flush=True)
    guards = [s, z, z-ctx.constant(fmpq(1,8))]
    if args.z:
        val = Fraction(args.z)
        assert val not in (0, Fraction(1,8))
        rows = [f.subs({'k3v3': fmpq(val.numerator,val.denominator)}) for f in rows]
        guards = [s]
    rows = eliminate(rows,ctx,names,s,z,guards)
    active = [n for j,n in enumerate(names) if any(f.degrees()[j] for f in rows+guards)]
    guard = ctx.constant(1)
    for g in guards:
        guard *= g
    print('residual',[(len(f),int(f.total_degree())) for f in rows], 'variables',active,'guards',list(map(str,guards)),flush=True)
    if args.save:
        reduced = [({tuple(int(m[names.index(n)]) for n in active): (int(c.p), int(c.q)) for m,c in f.terms()}) for f in rows+[guard]]
        Path(args.save).write_bytes(pickle.dumps((active,reduced)))
        print('residual degrees', [tuple(f.degrees()[names.index(n)] for n in active) for f in rows],flush=True)
        return
    script = [singular.ring(args.p, active+['inv']), 'option(redSB);',
              singular.ideal(rows,char=args.p), 'ideal T = I, inv*('+singular.poly(guard,char=args.p)+')-1;',
              'ideal B = std(T);', singular.emit('unit','reduce(1,B) == 0')]
    ans = singular.run('\n'.join(script),timeout=args.time,cores='4-7',max_rss_gb=2.6)
    print('char',args.p, ans.summary(), ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok or ans.values['unit'] != '1':
        raise SystemExit(3)
if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('core')
    ap.add_argument('--z',default='')
    ap.add_argument('--save',default='')
    ap.add_argument('--p',type=int,default=0)
    ap.add_argument('--time',type=int,default=150)
    run(ap.parse_args())
