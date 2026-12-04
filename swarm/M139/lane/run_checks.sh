#!/bin/sh
# Reproduces every computation result.md relies on (about 3 minutes; the 6-minute symbolic run angleD_sym.py 2 is not repeated, see below).  Needs python3 with numpy; Singular is optional.
set -e
cd "$(dirname "$0")"
python3 test_lp.py        # sanity tests of the jet algebra lp.py (flat metrics, a warped metric)
python3 frameB.py > /dev/null   # frame Ricci of the zero-shift chart  -> frameB.pkl
python3 torusB.py         # Lemma 4: hand forms of the five equations = frame Ricci (exact)
python3 relB.py           # Lemma 5: Z_a, Z_b  -> relB.pkl, relB.sing
python3 checkB.py         # Lemma 5: independent exact check of Z_a, Z_b; Newton-polygon data
python3 flatcheck.py      # end-to-end exact test of Lemmas 3-5 on a flat Killing example (no lp.riemann)
python3 frameA.py > /dev/null   # frame Ricci of the general shell chart -> frameA.pkl
python3 torusA.py         # Section 4: general equations (exact)
python3 angleC.py 1 0 | tail -6   # Theorem C machinery at t = 0: reproduces the Newton data of Lemma 5 ([1,3,5,5], [3,5,5,7])
python3 angleC_sym.py 2 | tail -2   # Theorem C: symbolic Z_a, Z_b  -> angleC_sym_2.pkl
python3 checkC.py         # Theorem C: Delta, edge coefficients, coprimality identity (exact)
python3 flatcheckC.py     # Theorem C: end-to-end exact test on the flat Killing example
python3 numcheckC.py | tail -9   # Theorem C: building blocks against numerical Ricci, x-dependent test functions
python3 numcheck.py       # all formulas again, numerically, by finite differences (no lp.py)
# Theorems D, D': these need the symbolic cubic run (kept in this directory as angleD_sym_2.pkl;
# regenerate with  python3 angleD_sym.py 2  (about 6 min); angleD_sym_1.pkl, constant t, is only a cross-check)
python3 substD.py | tail -1        # Theorem D, step (ii): quartic strain curve = cubic relations at re-expanded jets (exact)
python3 poleQ.py | tail -5         # Theorems D, D': the fourth Taylor coefficient does not enter the Newton data (exact, quartic)
if [ -f angleD_sym_2.pkl ]; then
  python3 checkD.py 2 | tail -4   # Theorem D: Delta, top degrees, upper-edge coefficients of the cubic strain curve
  python3 flatcheckD.py | tail -1 # cubic relations, end-to-end exact test on the flat Killing example
  python3 pointCD.py | tail -3    # Theorems C, D: the eliminations redone pointwise at random rational points (exact)
  python3 poleP.py | tail -2      # Theorem D case P = 0, Theorem D' (c)
  python3 poleS.py | tail -3      # Theorem D' (d); Addendum to Theorem C (branch sigma_t = 0)
  python3 poleD.py | tail -3      # Theorem D' (b): branch t = +-i
  python3 poleTh.py num | tail -34  # Proposition E: poles of any order k >= 2 (theta symbolic; case j >= k) + exact rational evaluation near the pole
  python3 poleK.py 2 | tail -2; python3 poleK.py 3 | tail -2; python3 poleK.py 4 | tail -2   # Proposition E, cross-check for k = 2, 3, 4 (j = 1)
  python3 poleN.py 2 num | tail -5; python3 poleN.py 3 num | tail -5   # next two orders at poles of order 2, 3 (after Proposition E); 1 min each
fi
if command -v Singular > /dev/null; then Singular -q < newtonB.sing | grep -c monomial; fi   # optional: factorized coefficients
echo ALL CHECKS PASSED
