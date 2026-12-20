STATUS 11:35 | now: last scans (whole-shell jet-2, delta=0.3 line), finalizing result.md | since last: 1-jet injective but nearly singular (3e-8, true residual; outboard quasi-mode), 2-jet gap on all cases; Lemma 1 sign fixed | next: fill final numbers, sync, return

# M281 notes

Start 2026-12-20 09:39 EST, deadline 13:39 EST. Result: `result.md`; derivations and tables: `linear.md`.

## Route chosen
Small-amplitude deliverable first (brief's option 2), because it reduces to a clean *linear* problem. It also
yields the brief's option 3 (exact local obstruction about one torus) for first variations.

## Results (evidence level; file)
- Lemma 1 (proved; linear.md §1): volume-preserving Phi with Phi^*g(B,.) = g(B,.) carries MHS+QS to MHS+QS with the
  same Boozer data. (Sign convention: i_B dB^flat = dp.)
- Prop. 2 (proved; §2): C^1 family of QS equilibria with C^1 periodic QS generators, symmetric (Killing K0) at eps=0.
  W = (1/2pi) int s Fl_s^* udot ds conjugates the generators to first order; its n != 0 modes satisfy
  (R_n): div W = 0, sigma(W) B0 = 0  <=>  2 nabla_b W + b x curl W = 0. Converse holds. Only b enters.
  Higher orders: (R_n) rigid for all n != 0 => Taylor jets axisymmetric (outline only).
- Slab (proved): rigid per surface (tangential equations algebraic, determinant 2 k_par^2).
- Screw pinch (proved by hand + 40-digit check, cylinder_check.py): mode (m,k) has a nonrigid solution on a
  resonance-free interval iff (m+rho)^4 = (m+2rho)^2 + (kr)^2, rho = kr cot a = n q. Exceptional profiles exist.
- Torus, full 2D shell problem (numerical; linqa.py, linqa2.py, linqa3.py; table in linear.md §4): Solov'ev shells,
  n=0,1 exactly the rigid motions; n=2,3 gap 0.06-0.13 converged; n=4,7 still drifting at K=M=24 (0.065, 0.062).
- Torus, per-torus jets (numerical; jetk.py; jet_scan.txt 44/45 lines, jet_highn.txt, jet_resonant.py output in
  linear.md, jet1_plateau.txt, jet2_param.txt, jet2_psi.txt, jet1_vector.txt):
  * 2-jet system injective for n >= 2 in every case (smallest value >= 3e-3; smallest near the axis), n=1 exactly the
    two rigid motions (1e-14).
  * 1-jet system injective but nearly singular for small iota/n (3e-8 at n=2, iota 0.76, stable in M, true residual);
    O(1e-2) at iota ~1.5-3. Near-solution localized on the OUTBOARD side, |m| ~ 4-10 (WKB quasi-mode reading).
  * No dip of the 2-jet value along F0 lines (E = 1.0, 1.6; iota 3 -> 0.28).

## Dead ends / asides
- sympy simplification of the cylinder algebra: timed out (10 min). Replaced by hand derivation + 40-digit check.
- scan.py (thin-shell 2D scan along F0): no dips, but values scale with thickness: uninformative; superseded.
- linqa2.py at K=M=28: memory error in dense SVD. linqa3.py (chunked Gram) fits K=M=32, not run there.
- First reading "1-jet kernel exact" was wrong: the plateau at 3e-8 is six orders above the rigid-motion floor.
- jet_scan.py was stopped by the background time limit after 44/45 lines; jet2_param.py first launch died (shell
  `&`), relaunched as a background task.

## Next steps (see result.md)
1. Certificate for one torus: J^2 as a periodic ODE system in theta, high-harmonic tail from the principal symbol,
   interval arithmetic.
2. Large-n asymptotics (WKB) of J^1, J^2; identify the outboard quasi-mode.
3. Nonlinear local rigidity near tokamak shells from the per-torus gap.
4. Background with a constant rational iota band (needs a GS solve).
