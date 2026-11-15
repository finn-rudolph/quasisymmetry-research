# M20 result: vacuum class (b) on U in intrinsic frames

**Status.** A precise reduction (outcome (c) of the brief) in three equivalent closed forms, with the compatibility
conditions in closed form. **No decision**: neither rigidity on U nor a non-symmetric germ. The search for a real
positivity / sign argument in the curvature formulation (requested on resume) did **not** produce one; what was tried
and why it does not close is in Section 4. Proved statements: `theorem.md`. Working notes: `NOTES.md`.

Setting: E = {Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1}, B = grad chi, F = |B|^2, G = B.grad F,
U = {G != 0, dF ^ dG != 0}. "Symmetric" = u Killing.

## 1. Established, with evidence level

| Item | Statement | Evidence |
|---|---|---|
| Lemma 1 | Normal form I: coordinates (psi, chi, t) with unit Jacobian, grad psi = u x B, u = d_chi, B = d_t + F d_chi, F = F(psi,t); g = dchi^2/F + dpsi^2/p + (p/F)(dchi - F dt + F mu dpsi)^2; two unknown functions p = |grad psi|^2, mu; symmetric iff p_chi = mu_chi = 0. Needs only p > 0 (true where G != 0), not U. Converse included. | hand proof; exact symbolic Ricci (`nf_ricci.py`); exact on the translation seed (`check_seed.py`) |
| Lemma 1' | The orchestrator's (F, G, chi) derivation is correct. Addition: its two-variable data (H, W) are one free function psi(F,G) (the flux function; W = G/psi_G, H = -G psi_F/psi_G). Normal form II on {G != 0}: coordinates (psi, F, chi), free function G(psi,F), unknowns p, n; no gauge. | hand proof; `nf2_ricci.py` |
| Lemma 2 | Flow form: maps Y(psi,t,chi) with Y_t x Y_psi = Y_t + F(psi,t) Y_chi, det DY = 1; i.e. a first-order evolution of a surface with ONE scalar constraint K = \|Y_t x Y_psi\|^2 - F = 0. | hand proof; exact on the seed; float64 on X3's certified NON-symmetric stage-9 jet (Section 3) |
| Lemma 3 | Level sets of chi: the six Ricci equations = evolution (2), Gauss, Codazzi (2) and tau_1: 2 kappa - N^-1 Lap N = c(psi,t), an equation without chi-derivatives. Flat iff Gauss-Codazzi on one level set and tau_1 on all: the tower d_chi^j tau_1 = 0. These are M18's conditions in another bookkeeping. The trace-free part of d_chi k is linear in the strain k. | exact symbolic (`nf_split.py`, `check_slice.py`); Cauchy-problem part by hand (Bianchi) |
| Lemma 4 | First hidden condition in closed form: modulo Codazzi, d_chi tau_1 is algebraic and linear in the strain: (2/3) F^(-1/4) <d_chi gamma, Hess_gamma F^(-3/4)> + div_gamma(F^(-3/2) A) = 0. | exact symbolic identity (`strain_sys.py`, `verify_L1.py`) |
| Lemma 5 | M16's dimensions (28 at stage 4, increments L + 5 - C(L-2,2)) from the flow form and from the slice form. | counting by hand; float64 ranks confirm kernel = dim Z_L + L at stages 3-7 on the seed and 4-6 at X3's jet |
| Lemma 6 | The first-order deformations of a solution of the flow form at FIXED F(psi,t) are exactly V(B) = {div v = 0, (sym grad v)B = 0}. Rigidity on U <=> F(psi,t) determines the solution up to rigid motions and a discrete choice. | hand proof (short) |
| Lemma 7 | First and second variation of E = 2 kappa - N^-1 Lap N along geodesics of conformal structures; the second tower equation is a linear elliptic equation for the strain energy \|d_chi gamma\|^2/2 on each level set; Weitzenboeck identity and "square form". | (a) and Weitzenboeck: exact symbolic, generic data (`check_hessian.py`); square form: exact on explicit data (`check_weitz.py`) and by algebra; (b) by substitution |

## 2. Answers to the brief

