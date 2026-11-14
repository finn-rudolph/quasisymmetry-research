# Referee report, round 3 (M1-M7), by the orchestrator, from 14 Nov 2026

Lanes are refereed as they end. Each proof was read line by line and short steps were redone by hand.

## M1 (vacuum, class (b) near a regular closed axis), ended 14 Nov

### `lemma_axis_strain.md`, Lemma A: ACCEPTED
Redone by hand:
- Step 0: c(0) = 0 makes C = O(r^2), and L4's Lemma 2 uses C only through u.B = 0 on the axis (so u = 0 there) and
  the vanishing first-order term. The rescaling u -> u/c(psi~) keeps [u, B] = 0, div u = 0 and B x u = grad(new
  label).
- S B = 0 everywhere, from (L_u g)(B, .) = L_u B^flat = d(u.B) + i_u dB^flat = 0 (vacuum, u.B = 1).
- First-order expansion of B x u = grad psi~: (grad u)_perp,perp = -JQ/B0 + G/B0^2, sym(-JQ) = -JP. tr G = 0 because
  div B = 0 and (grad B)_tt = 0 (|B| constant along the axis).
- Transport of Q along the linearised field-line flow r' = A r, A = G/B0 - omega J; grad_perp |B|^2 = 2 B0^2 k on the
  axis ((B.grad)B = grad(B^2/2) in vacuum); u(|B|^2) = 0 at first order gives k' + (A^T + QJ) k = 0 with
  A^T + QJ = B0 S + (q0 + omega) J; tr Q = Laplace psi~ = -B . curl u on the axis.
- Frenet form of S, symmetric and traceless; 3(a) by uniqueness for the linear ODE of k in a parallel frame;
  3(b): S = 0 gives kappa constant > 0 and tau = -q0 constant, a circular helix, closed only for tau = 0, then
  q0 = 0, against the definiteness of Q.
The exact checks (`lemma_A_check.txt`: matrix identities, agreement with first-order near-axis theory for every
helicity, tau = -q0 on helical vacuum axes) are consistent with this.

### `theorem.md`, Proposition B: ACCEPTED
T = [v | w | e] is invertible over F[[r]]; the (n-q)-minors of MT must use Mv and all Me columns; the
(n-q-1)-minors of Me have valuation >= d0 - 1 by the Smith form (rank of the reduction = rho0); Cauchy-Binet
transfers the bound to M.

### `theorem.md`, Corollary C and conclusions 1-3: ACCEPTED, given the setting of its Section 2
The division argument (at most a divisions, since the symbol-kernel vectors have zero 0-jet) and the contrapositive
in conclusion 2 are correct. The setting itself is assumed, not constructed: that the adapted 8-jets at distance r
form a formal series J(r) whose coefficients are polynomials in finitely many near-axis data, so that "near-axis data
consistent to order n" gives M_6 d_s y = 0 mod r^n. This is plausible (P1's mechanism is an identity in the jets) but
the rescaling and the constants a, m(k) were not computed. The conclusion does not depend on their values: for an
actual field all minors vanish identically (V3), and the near-axis rank expansion can only restate near-axis
solvability conditions. So near a regular closed axis, vacuum class (b) is the question whether the weak-QS vacuum
near-axis expansion about a closed axis continues to all orders.

### Correction to round 2
M1 points out that `swarm/L4/near_axis_rank.txt` evaluates eps = 1/10, 1/1000, 1/100000 modulo p, where these are
three field elements and not small numbers. The run shows that the minors are not identically zero along the
helical family, not that they stay non-zero as eps -> 0. The report's sentence "near a helical vacuum axis the rank
stays 163 (exact)" (Section "What is open after round 2") overstates it and is to be corrected when round 3 is merged.
