# X3: vacuum class (b) at stage 10: prove the obstruction, or find the coincidence stratum

Codex lane (round 3, continued; continues M16). Protocol: `swarm/README.md`, all sections, with your ID X3. Your
cores are 16-19 (`swarm/sw run X3 ...` pins them; the orchestrator occasionally runs short jobs on 16-17). Memory
up to `SW_MEM_GB=6` (the machine has little free RAM: prefer 3 GB jobs); single runs at most 3 h.

## Why this matters

A vacuum field (B = grad chi, chi harmonic) that is quasisymmetric on nested tori without Euclidean symmetry must lie
in class (b) (L4, M1, M8). Locally, class (b) vacuum is the bilinear witness system (M16 Sec. 1, refereed):

    Lap chi = 0,   div u = 0,   [u, grad chi] = 0,   u . grad chi = 1.

If its non-symmetric formal jets end at a finite stage, then no non-symmetric weakly quasisymmetric vacuum field
with C = u.B != 0 exists even on a small open set (all jets would have to be symmetric there). That is a
local nonexistence theorem for the vacuum case.

## What is known (read `swarm/M16/result.md`, `swarm/M16/NOTES.md`, `swarm/ORCH/referee_round3.md` section M16)

- Exact (mod p, reproduced by the referee with `swarm/M16/transfer.py 11`): symbol kernel L + 5 at level L, C(L-1, 2)
  syzygies and C(L-2, 2) genuine integrability conditions per level (28 at L = 10, 36 at L = 11); the level-(L-1)
  symbol kernel (L + 4) enters the level-L conditions with rank L - 1 (generic), so 5 directions per level are
  invisible one level up; 5-dim gauge (3 rotations, x-scaling, chi-scaling). Stage L is affine in the levels > L/2
  (M2's exact elimination). Exact axisymmetric and translation-invariant seeds solve every stage.
- Numerical (float64, clean rank gaps): non-symmetric jets exist through stage 9 with the generic dimensions 28, 35,
  40, 42, 40, 33 (stages 4-9). Level-10 conditions have rank 23 of 28 on the frozen-1-jet tangent space.
- COUNT only (referee: not a proof): at stage 10, 28 conditions on a 23-dimensional quotient
  Z_9 / (5 invisible directions, 5 gauge): overdetermined by 5. On the symmetric locus the conditions degenerate
  (rank 12-13), which is how symmetric jets survive; so coincidences of exactly this kind do occur.
- Search: 0 of 12 continuation paths gave a non-symmetric stage-10 jet; 5 fell onto the symmetric locus, the rest
  stalled near the degenerate strata G0 = B.grad|B|^2 (0) = 0 or dF ^ dG = 0. Pitfalls M16 found and corrected (read
  them before you compute ranks or objectives): the cokernel projector moves with the 1-jet (freezing it inflates
  ranks); normalising the objective by |F_top| creates a root at infinity.
- Tools: `swarm/M16/vj.py` (system, exact mod p and float, exact Jacobian), `seeds.py`, `cont.py` (Gauss-Newton,
  homotopy, gauge generators), `transfer.py`, `dtrue.py`, `rank1fix.py`; stage-L jets in `swarm/M16/runs/*_L*.npy`.

## Tasks

1. **Theorem route.** Decide whether the 28 level-10 conditions can vanish on a non-symmetric stage-9 jet. Ideas, in
   no particular order (choose, combine, or find better):
   - structure: use the gauge and the weighted homogeneity to write the stage-9 family in a normal form with as few
     parameters as possible, eliminate the levels > 5 exactly (affine), and look for a small set of conditions whose
     restriction is a recognisable non-vanishing expression off the symmetric locus (compare M11, who found a closed
     form Theta = |B|^8 kappa^2 (tau + <N, grad_b n>) for an accident scalar);
   - exact algebra on the reduced system (sympy / mod-p linear algebra on Python ints; `flint` and `gmpy2` are not
     installed and cannot be installed): Groebner or resultant computations are hopeless in full, but may work on the
     normal form, or on low-dimensional slices that every non-symmetric solution must meet;
   - first decide the analogous question one stage earlier where it is known to be solvable (calibration: the method
     must not "prove" that stage 9 is empty).
2. **Constructive route.** If a coincidence stratum exists, find it: continuation / Newton in high precision (mpmath,
   40+ digits for the final check) with deflation of the symmetric locus and of the degenerate strata G0 = 0 and
   dF ^ dG = 0, starting from M16's stage-9 jets. A non-symmetric stage-10 jet would be important: then push to
   stage 11 (36 conditions, of which the level-10 unknowns absorb 10) and report.
3. Write `swarm/X3/result.md`: statement with exact hypotheses (vacuum, C != 0, which degeneracies are excluded), the
   evidence level of each part, what is open.

## Output

`swarm/X3/NOTES.md` (status line at the top), scripts and logs in `swarm/X3/`. Import M16's code by path
(`sys.path.insert(0, 'swarm/M16')`); do not edit M16's directory.