1. Reformulation: verified and extended (Lemmas 1, 1', 2). Positivity of the metric is p > 0, F > 0. W != 0 is the validity
   of the (F,G,chi) chart; G != 0 is what makes (psi, F) coordinates on the orbit space of u (psi_G = G/W).
2. Formal integrability. Compatibility conditions in closed form: the chi-derivatives of the single curvature scalar
   E(gamma) = 2 kappa - N^-1 Lap N of the level sets (Lemma 3), the first algebraic-linear in the strain (Lemma 4), the second
   an elliptic equation for the strain energy (Lemma 7). Decision:
   - (b) with arbitrary functions is not to be expected: by M21 (finite type on U off the strain and umbilic loci; ridge
     part proved, the rest exact mod p at the levels checked) non-symmetric germs are determined by a finite jet. In this
     lane's variables: on a level set the strain is fixed by the background up to one real constant where the trace-free
     Hessian of F^(-3/4) is non-zero (Lemma 4, consequence (1); proved). Whether the finite-dimensional variety of
     candidate jets has real non-symmetric points is the open question (M21's nonlinear core; cluster job K1).
   - (a) is not proved. Nothing here uses G != 0 decisively; the places where it enters are normal form II, the
     relation u(nu F) = (d_chi mu) G between the strain and the normal derivative of F (NOTES Sec. 5), and M21's pivots.
3. Counts: reproduced exactly (Lemma 5). No discrepancy found.
4. Exact checks: translation seed (exact symbolic, all forms); X3's certified stage-9 point (float64, Section 3).

## 3. Numerical check on non-symmetric data (CLAIM, float64)

`x3_to_flow.py` converts X3's certified stage-9 jet (Cartesian, M16's layout; dilated by 0.12 for scaling) to the chart
(psi, t, chi): grad psi = u x B integrates (3e-17), the t-equations are consistent (3e-15 relative), the Jacobian is 1
(1e-14), F is independent of chi through degree 8 (2e-13), the flow equation and det DY = 1 hold to 1e-9, and all 165
Taylor coefficients of K of the stage-9 flow system vanish to 2e-9 (`runs/x3_to_flow.txt`). G = -0.021173 before
dilation, equal to X3's certified value. Limits: p = |u x B|^2 = 0.046 at this point, so the intrinsic chart is badly
scaled there; float64 does not resolve Jacobian ranks beyond stage 6 nor the stage-10 obstruction in this chart
(`x3_kernels.py`). High precision would be needed for stage-9/10 work in intrinsic variables at this point.

## 4. The search for a real positivity or sign argument: what was tried, and the outcome (negative)

No sign argument was found. For the record, the sources of real positivity in this formulation and what each gives:

- **Pivots.** The two discriminants that make M21's finite type real (strain, umbilic) are the only places found where
  reality is used. In these variables the strain one reads: d_chi gamma is trace-free for the level-set metric gamma, the
  B-type characteristics are the null directions of the orbit-space cometric gamma^-1 + N^2 d_t (x) d_t, and a tensor
  that is gamma-trace-free cannot be conformal for the latter because tr_gamma(gamma + N^2 dt-part) = 2 + p > 0 (hand).
- **Gauss + tau_1** give \|K^o\|^2 = -(2/3) N^(1/2) d_t^2 (N^(3/2)) - Lap_{N gamma} N >= 0. This is the refined Kato inequality
  (\|grad chi\|^(1/2) subharmonic); it holds for every harmonic function and constrains nothing (hand; consistent with the
  verified forms of tau_1 and Gauss).
- **Convexity of the evolution.** d_chi h = a_c + (\|h\|^2/2) gamma with a_c trace-free (Lemma 7 (b)): pointwise in (psi,t)
  the conformal structure moves in the hyperbolic plane with covariant acceleration a_c. Locally this is an identity. For
  closed u-orbits (the toroidal problem; all orbits then have the same chi-period) it gives necessary conditions that are
  genuinely real: the orbit integral of a_c equals -(1/2) times the orbit integral of \|h\|^2 gamma (negative definite),
  and the orbit average of E(gamma) + (1/2) tr E(gamma) gamma vanishes (hand-derived, not machine-checked). I could not
  turn them into a contradiction: the "potential" 2 N kappa is neither convex nor concave along these geodesics
  (its second variation is in Lemma 7 (a)).
- **Bochner / Weitzenboeck on a level set.** With the second variation of Lemma 7 and the Weitzenboeck identity
  Lap log\|h\| = 2 kappa + div(h div h / sigma^2) (both machine-checked), the second tower equation becomes
  (N^2/2s) \|grad(s/N) - 2 h A\|^2 = (an expression in the background, the Codazzi defect A and a_c), s = \|h\|^2/2.
  The square is non-negative on every real solution, so the right-hand side is a necessary sign condition (for instance
  4 Lap_gamma log N + c <= 0 in the sub-case A = 0, a_c = 0), but it is not contradicted by anything else I could derive.
- **Fixed-F moduli (Lemma 6).** "The jets of G(psi,F) determine the jets of (p, n)" is equivalent to rigidity; as a
  criterion on the 9-dimensional family of M21 it is the statement that V(B) is spanned by Killing fields, i.e. the same
  core.
- **Why a pointwise identity of low order cannot exist.** Certified real non-symmetric jets exist through stage 9, so
  any sign contradiction must involve the stage-10 conditions (weight 9 in these variables). Near symmetry the known
  obstructions are linear or generic quadratic (X15, X17, X22), with no sign structure. So there is no evidence that
  reality beyond the two pivot discriminants is needed, and no candidate identity.

## 5. What remains open, and suggestions

- The decision itself: real non-symmetric points of the finite-dimensional core (M21's export; cluster job K1).
- If a sign argument exists, the global (closed-orbit) identities of Section 4 are the place where reality enters in
  an essential way; they concern the toroidal problem, not germs.
- For further numerics in intrinsic variables use the flow form (`flowjet.py`: residual = Taylor coefficients of one
  scalar K; unknowns Y_0 and F; rotations, t0(psi) and two scalings as the only gauge), in high precision and at a point
  with p of order one.

## Files (all in `swarm/M20/`)
`theorem.md` (Lemmas 1-7), `NOTES.md`; `dp.py` (jet symbols), `nf_ricci.py`, `nf2_ricci.py`, `nf_eqs.py`, `nf_split.py`,
`strain_sys.py`, `verify_L1.py`, `check_slice.py`, `check_seed.py`, `check_hessian.py` (exact symbolic checks);
`flowjet.py` (flow-form jets, jax), `seed_ranks.py`, `x3_to_flow.py`, `x3_kernels.py` (float64); logs and pickles in `runs/`.
