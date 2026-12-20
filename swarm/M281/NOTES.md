STATUS 10:52 | now: torus parameter scan for exceptional profiles | since last: reduction; Solov'ev shells rigid at n=2,3 (sv gap ~0.07, stable K=M=12..24); cylinder model exact: rigid iff q avoids an explicit exceptional curve per mode, nonrigid solutions on it (40 digits) | next: thin-shell F0 scan, write linear.md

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
