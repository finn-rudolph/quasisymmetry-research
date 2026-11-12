# C6 Lemma 1: the metric normal form (verified; one correction/sharpening at the end)

Hypotheses: (B, p) smooth, J×B = ∇p, div B = 0, ∇p ≠ 0, and the one-system form holds:
J = −u − D(p)B with u = (C(p)B + ∇p×B)/B². (Equivalent to quasisymmetry for an equilibrium with ∇p ≠ 0.)

## Coordinate-free facts (each a two-line computation)

1. B×u = ∇p, u·B = C, u·∇p = 0 (algebra).
2. div u = 0, [u,B] = 0, u·∇B = 0 (given; from the brief). [u,J] = 0 follows.
3. **L_B B♭ = d(p + B²)**: L_B B♭ = i_B dB♭ + d(B·B) = (J×B)♭ + dB². (Force balance only.)
4. **L_u B♭ = (C' − D) dp** (prime = d/dp): L_u B♭ = i_u dB♭ + d(u·B) = (J×u)♭ + dC = −D(B×u)♭ + C'dp.
   Since L_u B♭ = (L_u g)(B,·) + g([u,B],·) = 2 S B, this is **S B = ½ (C' − D) ∇p** (S = sym ∇u).

## Coordinates

[u,B] = 0, both tangent to p = const and independent, so locally x(p,s,t) with x_s = u, x_t = B.
x_p·(x_t × x_s) = x_p·(B×u) = x_p·∇p = 1: **(p,t,s) is right-handed with unit Jacobian**, det g = 1,
vol = dp∧dt∧ds.

- g_tt = B² =: b, ∂_s b = 0; g_st = C(p); g_ss = |u|² =: U; g_ps =: V; g_pt =: W.
- B♭ = W dp + C ds + b dt, dB♭ = (C' − W_s) dp∧ds + (b_p − W_t) dp∧dt, and
  i_J vol with J = −∂_s − D∂_t equals D dp∧ds − dp∧dt. Hence
  **W_s = C' − D, W_t = b_p + 1**, W = (C' − D)s + w(p,t), w_t = b_p + 1.   (Signs as in the brief, for this orientation.)
- det g = 1 fixes g_pp. Also g^{pp} = |∇p|² = U b − C² =: Δ > 0, i.e. U = (C² + |∇p|²)/B².
- Residual gauge: s → s + σ(p), t → t + τ(p) (changes V, W, and the origin of t in b).

Conversely a flat metric of this form on a simply connected chart gives an equilibrium: develop it into R³,
B = ∂_t, then dB♭ = i_J vol gives J = −∂_s − D∂_t, J×B = (B×u) = ∇p, div B = 0 from ∂_t det g = 0.

## Relabelling and the Killing criterion (sharpened)

For a label ψ with p = p(ψ), P := dp/dψ: ũ = u/P, s̃ = P s, C̃ = C/P and
W̃_s̃ = dC̃/dψ − D, W̃_t = b_ψ + P(ψ).

- If u = k(p) ξ with ξ Killing (**closed orbits not needed**; helical counts): L_u B♭ = k'(C/k) dp, so
  **D = k (C/k)'**. For closed orbits k = 2π/T and D = (CT)'/T as in the brief. Choosing dψ/dp ∝ 1/k
  makes ũ Killing, D = dC̃/dψ, and the whole metric is s̃-independent.
- In general D − C' is a free flux function. If C ≠ 0 one can always choose ψ with dC̃/dψ = D (ODE for P),
  so WLOG W_s = 0 and S̃B = 0; then *Euclidean symmetry of the pair (B,p) with B·∇B ≢ 0 ⟺ U_s = V_s = 0*
  (if ξ is Killing and preserves B, p then ξ·∇B = 0 forces ξ = a(ψ)u wherever B·∇B ≠ 0; then L_ξ B♭ = 0 gives a ∝ k of the
  normalised label up to a constant).
- **Correction to the shared fact**: if C ≡ 0 the normalisation is impossible unless D = 0; with C ≡ 0, D ≠ 0
  the function W = −D s + w is unbounded in s, so u-orbits cannot be closed (closed orbits need D = (CT)'/T = 0).
  In the label p itself, W_s = C' − D need not vanish even for a Killing direction (it vanishes iff k' = 0).

## Second fundamental form of the flux surfaces (by-product, used below)

x_p = Δ^{-1/2} n + α x_s + β x_t, n = ∇p/|∇p|, α = (bV − CW)/Δ, β = (UW − CV)/Δ. With II = (L,M,N) = n·(x_ss, x_st, x_tt):

    2L/√Δ = 2V_s − U_p − αU_s + βU_t
    2M/√Δ = V_t − αU_t − D
    2N/√Δ = 2 + b_p − β b_t          (normal force balance: x_tt = ∇(p + b/2))

(from ∂_p h = −2Δ^{-1/2} II + L_shift h on the surface metric h = [[U,C],[C,b]]).

## Checks

- `check_normal_form.py` → `check_normal_form.txt`: facts 1–4 at 50 digits (residuals ≤ 2e-50) on a Solov'ev
  equilibrium with F' ≠ 0 (C = −p'(ψ)F, D = −F'(ψ) = dC/dp) and on the helical family of `src/helical.py`
  (C = P₁C_h, D = 0, u = P₁u_h).
- Axisymmetric by hand, B = ∇ψ×∇φ + F∇φ: u = −p'(ψ)∂_φ, so k = −p'(ψ) and the normalised label is the
  Grad–Shafranov flux ψ itself: ũ = −∂_φ, x = (R̂(ψ,t), φ = −s̃ + Φ(ψ,t), Ẑ(ψ,t)), Φ_t = F/R̂²;
  g_s̃s̃ = R², g_s̃t = −F = C̃ = C/p', every entry s̃-independent, D = −F' = dC̃/dψ. In the label p
  (when p''(ψ) ≠ 0) φ = −p'(ψ(p)) s + Φ, x_p contains −(dp'/dp) s ∂_φ and g_ps, g_pt are linear in s:
  the "relabelling effect".
