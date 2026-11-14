# L4: a vacuum theorem from the surface-free test

Lead 4 of the orchestrator's list (13 Nov); `reports/quasisymmetry.tex`, Section `sec:leads2`, item
"A vacuum theorem from the surface-free test", and Section `sec:screen`. Aim: prove. Protocol: `swarm/README.md`.

## Why this lead
Vacuum ($\nabla p=0$) is the class Theorem A leaves out. A vacuum field is $\mathbf B=\nabla\varphi$ (plus a
multivalued toroidal part), one harmonic function, no flux label, and analytic, so a local statement is global.
The surface-free test (codex A07): with $F=B^2$, $G=\mathbf B\cdot\nabla F$, $H=\mathbf B\cdot\nabla G$, weak
quasisymmetry implies $\nabla F\cdot(\nabla G\times\nabla H)=0$ wherever $\mathbf u\ne0$, and likewise with
further $\mathbf B$-derivatives of $F$. It is necessary, not sufficient, and empty where $G\equiv0$.

## What is known
- Vacuum lemmas: `swarm/C7/resonant_vacuum_lemma.md` (resonant vacuum fields are helicoidal),
  `harmonic_morphism_class.md`, `toroidal_seed_rigidity.md`; codex A07 (`git show
  codex:results/agent_reports/A07.tex`) excludes $\varphi$ + harmonic polynomials, current filaments, finite
  multipoles on a closed curve, under assumptions on analytic continuation. arXiv:0709.3202 is withdrawn: do not
  use it.
- Linearised test (`swarm/ORCH/screen_lin.py`, `screen_lin_tor.py`, outputs `screen_lin_*.txt`): in a ball, at
  two axisymmetric seeds, within harmonic polynomials of degree $\le K$ ($K=6,8,10$) the kernel is exactly the
  symmetric directions, but the smallest non-zero responses fall with $K$. In a solid torus (seed axisymmetric to
  1e-7 only) one non-symmetric pair is nearly null: response 3e-6 (8e-6 with the next determinant) against
  2e-5 to 6e-5 for the rest; it stops falling with resolution, so it looks small rather than zero.
- Numerical screens of the R-separable and multi-harmonic classes found no passing member (`screen_vac_*.txt`).

## Plan
1. **Identify the nearly null direction** with an exactly axisymmetric toroidal seed (e.g. $\nabla\phi$ plus
   axisymmetric harmonic polynomials, or exact toroidal harmonics) and exact arithmetic (rationals or mod $p$).
   Is it a genuine linear deformation that the lowest determinant misses, or small but non-zero?
2. **Higher determinants**: replace $H$ by $\mathbf B\cdot\nabla H$ etc.; find the smallest set whose linearisation
   has only the symmetric kernel, exactly.
3. **Nonlinear, away from seeds**: the solution variety of the determinant conditions on harmonic jets at a point
   (order 12 has 168 unknowns). Sample it (Newton from many random starts, deflating Killing-symmetric jets) and
   check each point's Killing defect; then try an exact argument (elimination mod $p$, rank of the prolonged
   system), as P1 did for Theorem A.
4. Write the theorem with exact hypotheses (which definition of quasisymmetry for vacuum fields, where
   $G\not\equiv0$, local vs global by analyticity) in `swarm/L4/vacuum_theorem.md`.

## Output
`swarm/L4/NOTES.md`, scripts, proofs. Normalise numerical determinants point by point and check on fresh points
(a global norm gave spurious zeros). Coordinate with L1 through the bulletin: L1 works numerically on vacuum
fields far from symmetry, a floor there and a theorem here should agree.
