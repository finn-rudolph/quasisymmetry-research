# M6: Theorem B without conditions

Open item 2 of `reports/quasisymmetry.tex`, Section "What is open after round 2"; continues L3
(`swarm/L3/NOTES.md`, `theorem_all_seeds.md`, gaps G1-G3 in its Section 4). Aim: prove that the set where a C^9
quasisymmetric equilibrium with C != 0 is symmetric is open and closed (no gluing, no branching from the
symmetric family) without the conditions G1-G3. Protocol: `swarm/README.md` (sections "Round 2", "Round 3").

## What is known (refereed, `swarm/ORCH/referee_round2.md`, section L3)
- Theorem B (accepted): boundary points of the symmetric region have formally symmetric jets that are not locally
  regular; with the exceptional set inside a closed set of empty interior and connected complement, u is Killing
  on all of Omega. Lemma 1's last step (formally symmetric jet = jet of an analytic symmetric equilibrium, via
  Cauchy-Kovalevskaya for the reduced equation) is only sketched.
- Corollary B2 holds on compact sets inside the locally regular set of the limit; its last sentence (Killing on
  all of Omega for small eps) does not follow: it needs the exceptional set of each perturbed solution, not of
  the limit.
- Exceptional set at symmetric jets (C != 0): rank 163 except on the real accident hypersurface (rank 162, affine in
  the third-order Cauchy data, P_6 holds) and grad P = 0 (P = p + B^2/2; rank 157, P_6 holds). Turning points and
  J.B = 0 jets have rank 163 (rerun by the orchestrator).
- Gaps: G1 universality (Z intersected with Sym is contained in the accident set union {grad P = 0}); G2 conditions
  (i), (ii) of Proposition C at real accident jets ((ii) checked at one point; (i) open); G3 isodynamic-type points
  (|B| constant to high order along the line) and helical / translation seeds.

## Plan
1. Complete Lemma 1's Cauchy-Kovalevskaya step in writing.
2. G1: the rank of M_6 at a general symmetric jet as a function of its Cauchy data: show that the 163-minors have
   no common zeros on Sym outside the accident set and {grad P = 0} (symbolic in a reduced set of variables, or a
   Groebner / resultant computation mod p with a degree bound that makes sampling a proof).
3. G2 (i): the accident set as a smooth hypersurface of Sol (not only of Sym), via the syzygy structure of M_N on
   solution jets (P1 NOTES R25).
4. G3: the helical and translation seeds (P1's `seed_helical.py`, `transl_seed.py`), and points where |B| is
   constant to high order along the line.
5. Corollary B2 on all of Omega, or a counter-scenario showing what extra hypothesis it needs.
6. Write the result in `swarm/M6/theorem.md`; ask for a referee (bulletin, tag ASK).

## Output
`swarm/M6/NOTES.md` (summary at the top), `theorem.md`, scripts, exact outputs (two primes per certificate).
Import P1's and L3's code by path; do not edit their directories.
