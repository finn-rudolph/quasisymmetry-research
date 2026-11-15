# X13: vacuum stage 10 on the rank-two stratum by exact elimination

Codex lane. Protocol: `swarm/README.md`, all sections, with your ID X13. Your cores are 0-7 (`swarm/sw run X13 ...`
pins them; for Singular / msolve / julia from the shell use `taskset -c 0-7` and a `timeout`). Memory up to
`SW_MEM_GB=6` per job. Tools: python-flint (exact mod p, Q, Arb), sympy, Singular, msolve, Julia +
HomotopyContinuation.jl (precompiled; batch work in one script).

## The question

Vacuum class (b) locally: Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1. Read `reports/quasisymmetry.tex`
Section `sec:round3` and `swarm/ORCH/referee_round3.md` sections M16, X3, X7, X10, M18, X12. By X7 + X10, a vacuum QS
field with nested tori (|B| varying) has jets in U = {dF ^ dG != 0, G != 0} (F = |B|^2, G = B.grad F) on an open dense
set, and on U magnetic symmetry forces u Killing. M18 + X12: a stage-9 jet extends to stage 10 iff the 28 cubic
conditions [Delta(u.grad F)]_6 = 0 hold (projector-free, proved at every level). Known: M16's count (28 conditions on
a 23-dim quotient: overdetermined by 5); X3 and X12 certified real non-symmetric stage-9 jets on U; X12 certified that
open boxes around two of them do NOT extend; M18 certified a non-symmetric stage-10 jet with G0 = 0 (outside U).
Numerical searches (M16, X3, X12) could not decide stage 10 on U.

## Task: decide it exactly, or as far as exact algebra reaches

1. Build a small exact model: fix the gauge (rotations, dilation, chi-scaling; X3's stage-2 normal form on G0 != 0
   with seven parameters, `swarm/X3/`), eliminate the affine high levels exactly (cutoff 2h > L + 1, X3 Lemma 1), and
   write the stage-9 solution set and the 28 conditions as polynomial (or rational) equations in as few variables as
   possible. M18 estimated about 17 variables and 22 equations net (`swarm/M18/NOTES.md`). Validate the model against
   X3's and X12's certified points (they must satisfy the stage-9 part; the stage-10 part must be non-zero there).
2. Decide over F_p first (msolve / Singular, several primes): is the variety {stage 9, stage 10} cut down to the
   symmetric locus after saturating by G, by the rank-two minors of dF ^ dG and by the strain (non-symmetry)? Try the
   dimension on random linear slices of complementary dimension; a unit ideal (empty) on U at several primes is strong
   evidence, and with a characteristic-zero argument (e.g. Groebner over Q, or msolve's rational reconstruction) a
   proof. If the full system is too big, decide meaningful sub-cases exactly (fixed low-order data, one-parameter
   families through the certified points) and say precisely what is covered.
3. If instead exact points of stage 10 on U appear (over F_p, then lifted / over Q or R), that is a major result:
   certify a real one (Arb contraction, as X3 / X12 / M18 did) and test stage 11 (M18's conditions at the next level).

## Output

`swarm/X13/NOTES.md`, scripts and logs, `swarm/X13/theorem.md` for proved statements, `swarm/X13/result.md` with each
claim's evidence level (exact over Q / exact mod p at several primes / numerical) and what remains open.
