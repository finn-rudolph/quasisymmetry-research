STATUS 10:45 | now: jet-2 parameter scans; writing result.md | since last: per-torus jet criterion: 1-jet kernel 1-dim (n>=2) on every torus tested, 2-jet kernel trivial => linear QA rigid at normal order 2 (numerical); linear.md written | next: F0/delta scans of jet-2, result.md

# M281 notes

Start 2026-12-20 09:39 EST, deadline 13:39 EST.

## Route chosen
Small-amplitude deliverable first (brief's option 2), because it reduces to a clean *linear* problem.

### Reduction (written in `linear.md`)
Smooth family of QS equilibria on a shell with closed QS orbits; the 2pi-periodic generator u_eps is a free circle
action, conjugate to u_0 by Phi_eps. Pull back: Phi^*B_eps, Phi^*g(B,.), vol_{Phi^*g} are u_0-invariant. If u_0 = K0
is Killing (symmetric background), then W = dPhi/deps satisfies for every nonzero K0-Fourier mode
  div W = 0,  (L_W g)(B_0, .) = 0   <=>   div W = 0,  2 nabla_B W + B x curl W = 0.
Converse: any such W gives a first-order QS deformation (exact transport: a volume-preserving Phi with
Phi^*g(B,.) = g(B,.) carries an equilibrium to a QS equilibrium with the same Boozer data).
Only the direction of B_0 enters; pressure enters only through the background.

### Slab model (proved by hand)
b = (0, sin a(x), cos a(x)), mode e^{i(ly+mz)}: the two tangential equations are algebraic with determinant
2 k_par^2, k_par = l sin a + m cos a; so W_tan = 0 off resonance, then div and the normal equation give W = 0.
With shear a' != 0 every mode (l,m) != 0 is rigid.

## Results so far (details and files: linear.md)
- Lemma 1 (proved): volume-preserving Phi with Phi^*g(B,.) = g(B,.) carries MHS+QS to MHS+QS, same Boozer data.
- Prop. 2 (proved): first variations of QS families about a Killing-symmetric shell: n != 0 modes satisfy (R_n):
  div W = 0, sigma(W)B0 = 0; conversely. Higher orders: (R_n) rigid for all n != 0 => Taylor jets axisymmetric.
- Slab (proved): rigid per surface. Screw pinch (proved + 40-digit check, cylinder_check.py): mode (m,k) has a
  nonrigid solution iff (m+rho)^4 = (m+2rho)^2 + (kr)^2, rho = kr cot a, holds identically: one real condition per
  surface per mode; exceptional profiles exist.
- Torus, 2D shell numerics (linqa*.py): Solov'ev shells, n=0,1 rigid motions only; n=2,3 gap ~0.07 converged; n=4,7
  small values still drifting at K=M=24 (0.065, 0.062).
- Torus, per-torus jets (jetk.py, jet_scan.txt): 1-jet kernel exactly 1-dim for n>=2 (spectral convergence to 1e-8),
  2-jet kernel trivial (n=2..6, three tori, three (E,F0)); n=1: exactly the two rigid motions. Also with up-down
  asymmetry delta=0.3 (and delta=0.6: 1-jet converges slowly, 2-jet trivial).
- Dead/aside: sympy simplification of the cylinder algebra timed out (10 min); replaced by the hand derivation and the
  40-digit check. Thin-shell F0 scan of the 2D problem (scan.py): no dips, values scale with thickness; superseded by
  the jet test.
