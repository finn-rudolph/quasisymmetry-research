"""M123: Singular's std and lift for M119's residual system on a family (lane/param_system.py):
is the ideal the unit ideal (with guards: after the Rabinowitsch rows), and the cofactors of 1.

usage: swarm/sw run M123 swarm/M123/lane/singular_lift.py RESIDUALS PARAMS H G S EPS CHAR OUTPREFIX
          [--guards G1,..] [--no-lift] [--timeout S]
  CHAR 0 (exact over Q) or a prime. Writes OUTPREFIX.sing (the script) and, with lift, OUTPREFIX.lift.txt:
  the cofactors c_1..c_n (one per line, Singular text), with sum c_i f_i = 1, f the system (plus guard rows
  u_k * G_k - 1 in new variables u_k). Prints the run summary. Exit status 3 if Singular did not finish.
"""
import sys
import time
sys.path.insert(0, 'swarm/M123/lane')
from param_system import build, parse_poly
from qslib import singular


def main():
    args = sys.argv[1:]
    guards, lift, timeout = [], True, 3000
    if '--guards' in args:
        k = args.index('--guards'); guards = args[k + 1].split(','); del args[k:k + 2]
    if '--no-lift' in args:
        lift = False; args.remove('--no-lift')
    if '--timeout' in args:
        k = args.index('--timeout'); timeout = float(args[k + 1]); del args[k:k + 2]
    res, params, h, g, s, eps, char, prefix = args
    params = params.split(',')
    ctx, ps = build(res, params, h, g, s, eps)
    names = list(ctx.names())
    polys = list(ps)
    if guards:
        import flint
        uvars = [f'u{k}' for k in range(len(guards))]
        ctx2 = flint.fmpq_mpoly_ctx.get(tuple(names + uvars), 'degrevlex')
        def lift_ctx(f):
            return ctx2.from_dict({tuple(m) + (0,) * len(uvars): c for m, c in zip(f.monoms(), f.coeffs())})
        polys = [lift_ctx(f) for f in polys]
        for k, gtxt in enumerate(guards):
            gp = lift_ctx(parse_poly(ctx, gtxt))
            polys.append(gp * ctx2.gens()[len(names) + k] - 1)
        names = names + uvars
    char = int(char)
    script = '\n'.join([
        singular.ring(char, names),
        singular.ideal(polys, names, char=char if char else None, name='I'),
        'int t0 = timer;',
        'option(redSB);',
        'ideal G = std(I);',
        singular.emit('G', 'G'),
        singular.emit('nG', 'size(G)'),
        'int t1 = timer;',
        singular.emit('tstd', 't1 - t0'),
    ] + ([
        'matrix T = lift(I, ideal(1));',
        'int t2 = timer;',
        singular.emit('tlift', 't2 - t1'),
        f'write(":w {prefix}.lift.txt", T);',
        'poly chk = 0; int i; for (i = 1; i <= ncols(I); i++) { chk = chk + I[i] * T[i, 1]; }',
        singular.emit('check', 'chk'),
        'int nt = 0; for (i = 1; i <= ncols(I); i++) { nt = nt + size(T[i, 1]); }',
        singular.emit('terms', 'nt'),
    ] if lift else []))
    open(prefix + '.sing', 'w').write(script)
    t = time.time()
    run = singular.run(script, timeout=timeout, max_rss_gb=4.5)
    print(run.summary(), flush=True)
    if not run.ok:
        print('NO ANSWER:', run.reason); return 3
    v = run.values
    print(f'std: {v["nG"]} elements, G = {v["G"][:80]}, {v["tstd"]} s')
    if lift:
        print(f'lift: {v["tlift"]} s; cofactor terms {v["terms"]}; sum c_i f_i = {v["check"]}')
    print(f'wall {time.time() - t:.1f} s')
    return 0


if __name__ == '__main__':
    sys.exit(main())
