Last updated 2026-11-25 09:24 by the prior-art checker of M92 (Claude Opus 5.5)

# M92 brief: certified real points of the (ii-a) container E_A, and stage 10 there (R11 I70)

Kind: **target lane** (deliverables and a stop criterion below). Model: **Opus** (certification and pipeline work on
existing engines; the formulation part is one chart and one short lemma). Cores: set by the orchestrator. Every
computation through `swarm/sw run M92 ...` (`rules/COMMON.md`, commit d38977e); stay within a few GB locally, write
anything larger as a cluster request (`rules/LANE.md`); cluster requests are not rationed; msolve master is the
solver (`rules/CLUSTER.md`; on the workstation only after M91's suite pass, else name 0.11.0 explicitly and say so).
No time limit.

This lane exists only if the user wants the prior-art check's numerical findings made exact. The recommendation of
`swarm/M92/PRIOR_ART.md` is not to run the lane that was asked for (compute all of E_A): read it first.

## The question

E_A = {invariant stage-9 jets y over (h, g, 0), g != 0, q(y) != 0, (1, -1) in Pi(y)} (4fdfb117; M40 `theorem.md`
Sec. 0, 2). By Theorem 1's restricted container form (4fdfb117) the (ii-a) first target (f55883cb) is needed only
over pi(E_A(R)) cap D_ell,0, D_ell,0 = {g (g - 4h) > 0}. The prior-art check found, numerically: a real point of E_A in
D_ell,0 at (h, g) = (0.53923354, -0.38080195), q = 0.1046 (`prior/ea_real.txt`), about 24 further real arcs of
E_T(R) that run into s = 0 with q != 0 inside D_ell,0 (`prior/m81_s0_ends.txt`), and 35 complex points of E_A at the
s = 0 ends of E_T's branches (`prior/ea_newton0_s1*.txt`). **Make this exact and test stage 10 at the certified
jets.**

## What is known (pointers; do not re-derive)

- Container step and E_A: 4fdfb117 (ACCEPTED), ae63ff29 (M40 Theorem 2, Cor. 2.1 (b)), e78f3c05 (q = 2 nr2,
  r = -2 ni2, all s0).
- E_T and its tools: dd5bb762, 45dd7b17 (M65's certified real E_T jet: the certificate you will copy), 902f1626 and
  edc3b52d (size), b439afee (M81: stage 10 at 1464 certified jets), 13aaadad.
- The model: M56's Q-model (`swarm/M56/runs/qmodel.pkl`), bcdabf6c (rank C <= 26), 176699ef and e5f61417 (cores, on
  h g s != 0 only), 841e645a (the h = 0 chart: the pattern for your s = 0 chart).
- Stage 10 at s = 0 on the jet side: f306189d (M63: at s = 0 the five functionals [x z^5], [x y z^4], [x^3 z^3],
  [x y^2 z^3], [x^3 y z^2] + [x y^3 z^2] of Phi_6 lie in the left kernel, and span it where Omega(y) != 0), c6e4bc52.
- The s = 0 trap (PRIOR_ART Sec. 4, T5): at s = 0 the free even coordinates are {e7_0, e8_0, e8_2, e8_5, e8_6}, not
  {e7_4, ...}; M56's Q-model with e7_4 = 0, M70's cores, M65's 'ET' and M79's evaluators are singular there. The
  s = 0 system of `prior/ea_newton0.py` (e7_0 held, e7_4 solved) is regular.

## Wanted

1. **Certified real E_A jets in D_ell,0.** For the point of `prior/ea_real.txt` and for as many of the other arc ends
   inside D_ell,0 as a good start reaches (the 25 half-arcs listed in `prior/m81_s0_ends.txt` with |q/s| > 30 and
   g (g - 4h) > 0; `prior/ea_real.py` diverged from three of four starts at s about 3e-3: start closer to s = 0, for
   example by continuation in s in a chart that holds a combination of e7_0 and e7_4 transversal to both free
   directions): a Krawczyk certificate (python-flint acb, >= 400 bits, as `swarm/M65/s9_et_cert.py` and
   `swarm/M79/review/ref_et56.py`) of the square 56 x 56 system at s = 0, with a real midpoint and a
   conjugation-symmetric box; on the box g != 0, q != 0, g (g - 4h) > 0, and rank C = 26 (a certified non-zero
   26 x 26 minor). Test the Jacobian against central differences first (K24).
2. **Stage 10 at each certified jet.** M63's five functionals at s = 0 and Omega (f306189d; M63 `result.md` Sec. 5):
   Omega != 0 and at least one functional non-zero, with certified signs on the box, means no invariant stage-10 jet
   extends the jet's levels <= 6. Second engine on at least one jet: the line side through the dictionary
   (nr2 = q/2, ni2 = -r/2; e78f3c05) with the s0 = 0 rows the first target uses (M52's split core or CORE10 if its
   pivots allow s0 = 0; check 73a41666 and M52's guards first), as M81 did at s != 0. Say per jet which
   statement is proved: "stage 10 excludes this jet" (the M81 standard), not "the first target holds at (h0, g0)"
   unless you also show that no other jet over (h0, g0) lies in E_A.
3. **The s = 0 chart, exact on M56's Q-model**: the even reduction at s = 0 with its pivots and free set, the odd
   reduction, and whether Pi depends on the free coordinates at s = 0 (as 176699ef at h g s != 0; T5 found no
   dependence on five slices, CLAIM). Needed for statements about E_A as a set; not needed for item 1.
4. **The lemma "the isolated points of E_A lie on the closure of E_T"** (PRIOR_ART Sec. 2), written with its
   hypotheses (smoothness of the cover over (h, g, s) at the point modulo the free families; rank C = 26), and the
   corollary that a real point of E_A where the closure of E_T is smooth ends a real arc of E_T(R). One page.

Not wanted: computing all of E_A or a complete list of E_A(R) (walled: PRIOR_ART Sec. 3, K63); a census of E_A mod p.
If you see a cheap route to completeness, write it down and ask before spending on it.

## Stop criterion

Items 1 and 2 at the point of `prior/ea_real.txt` and at every other arc end in D_ell,0 that a reasonable start
reaches; items 3 and 4 written. Or a failure a referee can read: the Krawczyk test fails at that point (say why), or
stage 10 does not exclude a certified jet. The second would be a real E_A jet extending to stage 10 with nr2 != 0,
contradicting the mod-p UNITs of f55883cb at two primes: stop, recheck with the second engine, and report at once.

## What we learn

- If it works: "E_A(R) cap D_ell,0 is not empty" exact (4fdfb117's note "may be empty" is answered), N certified real
  E_A jets excluded by stage 10, a chart at s = 0 for later work, and a lemma that fixes the size of E_A to that of
  E_T's plane sections. I70 closes as "did not work: E_A is not small"; Theorem 1 keeps the first target as input,
  and the integral-model programme (M86) stays the route to it.
- If the certificates fail: the findings stay numerical; the failure (where Newton or Krawczyk breaks) says whether
  the s = 0 chart is right.

## Standards

`rules/COMMON.md` and `rules/LANE.md`. Evidence words exactly as defined; certificates are exact only with the box
and parameters inside the certified ball; a second engine for every decisive claim (COMMON, Standards); internal
checks are "internally checked". Cite only files in git (`.txt`); M81's arc files are not in git
(`swarm/M81/scratch/`, 785 MB): re-track what you cite (as `prior/ea_real.py` does) and store the starts.

## Required reading

`swarm/M92/PRIOR_ART.md` and `swarm/M92/prior/` (scripts and outputs); facts 4fdfb117, ae63ff29, dd5bb762, 45dd7b17,
13aaadad, b439afee, e78f3c05, f306189d, 176699ef, e5f61417, bcdabf6c, 841e645a, 902f1626, edc3b52d, f55883cb
(`swarm/sw facts show <id>`); `swarm/M40/theorem.md` Sec. 0-2; `swarm/M65/s9_et_cert.py`, `swarm/M65/m65_et.py`;
`swarm/M79/review/ref_et56.py`; `swarm/M81/result.md` Sec. 1; `swarm/M63/result.md` Sec. 5; `swarm/M70/h0_chart.py`
(the pattern of a special-plane chart); `knowledge/INDEX.md`, numerics paragraph (K24, K46) and K45, K63.
