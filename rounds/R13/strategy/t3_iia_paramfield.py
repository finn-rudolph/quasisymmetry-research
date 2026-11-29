"""R13 strategy test T3: Groebner basis of M112's stage-15 (ii-a) system (17 polynomials, generic.coefficient_system)
plus the Rabinowitsch row z*r2 - 1, over the PARAMETER FIELD k(p, g) (p = rho, g = gamma), k = F_q or Q.  {1} says
that r2 is in the radical over k(rho, gamma), i.e. generically (known exactly from M112).  The point is the price
of a generic Groebner computation over the parameter field, the first step of a Groebner cover (explicit exceptional
strata), against Macaulay minors.  Optionally Singular's grobcov (Montes) for the explicit cover.

usage: swarm/sw run ORCH rounds/R13/strategy/t3_iia_paramfield.py CHAR {std|grobcov} [timeout] [target]
"""
import sys, time
from fractions import Fraction
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'swarm/M112/astra'))
import generic
from qslib import singular


def main():
    char, mode = int(sys.argv[1]), sys.argv[2]
    timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
    target = sys.argv[4] if len(sys.argv) > 4 else 'r2'
    system, params, variables = generic.coefficient_system('ii-a')
    names = list(variables) + list(params)
    polys = []
    for f in system:
        d = {}
        for ev, pc in f.items():
            for ep, c in pc.items():
                d[tuple(ev) + tuple(ep)] = Fraction(c)
        polys.append(d)
    # Rabinowitsch row in the variables (z first)
    allv = ['z'] + names
    polys = [{(0,) + k: v for k, v in f.items()} for f in polys]
    tz = tuple([1] + [int(v == target) for v in names])
    polys.append({tz: Fraction(1), tuple([0] * len(allv)): Fraction(-1)})
    vars_only = ['z'] + list(variables)
    script = [singular.ring(char, vars_only, params=list(params))]
    script.append(singular.ideal(polys, allv, char=char if char else None, name='I'))
    if mode == 'std':
        script += ['option(redSB);', 'ideal G = std(I);', singular.emit('n', 'size(G)'), singular.emit('G0', 'string(G[1])')]
    else:
        script = ['LIB "grobcov.lib";'] + script + ['list L = grobcov(I);', singular.emit('n', 'size(L)'),
                                                    singular.emit('L', 'string(L)')]
    t = time.time()
    run = singular.run('\n'.join(script), timeout=timeout, max_rss_gb=2.2)
    print(f'{mode} over char {char}({",".join(params)}), vars {vars_only}, target {target}: {run.summary()}', flush=True)
    if not run.ok:
        print(f'NO ANSWER ({run.reason}) after {time.time() - t:.0f} s: not a result', flush=True)
        sys.exit(3)
    v = run.values
    print(f'size {v["n"]}; first element / cover: {str(v.get("G0", v.get("L")))[:3000]}', flush=True)


if __name__ == '__main__':
    main()
