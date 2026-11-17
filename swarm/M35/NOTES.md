# M35 notes: the line system with pressure and its Lemma F

**Status (17 Nov 08:30): engine `pline.py` works through level 4; the hand analysis of Section 1 is confirmed by exact
computation; vacuum limit of the level-1 condition = M25's R1 exactly (`v1_vacuum.py`). Next: level 6 (the three
level-3 conditions), independent Cartesian check, symmetric family, crossing.**

## 0. Plan

1. Engine `pline.py` (python-flint, exact over Q): normal expansion of the normalised one-system (S) about the symmetry
   line in a differential polynomial ring; free / slaved coefficient functions; conditions of normal levels 1, 3.
2. Validation: vacuum limit against M25's R1 (and level 3), an independent sympy Cartesian check with random line data,
   the symmetric family (Fact 1_p), an exact solution (Solov'ev), X36's exact stage-8 jet.
3. The crossing: adapted variables (m_v, a, s_v, profiles), comparison with the Killing family with the same a(x) and
   the same profiles; leading linear equations with j symbolic (pressure Lemma F); what (AX_p) must deliver.
4. (AX_p) on slices mod p.

## 1. Set-up and hand analysis (17 Nov, not yet machine-checked)

**Normalised system (S).** Class (b), u.B != 0. Put u^ = u/C(p), psi = int dp/C(p). Then u^.B = 1, B x u^ = grad psi and

    curl B = -P(psi) u - l(psi) B,   F u = B + grad psi x B,   div B = 0,   B.grad psi = 0          (S)

with two profiles P = dp/dpsi (= C as a function of psi) and l = D. Vacuum: P = l = 0 (then (S) is the (chi, u) system
E with u.B = 1). The V(B)-normalised witness of M26 Lemma P1 is v = c(psi) u, c = exp(int l dpsi) (so v.B = c,
S_v B = 0, and S_u B = -(l/2) grad psi). Symmetric solutions: v Killing. On l: u0 = (e_par - a e_perp)/b with
a = -psi0' exactly as in vacuum.

**Profiles on the line.** f_k(x) := f^(k)(psi0(x)) for f = P, l; d/dx f_k = -a f_(k+1): a polynomial derivation, regular
at the crossing a = 0 (no division by p'). The profile Taylor coefficients at the axis value are the f_k(x0).

**Normal expansion** (w = y + iz; beta = B_y + iB_z even, B_x odd, psi even). Equations (x), (c) = components of
F curl B + P (B + grad psi x B) + l F B, (d) = div B, (t) = B.grad psi, and (Q) = (B + grad psi x B).grad F
(a differential consequence: div of the first; M19's identity). Level by level (gauge beta_0 = 1):
- level 1: b_1 (first normal derivative of B_x) from (c)_0, constant pivot;
- even level n: (t)_(n-1) gives psi_n up to q_n := psi_(n/2,n/2) (the eta^n part); (d), (x) give beta_n up to
  beta_(0,n); (Q)_(n-1): the w^(n-1) coefficient gives beta_(0,n) (pivot n kappa, kappa = 1 - ia); the other
  coefficients contain q_n; for n = 4 the coefficient of q_4 in the w^2 wbar equation is 8 i (k - a P/b^2) = 8 i K,
  K := (p + F/2)'/F (total pressure; M26 Lemma 1G's kappa_l). So q_n is slaved with pivot K and
  **n - 3 real conditions remain at level n = 4, 6, 8, ...: 1, 3, 5, ... as in vacuum**;
- odd level n: b_n from (c)_(n-1), constant pivots, the redundant components are (Q)_(n-2).
- level 2: (Q)_1 is 2 real equations for (beta_02, q_2): ONE free real function q := psi_11 (the g-like function).
So the free line functions are: beta_0 (lambda = k + ih), psi_0 (a), q (g or the strain s), and the profiles P, l:
vacuum's four plus the two profiles, in agreement with M19 / X32's kernel counts (vacuum + 2 per level).

## 2. Results so far (exact over Q, python-flint)

- `pline.py` (engine): levels 1-4 in 0.1 s. Level 2 is solved completely with q free; the redundant components of (C)_2
  vanish identically; at level 4 the coefficient of q_4 in Q_(2,1) is exactly 8 i K (K = k - a P0); ONE real condition
  E4 (424 terms in K, k', k'', h, h', a, a', a'', q, q', P0..P2, l0, l1, Q = 1/(1+a^2)).
- `v0_look.py`: on l, u_c c_1 = 1 - i a; u0.grad G = 0 holds identically; S_u(e_x, e_par) b = a l0 / 2 (= -(l/2) psi');
      (1+a^2) g = -4h^2 a - 4h a (P0 + l0) - 2 a a' P0 + 2 k' a - 8 K q + a^2 (4 a P0^2 + 4 K P0 + 2 a P1) - ... [see script]
      s_u = h + a'/2 + 2q - K a + (1 - a^2) P0/2 + l0/2      (strain of u, M25's sign; vacuum: M25's (E0) exactly)
      s_v / c = s_u - l0 a^2 / 2                              (strain of the V(B)-normalised v = c u)
- `v1_vacuum.py`: with P = l = 0 and q -> g, E4 (1+a^2)^2 k^3 = -(1/32) k (1+a^2)^2 R1 with M25's 42-term R1
  (`swarm/M25/runs/stage6_real.pkl`): an INDEPENDENT derivation of M25's principal ODE (first-order (B, psi) system
  instead of the chi-only T, D).

## 3. Log

- 08:05 notes created; engine next.
