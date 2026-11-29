"""R13 strategy test T1: is 1 in the ideal of M119's ten stage-10 residual numerators with the parameters (h, g, s)
as VARIABLES and h*g*s inverted, mod p?  (M119 REVIEW, open question 1: (AX)(i) at stage 10 for every complex
(h0, g0, s0) with h0 g0 s0 != 0, relative to M119's generator.)  A [1] mod p is a CLAIM, not a proof; the point
of the test is the price (time, memory) of the uniform statement in M119's compact presentation.

usage: swarm/sw run ORCH rounds/R13/strategy/t1_m119_unit.py RESIDUALS OUTDIR MODE [args]
  RESIDUALS: full_residuals.txt written by swarm/M119/review/gen_full.py (lines 'sh sg ss : numerator' in
             A, B, C, Y, Z, h, g, s; regenerate: copy swarm/M119/lane/ to D, then
             swarm/sw run ORCH swarm/M119/review/incopy.py D python3 $PWD/swarm/M119/review/gen_full.py)
  MODE full  [prime] [threads] [timeout]      parameters as variables, guard h*g*s
  MODE point h g s [prime] ...                 a rational parameter point (calibration)
  MODE line  h s [prime] ...                   g free, h and s fixed (guard g)
  MODE plane h [prime] [threads] [timeout]     g, s free, h fixed (guard g*s)
"""
import hashlib, sys, time
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from qslib import msolve

VARS = ('A', 'B', 'C', 'Y', 'Z', 'h', 'g', 's')


def read(path):
    polys = []
    for line in Path(path).read_text().splitlines():
        if not line.strip():
            continue
        head, num = line.split(':', 1)
        polys.append(msolve.parse_polynomial(num.strip(), VARS))
    return polys


def specialise(poly, fix):
    """fix: {index: Fraction}; returns a dict over the same VARS with those exponents zeroed."""
    out = {}
    for mon, c in poly.items():
        v = Fraction(c)
        e = list(mon)
        for i, val in fix.items():
            v *= val ** e[i]
            e[i] = 0
        if v:
            out[tuple(e)] = out.get(tuple(e), 0) + v
    return {m: c for m, c in out.items() if c}


def main():
    res, outdir, mode, *rest = sys.argv[1:]
    sha = hashlib.sha256(Path(res).read_bytes()).hexdigest()
    print(f'residuals {res} sha256 {sha}', flush=True)
    polys = read(res)
    print(f'{len(polys)} numerators, terms {[len(p) for p in polys]}', flush=True)
    Path(outdir).mkdir(parents=True, exist_ok=True)
    if mode == 'full':
        prime, threads, timeout = (int(rest[0]) if rest else 65521), (int(rest[1]) if len(rest) > 1 else 2), \
            (int(rest[2]) if len(rest) > 2 else 1500)
        guards = [{(0, 0, 0, 0, 0, 1, 1, 1): 1}]
        name = f'full_p{prime}'
    elif mode == 'point':
        h, g, s = (Fraction(x) for x in rest[:3])
        prime, threads, timeout = (int(rest[3]) if len(rest) > 3 else 65521), 2, (int(rest[5]) if len(rest) > 5 else 600)
        polys = [specialise(p, {5: h, 6: g, 7: s}) for p in polys]
        guards = []
        name = f'point_{h}_{g}_{s}_p{prime}'.replace('/', 'o')
    elif mode == 'line':
        h, s = (Fraction(x) for x in rest[:2])
        prime, threads, timeout = (int(rest[2]) if len(rest) > 2 else 65521), (int(rest[3]) if len(rest) > 3 else 2), \
            (int(rest[4]) if len(rest) > 4 else 1500)
        polys = [specialise(p, {5: h, 7: s}) for p in polys]
        guards = [{(0, 0, 0, 0, 0, 0, 1, 0): 1}]
        name = f'line_h{h}_s{s}_p{prime}'.replace('/', 'o')
    elif mode == 'plane':
        h = Fraction(rest[0])
        prime, threads, timeout = (int(rest[1]) if len(rest) > 1 else 65521), (int(rest[2]) if len(rest) > 2 else 2), \
            (int(rest[3]) if len(rest) > 3 else 1500)
        polys = [specialise(p, {5: h}) for p in polys]
        guards = [{(0, 0, 0, 0, 0, 0, 1, 1): 1}]
        name = f'plane_h{h}_p{prime}'.replace('/', 'o')
    else:
        raise SystemExit('unknown mode')
    path = Path(outdir) / f'{name}.ms'
    info = msolve.write_input(path, polys, prime, VARS, guards=guards)
    print(f'input {path}: vars {info.variables}, {info.n_polys} polys, sha256 {info.sha256}', flush=True)
    t = time.time()
    run = msolve.run_msolve(str(path), timeout=timeout, mode='g2', threads=threads)
    print(run.summary(), flush=True)
    ans = run.answer
    if not ans.ok:
        print(f'NO ANSWER ({ans.reason}) after {time.time() - t:.0f} s: not a result', flush=True)
        sys.exit(3)
    print('UNIT [1]' if ans.is_unit else f'NOT UNIT: {len(ans.basis)} elements, vdim {ans.vdim()}', flush=True)


if __name__ == '__main__':
    main()
