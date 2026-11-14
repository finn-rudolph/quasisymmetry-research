# L1: make the optimised vacuum fields exact far from symmetry, or measure why not

Lead 1 of the orchestrator's list (13 Nov); `reports/quasisymmetry.tex`, Section `sec:leads2`, item
"Far from symmetry". Aim: construct (or measure the obstruction). Protocol: `swarm/README.md`, incl. "Round 2".

## Why this lead
Both searches tested non-symmetric candidates only near symmetric solutions or inside special classes
(R-separable potentials, Beltrami sums, near-axis series). Nobody used a general representation far from
symmetry. The best toroidal fields known are DESC's precise QA (NFP 2) and precise QH (NFP 4), both vacuum
(`sec:numerics`: symmetry breaking 3e-5 / 1e-4 at mid-radius, force error 1e-4 / 3.5e-4). The question is
whether they sit near an exact solution or near a floor.

## Plan
1. **Data.** `swarm/ORCH/lead1/desc_export.py` (from an earlier session on this lead, interrupted during its first
   run; do not edit it there) exports boundary, axis and B at volume points from `desc.examples.get(name)`.
   Copy it to `swarm/L1/`, fix the output path, and reduce the point count if the export is slow. Run with
   `SW_VENV=desc swarm/sw run L1 ...` (DESC is only in `.venv-desc`); `src/desc_baseline.py` is a template.
2. **Exact vacuum representation.** $\mathbf B=G\nabla\phi+\nabla\chi$ with $\phi$ the toroidal angle and $\chi$
   harmonic in the region, given by sources outside it: point charges (as in `swarm/ORCH/screen_vac.py`), dipoles
   or current filaments on a winding surface offset from the DESC boundary. Every iterate is then an exact vacuum
   field. Impose stellarator symmetry and the field period to halve the unknowns. Fit to the DESC field first and
   report the fit error against the number of sources.
3. **Minimise quasisymmetry error over a volume.** Primary measure: the surface-free test
   $\nu=\nabla F\cdot(\nabla G\times\nabla H)/(|\nabla F||\nabla G||\nabla H|)$, $F=B^2$, $G=\mathbf B\cdot\nabla F$,
   $H=\mathbf B\cdot\nabla G$ (`swarm/ORCH/screen.py`), normalised POINT BY POINT (a global norm gave spurious
   1e-7 zeros, since the determinant scales like $B^9$), always reported on fresh points too. Secondary, as a
   check: the Boozer symmetry-breaking spectrum on traced or DESC-refitted surfaces.
4. **Guard against sliding to symmetry.** A QA field can drift towards axisymmetry, which passes trivially. Track
   the Killing defect (`System.killing_defect` in `src/pjets.py`, or a fit of a Killing field to the jets) and
   the variation of $B$ on surfaces; keep them bounded below by a constraint or by fixing the shaping.
5. **The quantity of interest.** The floor of the measure against (a) the number of sources / resolution, and
   (b) the minor radius of the region (restrict to $\rho\le\rho_{\max}$, several values). Geometric decay with
   resolution at fixed radius points to an exact solution; a floor scaling like a power of the minor radius is
   the Garren-Boozer obstruction measured far from symmetry (near-axis: the fourth-order floor is
   $0.10\,\epsilon^2$, `swarm/P2/near_axis2.md`). Do QA first, then QH.
6. If a floor appears to vanish: verify nested surfaces (Poincare plots), $|B|$ varying on them, no Euclidean
   symmetry, and go to mpmath precision before any `FOUND` (README, Standards).

## Output
`swarm/L1/NOTES.md` with the floor tables (resolution x radius, both configurations), scripts, and a verdict
labelled with its evidence level. Results tagged `CLAIM` or `DEAD` on the bulletin. Heavy DESC runs: one at a
time, `SW_MEM_GB` up to 6 only when needed.
