"""M46: local multiplicities of the fibre scheme at a boundary point over a rational p (Singular, local ordering ds,
characteristic 0 by default).  I = (Phi_j(p; sigma, z + y)), j in rows.  Prints
  mu0   = dim O/(I + (l))            (l = a generic linear form in y: the slice of Lemma M)
  muB   = dim O/(I + (sigma, l))     (slice of the boundary scheme)
  dimI  = dim O/I (Krull dim), and the least N <= Nmax with sigma^N in I (the saturation exponent at the point).
usage: locmult.py chart z [p=1,-2,3/2] [rows=all|9|i,j,..] [l=1,2,3,5] [char=0] [Nmax=6] [timeout=600]
 chart: nr2 | ni2 | s2 ; z: 4 comma-separated rationals (chart coordinates of the point)"""
import sys, time
from fractions import Fraction
from m46lib import load_core, chart_nr2, chart_ni2, chart_s2, sing_poly, P0
from singrun import run_sing


def shifted(ch, z):
    """{(k, e1..e4): c} -> same polynomial in (sig, y) with S = z + y, as dict {(k, a1..a4): Fraction}"""
    from math import comb
    out = {}
    for (k, *e), c in ch.items():
        # expand prod (z_i + y_i)^{e_i}
        terms = {(): c}
        for zi, ei in zip(z, e):
            new = {}
            for key, v in terms.items():
                for a in range(ei + 1):
                    if zi == 0 and a != ei:
                        continue
                    w = v * comb(ei, a) * (zi ** (ei - a) if ei - a else 1)
                    new[key + (a,)] = new.get(key + (a,), 0) + w
            terms = new
        for key, v in terms.items():
            kk = (k,) + key
            out[kk] = out.get(kk, 0) + v
    return {k: v for k, v in out.items() if v}


def main():
    chart = sys.argv[1]
    z = [Fraction(v) for v in sys.argv[2].split(',')]
    p = tuple(Fraction(v) for v in (sys.argv[3] if len(sys.argv) > 3 else '1,-2,3/2').split(','))
    rows = sys.argv[4] if len(sys.argv) > 4 else 'all'
    lc = [int(v) for v in (sys.argv[5] if len(sys.argv) > 5 else '1,2,3,5').split(',')]
    char = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    Nmax = int(sys.argv[7]) if len(sys.argv) > 7 else 6
    tmo = int(sys.argv[8]) if len(sys.argv) > 8 else 600
    F = load_core()
    idx = list(range(19)) if rows == 'all' else list(range(5)) if rows == '9' else [int(v) for v in rows.split(',')]
    cf = {'nr2': chart_nr2, 'ni2': chart_ni2, 's2': chart_s2}[chart]
    names = ['sig', 'y1', 'y2', 'y3', 'y4']
    polys = []
    for j in idx:
        sh = shifted(cf(F[j], p), z)
        assert (0, 0, 0, 0, 0) not in sh, 'z is not a boundary zero of row %d' % j
        polys.append(sing_poly(sh, names))
    scr = 'ring r = %d,(sig,y1,y2,y3,y4),ds;\noption(redSB);\n' % char
    scr += 'ideal I = %s;\n' % ',\n'.join(polys)
    scr += 'poly l = %s;\n' % '+'.join('(%d)*y%d' % (c, i + 1) for i, c in enumerate(lc))
    scr += 'int t0 = timer; system("--ticks-per-sec", 100);\n'
    scr += 'ideal S1 = std(I + ideal(l)); print("mu0 " + string(vdim(S1)) + " dim " + string(dim(S1)) + " t " + string(timer - t0));\n'
    scr += 'ideal S2 = std(I + ideal(sig, l)); print("muB " + string(vdim(S2)) + " dim " + string(dim(S2)));\n'
    scr += 'print("sig in I+l: " + string(reduce(sig, S1) == 0));\n'
    scr += 'ideal S0 = std(I); print("dimI " + string(dim(S0)) + " mult " + string(mult(S0)) + " size " + string(size(S0)) + " t " + string(timer - t0));\n'
    scr += 'int N; for (N = 1; N <= %d; N++) { if (reduce(sig^N, S0) == 0) { print("sat exponent N = " + string(N)); break; } }\n' % Nmax
    scr += 'if (N > %d) { print("sig^%d not in I"); }\n' % (Nmax, Nmax)
    scr += 'ideal S3 = std(I + ideal(sig)); print("boundary scheme: dim " + string(dim(S3)) + " mult " + string(mult(S3)));\n'
    scr += 'quit;\n'
    out, why, sec, peak = run_sing(scr, timeout=tmo)
    print('chart', chart, 'z', [str(v) for v in z], 'p', [str(v) for v in p], 'rows', rows, 'l', lc, 'char', char,
          'killed', why, '%.1fs %dMB' % (sec, peak))
    print(out[-1500:])


if __name__ == '__main__':
    main()
