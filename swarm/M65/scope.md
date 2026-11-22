Last updated 2026-11-22 00:11 by M65 (Claude Fable 5.2)

# M65: the real scope of (AX) in Theorem 1 (brief item 1)

Evidence: the reduction below is a hand argument from refereed statements (M24 Theorem 1 and Lemma N, K; M27
Theorem A; M32 Lemma 2 (d)); the formulas are exact (sympy, `s1_scope_check.py`, `runs/s1_scope_check.txt`).
Unrefereed: CLAIM until a referee has read it. It changes no fact of the graph; it restricts what Theorem 1 uses.

## 1. Formulas (exact)

Normal form of an invariant axis-type second jet over (h, g, s) (M27 Sec. 3 (AX); M40 Sec. 0): B(0) = u(0) = e_z,
Hess chi(0) = [[0, h, 1], [h, 0, 0], [1, 0, 0]], grad u(0) = [[0, r, 1], [t, 0, 0], [-1, 0, 0]], r = h - g/2,
t = 2s - h + g/2; kappa = 1, n = e_x (the symmetry line), b = e_y, W(0) = 2g. Put

    v := g - 4h + 4s.

(F1) With grad psi = B x u:  Q := Hess_perp psi (0) = diag(-v/2, -g/2),  det Q = g v / 4.
     (Directly from the two matrices; equal to M32 Lemma 2 (d) at P = s1 = 0, T = -h, tau = g/2 - h, s2 = s, and to
     M24's "Q = diag(h - t, r - h)", Sec. 5, last paragraph. X39 `plane_audit.md` (G1) is the same formula.)
(F2) Near-axis dictionary (M32 Sec. 2): nu eta^2 = -g/2, nu / eta^2 = -v/2 (eta = etabar/kappa, e := eta^2), so

         g = -2 nu e,   v = -2 nu / e,   det Q = nu^2,   e^2 = g / v,
         h = -nu e - tau,   s = -(tau + (nu/2)(e + 1/e)).

     The map (nu, e, tau) -> (h, g, s) is a bijection from {nu != 0, e > 0, tau real} onto {g != 0, g v > 0}: **the
     region g v > 0 is exactly the set of second jets that come from REAL first-order near-axis data** (real nu,
     real etabar), and s = 0 is Mercier's balance tau = -(nu/2)(e + 1/e) (M32 Sec. 2).
(F3) M37 Lemma H at the crossing: z = -i g/2, z' = g s, d = det Q = g v/4, R_d(z) = z^2 + d = g (s - h);
     tau + s2 = (g + v)/4 and (tau + s2)^2 - d = (h - s)^2 (Lemma H (vi), with equality iff h = s).

## 2. The reduction

**Definition.** D_ell := {(h, g, s) in R^3 : g s != 0, g (g - 4h + 4s) > 0};  D_ell,0 := {(h, g) in R^2 : g (g - 4h) > 0}.

**(AX)_ell.** (i)_ell: for (h, g, s) in D_ell there is no real invariant stage-10 jet over (h, g, s).
(ii)_ell: for (h, g) in D_ell,0 every real invariant stage-10 jet over (h, g, 0) has n_2 = 0 (ii-a) and s_1 = n_3 = 0
(ii-b) (notation of M27 Sec. 3, Remark 3).

**Proposition S.** (a) (AX) => (AX)_ell (trivially; not conversely).
(b) (AX)_ell => Theorem 1 (M24 Sec. 5, hypotheses as stated there: Q definite at every point of Gamma).
(c) (AX)_ell does NOT give M27's Theorem A (the local statement at an arbitrary axis-type point with W != 0): that
    needs (AX) for all real (h, g, s), g != 0.

Proof of (b). M27's proof of Theorem A, in its last paragraph ("For M24's Theorem 1"), uses the finite statement
exactly once: at the crossing x0 of the symmetry line l with the axis Gamma, for the 10-jet of (chi, u) at x0 in
normal form, which is a real invariant stage-10 jet over some real (h, g, s) with g != 0 (W != 0 on Gamma: M24 Lemma
N (a)) and k != 0 (X27 Lemma A). Every other step (Lemma F, M22 Corollary 3, Lemma K) has no finite hypothesis.
The transverse Hessian of psi at x0 is determined by the first derivatives of u and B at x0, i.e. by the second jet,
and equals c diag(-v/2, -g/2) with c != 0 by (F1): the normal form is reached by a rotation or reflection (which
changes grad psi = B x u by a sign at most), a dilation x -> lambda x and a scaling chi -> mu chi, u -> u/mu, none of
which changes definiteness. By hypothesis Q is definite at x0, so g v > 0.
If s != 0 then (h, g, s) in D_ell and the jet contradicts (i)_ell; so s = 0, then Q = diag(-(g - 4h)/2, -g/2) is
definite, (h, g) in D_ell,0, and (ii)_ell gives s' = U = U' = 0 at x0. The proof of Theorem A continues unchanged.  QED
(c): Theorem A applies at any axis-type point with W != 0, e.g. on an X-line (indefinite Q); nothing restricts the
sign of g v there.

Remarks. 1. Only the definiteness AT THE CROSSING is used for the scope; definiteness elsewhere on Gamma enters
through Lemma N (a) (W != 0) and Lemma K (the final contradiction).
2. The variant of M27 Sec. 3, Remark 1 ("Gamma is a strict extremum set of psi" instead of a definite Hessian) gives
only g v >= 0 at x0 (and W != 0 has to be assumed): it needs (i) on D_ell and on the parabolic plane v = 0.
3. Symmetry (h, g, s) -> (-h, -g, -s) (the reflection b -> -b; K55) preserves D_ell. Modulo it,
D_ell = {g > 0, v > 0, s != 0}: two open convex wedges (s > 0 and s < 0) cut out by the half-spaces g > 0, v > 0.
4. No inequality beyond g v > 0 follows pointwise from the hypotheses of Theorem 1: Lemma H (vi), |tau + s2| >= omega,
is (h - s)^2 >= 0 at the crossing (F3); closedness of the axis and nestedness are not pointwise.

## 3. Case table (K33)

Parts of (AX) against regions. "Needed" = needed for Theorem 1 as stated (definite Q).

| Part | Region of real parameters | Needed for Theorem 1 | Status of the part there |
|---|---|---|---|
| (i) | D_ell (g v > 0, g s != 0) | **yes** | open; generic validity off a non-explicit Z (fc3ae9bc) |
| (i) | hyperbolic: g v < 0, g s != 0 | no (Theorem A only) | open, same evidence |
| (i) | parabolic: v = 0, g s != 0 | no (only for the strict-extremum variant) | open; contains p0 = (1, -2, 3/2), the one point where (i) is exact over Q |
| (ii-a), (ii-b) | D_ell,0: g (g - 4h) > 0 | **yes** | (ii-b) and the second target of (ii-a) proved for all complex (h, g); first target open |
| (ii-a), (ii-b) | g (g - 4h) <= 0, g != 0 | no | as above |
| all | g = 0 | no (W != 0) | outside (AX) |

Special loci of (i) against D_ell (each plane taken with g s != 0):

| Locus | Role | Meets D_ell where | Needed |
|---|---|---|---|
| h = 0 | guard of CORE10 (fact 344bb284, open) | g (g + 4s) > 0 | yes |
| h = s | degree drop 536 -> 535; Q scalar (circular section); tower not finitely generated (X39) | everywhere (g v = g^2) | yes, the whole plane |
| 2h + s = 0 | degree drop (534 sheets, X40) ; pivot of M63 | g (g - 12h) > 0 | yes |
| 4h + 5g = 0 | degree drop (M31) | g (3g + 2s) > 0 | yes |
| g = 2h (tau = 0) | degree drop (M31) | h (2s - h) > 0 | yes |
| 5h + 4s = 0 | transfer plane of the frozen tower (X39; U9) | g (g - 9h) > 0 | yes |
| h + 2s = 0 | repeated factor of M63's structure (U7) | g (g - 6h) > 0 | yes |
| 8h + g = 0, 16h + g = 0, g = 8h, s = -2h | not guards of CORE10 for (i) | each in an open part | yes (no separate run) |
| v = 0 | transfer plane of X39 (l5 is a d_x-lift); boundary of D_ell | nowhere | **no** |
| 4h^2 + 1 = 0 (K8) | complex planes h = +-i/2 | no real point | no |
| line (1, -2, t) (0ffe66e9) | decided mod two primes | t < 3/2, t != 0 | that half |
| M60's lines (t, -7, 2), (3, t, 2), (3, -7, t) (1de2d8ff) | decided mod two primes | t > 1/4; t < 0 or t > 4; t < 19/4 | those parts |

So the reduction removes the hyperbolic region and the parabolic plane v = 0 from what Theorem 1 needs, and no
other known special locus: every plane of the list meets D_ell in an open piece. In particular the reduction
does not turn any open special case into a closed one; it is a restriction of the domain, to be used by real or
certified-numerical methods (two convex wedges in near-axis coordinates nu < 0, e > 0, tau real).

For (ii): the open pieces of the first target of (ii-a) (h g (8h + g) != 0; h = 0; 8h + g = 0) all meet D_ell,0
(h = 0: g^2 > 0; 8h + g = 0: g (g - 4h) = 96 h^2 > 0), so none drops out.

## 4. Tests on known real jets (K33)

- The second jet of every invariant jet over (h, g, s) IS the normal form, so (F1) holds at every real invariant
  stage-9 jet of the project; `s1_scope_check.py` derives Q from the two matrices alone (ALL OK).
- The 12 rational points of `PRIOR_ART.md` by region (sign of g v): 7 in D_ell, 4 hyperbolic, 1 parabolic
  (`runs/parity.txt`); the certified real zeros of this lane (pairs, triples, Sec. 3 of result.md) all have
  g v > 0, g s != 0: they are jets Theorem 1 does meet at stage 9.
- M56's two certified non-rigid real jets, (1, 6, 0.9746...) and (1, 6, 0.8149...), lie in D_ell (g v = 35.4, 31.6).
