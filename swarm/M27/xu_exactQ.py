"""Exact-Q instance of (AX)(ii-a) in the (chi, u) jet model of X29 / M22 (no line conditions): over an axis-type
zero-strain second jet (a = 0, t = -r), at stage L, are alpha_y = ux_110 and alpha_z = ux_101 in the radical of the ideal
of the stage-L compatibility equations?  mode export: writes a Singular script (std over Q, then for each target g the
smallest m <= 4 with g^m in I, and the lift T with  g^m = sum_i T_i E_i); mode verify: checks the identities with
python-flint (fmpq_mpoly), independently of Singular.
mode rab: writes for each target g the Rabinowitsch system (E_i, 1 - tt g) for Singular std and slimgb over Q (answer 1 = g in
the radical; exact, but without an independent certificate).
Usage: swarm/sw run M27 swarm/M27/xu_exactQ.py export 10 0,1,1,-2,2 swarm/M27/runs/xuQ ;  Singular -q <stem>.sing > <stem>.out ;
       swarm/sw run M27 swarm/M27/xu_exactQ.py verify 10 0,1,1,-2,2 swarm/M27/runs/xuQ
       swarm/sw run M27 swarm/M27/xu_exactQ.py rab 10 0,1,1,-2,2 swarm/M27/runs/xuQ ;  Singular -q <stem>_rab<t>_<alg>.sing"""
import sys, re, json
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M22')
from fractions import Fraction
from line_model import build, u2_coords
from slice_cert import qstr

def model(L, pars):
    M = build(L, pars, 0, line=False, verbose=False)
    names = list(M.names)
    u2 = u2_coords(M)
    eqs = [e for e in M.eqs if e]
    targets = [u2['ux_110'], u2['ux_101']]
    active = sorted(set(j for e in eqs + targets for j, d in enumerate(e.degrees()) if d > 0))
    return M, names, eqs, active, targets

mode, L, pars, stem = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(','), sys.argv[4]
M, names, eqs, active, targets = model(L, pars)
vs = [names[j] for j in active]
print('model over Q: %d equations, variables %s, W = %s' % (len(eqs), vs, M.ranktwo()), flush=True)
if mode == 'export':
    with open(stem + '.sing', 'w') as fh:
        fh.write('ring r = 0,(%s),dp;\noption(redSB);\n' % ','.join(vs))
        fh.write('ideal I = %s;\n' % ',\n'.join(qstr(e, names) for e in eqs))
        fh.write('ideal G = std(I);\nprint("STD_SIZE"); size(G);\n')
        for t, g in enumerate(targets):
            fh.write('poly g%d = %s;\nint m%d = 0; poly pw%d = 1;\n' % (t, qstr(g, names), t, t))
            fh.write('for (int i%d = 1; i%d <= 4; i%d++) { pw%d = pw%d*g%d; if (reduce(pw%d, G) == 0) { m%d = i%d; break; } }\n' % ((t,) * 9))
            fh.write('print("POWER%d"); m%d;\n' % (t, t))
            fh.write('if (m%d > 0) { matrix T%d = lift(I, ideal(pw%d)); print("LIFT%d"); print(T%d); print("ENDLIFT%d"); }\n' % ((t,) * 6))
        fh.write('quit;\n')
    print('EXPORTED', stem + '.sing')
elif mode == 'rab':
    # Rabinowitsch form: for each target g the ideal (E_i, 1 - tt g) over Q; Singular std / slimgb must return 1
    for t, g in enumerate(targets):
        for alg in ('std', 'slimgb'):
            fn = '%s_rab%d_%s.sing' % (stem, t, alg)
            with open(fn, 'w') as fh:
                fh.write('ring r = 0,(%s,tt),dp;\n' % ','.join(vs))
                fh.write('ideal I = %s;\n' % ',\n'.join(qstr(e, names) for e in eqs))
                fh.write('poly g = %s;\nideal J = I, 1 - tt*g;\nideal G = %s(J);\n' % (qstr(g, names), alg))
                fh.write('print("RAB %d %s size"); size(G); print("RAB %d %s basis"); if (size(G) < 3) { G; }\nquit;\n' % (t, alg, t, alg))
            print('EXPORTED', fn)
else:
    from flint import fmpq_mpoly_ctx, fmpq, Ordering
    txt = open(stem + '.out').read()
    ctx = fmpq_mpoly_ctx.get(vs, Ordering.degrevlex)
    gens = dict(zip(vs, ctx.gens()))
    def conv(f):
        d = {}
        for m, c in f.to_dict().items():
            d[tuple(m[j] for j in active)] = fmpq(int(c.numerator), int(c.denominator)) if hasattr(c, 'numerator') else fmpq(int(c))
        return ctx.from_dict(d)
    E = [conv(e) for e in eqs]
    def parse(sx):
        sx = sx.strip()
        if sx in ('', '0'):
            return ctx.from_dict({})
        return eval(re.sub(r'\^', '**', re.sub(r'(\d+)/(\d+)', r'fmpq(\1,\2)', sx)), {'fmpq': fmpq, **gens})
    ok = True
    for t, g in enumerate(targets):
        mm = re.search(r'POWER%d\s*\n\s*(\d+)' % t, txt)
        mpow = int(mm.group(1))
        print('target %d: smallest power in the ideal: %d' % (t, mpow))
        if mpow == 0:
            ok = False; continue
        body = txt[txt.index('LIFT%d' % t) + 5 + len(str(t)):txt.index('ENDLIFT%d' % t)]
        rows = [r for r in body.replace('\n', '').split(',')]
        assert len(rows) == len(E), (len(rows), len(E))
        acc = ctx.from_dict({})
        nz = 0
        for r, e in zip(rows, E):
            q = parse(r)
            if not q.is_zero():
                nz += 1
                acc = acc + q * e
        good = (acc - conv(g) ** mpow).is_zero()
        print('   identity  g^%d = sum_i T_i E_i  with %d non-zero multipliers: %s' % (mpow, nz, 'VERIFIED' if good else 'FAILED'))
        ok &= good
    print('CERTIFICATE PASSED' if ok else 'CERTIFICATE FAILED')
