# M35 notes: the line system with pressure and its Lemma F

**Status (17 Nov 08:05): started. Reading done; structure of the pressure line system derived by hand (Section 1);
engine being written.** Nothing machine-checked yet.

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

## 2. Log

- 08:05 notes created; engine next.
