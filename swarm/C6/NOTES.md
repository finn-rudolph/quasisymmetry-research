# C6 NOTES (flat metric first)

Status (round 1 done): normal form VERIFIED (proof `normal_form.md`, 50-digit check `check_normal_form.py/.txt`).
Now: curvature equations of the constrained metric (round 2).

## Done
- R1. Normal form of MISSION.md is correct with orientation (p,t,s) right-handed: det g = 1, g_tt = b(p,t),
  g_st = C(p), W = g_pt, W_s = C' − D, W_t = b_p + 1. Coordinate-free: L_u B♭ = (C'−D)dp (so SB = ½(C'−D)∇p),
  L_B B♭ = d(p+B²). Sharpening: for u = k(p)ξ, ξ Killing (closed orbits NOT needed, helical included)
  D = k(C/k)'; normalised label ψ (dψ/dp ∝ 1/k) makes metric s-independent. If C ≠ 0 any solution can be
  relabelled to W_s = 0 (then W_t = b_ψ + p'(ψ)). If C ≡ 0, D ≠ 0: W unbounded in s, u-orbits cannot close.
  Evidence: proved (by hand) + 50-digit check on Solov'ev (F' ≠ 0) and helical family.
- By-product: second fundamental form of flux surfaces in terms of (U,V,W,b,C,D):
  2L/√Δ = 2V_s − U_p − αU_s + βU_t, 2M/√Δ = V_t − αU_t − D, 2N/√Δ = 2 + b_p − βb_t,
  Δ = Ub − C² = |∇p|², α = (bV − CW)/Δ, β = (UW − CV)/Δ (shift components: x_p = n/√Δ + α u + β B).
  (derived by hand; numerical check pending in round 2)

## Dead ends
(none yet)

## Next
2. Curvature equations (sympy): Gauss + 2 Codazzi on each surface + evolution; classify.
3. Branches: U_s = 0; C = 0; b_t = 0; Fourier in s.
