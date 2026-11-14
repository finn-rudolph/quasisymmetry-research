# L1 notes (lead 1: optimised vacuum fields far from symmetry; exact, or measure the floor)

Status 11-13 23:45: data exported, exact-vacuum basis built and checked; next: optimise nu (opt_nu.py).

## Plan (from MISSION.md, concretised)
1. Export DESC precise_QA / precise_QH (B at volume points in shells of rho, boundary R,Z) -> `desc_export.py` (copy of ORCH/lead1).
2. Exact vacuum basis: B = G grad(phi) + grad(chi), chi = sum_k c_k h_k, h_k = point charges on a winding surface
   offset from the DESC boundary, summed over NFP rotations and the stellarator reflection (x,y,z)->(x,-y,-z) with
   opposite sign (chi stellarator-odd like phi). Every iterate is exactly harmonic.
3. Fit to DESC B (least squares), and the Neumann vacuum field of the DESC boundary (B.n=0), error vs #sources.
4. Minimise nu (point-wise normalised det) over points with rho <= rho_max, LM over c, track Killing defect
   and |B| variation. Floor table vs (#sources, rho_max). QA first, then QH.

## Done
- `desc_export.py` (copy of ORCH/lead1, changed): precise_QA.npz / precise_QH.npz, B at 400 pts per shell rho=.1..1
  (half period), boundary/axis Fourier data. Needs SW_MEM_GB=6 (segfaults at 3 GB), 6 s each.
- `vac.py`: basis (point charges on the outward-offset DESC boundary, NFP + stellarator images), analytic jets of
  1/r to order 4 (checked vs autodiff 6e-14, traceless), phi jets, nu from a 4-jet (checked vs direct autodiff 2e-13).
  `check_vac.py`: boundary eval matches DESC to 1e-15.
- `fit_desc.py`: volume LSQ fit to DESC B. QA, offset 0.18, 24x16 or 32x20 sources: fresh rms rel error
  1.6e-5 (rho<=.6), 4e-5 (rho .8), 3e-4..7e-4 (rho 1). Saturates at ~1.5e-5 = DESC's own non-vacuum error.
  Grid rule: source spacing must be < offset (QA cross-section is very elongated at zeta=0: height .76, width .18).
  Neumann solve (B.n=0 on DESC boundary) only 1e-4 so far: had fewer boundary collocation points than unknowns (fix).
- KEY FACT: nu needs the 4-jet of the potential; between two equally good fits (1e-5 in B) the jets differ by
  1e-5, 3e-4, 4e-3, 3e-2 at orders 1-4, and rms nu of the fitted precise QA field is 0.22..0.5 depending on the fit
  (generic non-symmetric fields: 0.1-0.4). So nu of 'precise QA' cannot be read off a fit to DESC data: it is
  dominated by fit noise in the 4th-order jet. Consequence: optimise in a truncated smooth basis (SVD modes),
  start = DESC fit in that basis, report nu on fresh points.

## Dead ends
(none yet)
