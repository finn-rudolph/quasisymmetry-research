"""M123: msolve on the eps-lines (rays) of random rational directions Q = (1, a, b), mod a prime (CLAIM-level sample).

For each direction the system P^_i(w; Q, eps) in (A, B, C, Y, Z, eps) (no guard needed: h g s = a b is constant and
non-zero); `[1]` means: no stage-10 jet on the whole ray t Q (t != 0) modulo p, eps = 0 included.
usage: swarm/sw run M123 swarm/M123/lane/ray_sample.py RESIDUALS N PRIME SEED OUTDIR
Prints one line per direction and a summary; exit status 3 if a run has no answer, 1 if some direction is not [1].
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from param_system import build  # noqa: E402
from qslib import msolve  # noqa: E402


def main():
    res, n, prime, seed, outdir = sys.argv[1:]
    n, prime = int(n), int(prime)
    rnd = random.Random(int(seed))
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    units, other, noans = 0, [], []
    for k in range(n):
        while True:
            a = rnd.choice([1, -1]) * rnd.randint(1, 30) / rnd.randint(1, 7)
            b = rnd.choice([1, -1]) * rnd.randint(1, 30) / rnd.randint(1, 7)
            if a and b:
                break
        from fractions import Fraction
        fa, fb = Fraction(a).limit_denominator(7), Fraction(b).limit_denominator(7)
        ta, tb = f'({fa.numerator})/{fa.denominator}', f'({fb.numerator})/{fb.denominator}'
        ctx, ps = build(res, ['e'], '1', ta, tb, 'e')
        path = out / f'ray_{k}.ms'
        msolve.write_input(str(path), ps, prime)
        run = msolve.run_msolve(str(path), timeout=300, threads=1)
        ans = run.answer
        if not ans.ok:
            noans.append((fa, fb)); tag = 'NO ANSWER'
        elif ans.is_unit:
            units += 1; tag = '[1]'
        else:
            other.append((fa, fb)); tag = 'NOT [1]'
        print(f'direction (1, {fa}, {fb}): {tag} ({run.seconds:.1f} s)', flush=True)
        path.unlink(missing_ok=True)
    print(f'SUMMARY: {units} of {n} directions [1] mod {prime}; not [1]: {other}; no answer: {noans}')
    return 3 if noans else (1 if other else 0)


if __name__ == '__main__':
    sys.exit(main())
