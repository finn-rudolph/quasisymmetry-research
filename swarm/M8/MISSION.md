# M8: the hidden condition O_2 of class (b)

Main open case of `reports/quasisymmetry.tex` (Section "What a counterexample must look like", class "far from every
generic symmetric solution"). Aim: extract P1's matrix O_2, decide where det O_2 can vanish, and test whether the
direction of ker O_2 lets a torus argument finish class (b). Protocol: `swarm/README.md` (sections "Round 2",
"Round 3", "Round 3, continued").

## What is known
- P1 NOTES R25 (`swarm/P1/NOTES.md`): at seed A the step N-1 -> N of P1's operator puts exactly as many effective
  conditions on ker M_{N-1} as its dimension (a square obstruction): N = 6 a 7 x 7 matrix on ker M_5 = (v0-family,
  dim 2) + g_5 (dim 5), block triangular; N >= 7 a 5 x 5 matrix on g_{N-1}. Every solution with C != 0 satisfies
  O_2(J) (E_s, F_s)^T = 0 with O_2 a 2 x 2 matrix of the 8-jet; det O_2 != 0 at the ten certified seeds. Not shown:
  that squareness persists at non-symmetric solution jets. P1's recipe: left kernel of M_6 restricted to the columns
  of degree 6 and of g_5, applied to the two v0-columns extended to degree 5 by the N = 5 kernel; first per Fourier
  mode e^{iks} at a symmetric background (2D jets in (psi, t)), where det O_2 becomes a polynomial in k
  (P1 expected it independent of k).
- The 5 x 5 block's zeros are L3's accidents (sub-principal, real codimension 1 in Sym); M6 proved accidents locally
  regular under (A1)-(A4) (`swarm/M6/theorem.md`, refereed in `swarm/ORCH/referee_round3.md`).
- M4 (`swarm/M4/identity.md`, Section 5): if at class-(b) jets ker O_2 is the direction (0, 1) in (d_s E, d_s F),
  i.e. U_s = 0 (U = |u|^2), C6's Lemma 2 (a torus argument, `swarm/C6/lemma2_branchA.md`) would finish the proof.
  Weak sign against: at C = 0 seeds the extra kernel element has U_s != 0.
- M4: P1's linearised equations restricted to one flux surface are already rigid for C != 0 (5 equations for 4
  Cauchy functions); M2: the chart system's third-order hidden condition has symbol (xi.u)(xi.B).

## Plan
1. Build O_2 at symmetric backgrounds per Fourier mode (P1's recipe), exact mod p (two primes) and as a rational
   function of the background data where feasible (interpolation in the GS Cauchy data, L3's `gs_seed.py`, M6's
   `dgs.py`). Check k-independence.
2. Factor det O_2 on Sym: which factors are obviously non-zero (b, E, C, a_perp), which are new? If det O_2 != 0 on
   all of Sym except known sets, every non-isodynamic symmetric equilibrium with C != 0 is a certified seed (state it).
3. Away from symmetry: O_2 at non-symmetric jets (P1's mixed jets, M2's chart jets after conversion if available from
   M9). Does squareness persist? What is ker O_2 where det O_2 = 0, in particular is it U_s = 0?
4. If ker O_2 = {U_s = 0} on class (b): write the proof with C6's Lemma 2. Otherwise: the explicit scalar PDE
   det O_2(J) = 0 of class (b), as the next target.
Output: `swarm/M8/NOTES.md` (summary at the top), `result.md`, scripts, exact outputs. Coordinate with M9 (bulletin).
