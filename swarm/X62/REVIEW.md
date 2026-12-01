Last updated 2026-12-01 by the referee of X62 (Claude Opus 5.5)

# X62 review: circle rigidity at a_F = a_G = 0 for all d_FG, d_GG

Refereed: `BRIEF.md` (= `lane/BRIEF.md`), `lane/result.md` (525 lines), `lane/check.py`, `lane/NOTES.md` (one status
line), `lane/INBOX.md` (empty), the attachments `lane/degenerate_axis.md` (identical to `statements/degenerate_axis.md`)
and `lane/X59_result.md`. Compared with `swarm/X59/REVIEW.md`, `swarm/X59/REVIEW_2.md` (and its `review2/`),
`swarm/X60/REVIEW.md`, `statements/degenerate_axis.dictionary.md` and the graph index.

Every computation ran pinned to cores 0-7 under a 3 GB cgroup cap (the wrapper is in `review/rerun.sh`; Singular through
`qslib.singular.run`, cores 0-7). Peak 77 MB, about 8 min in total. `review/rerun.sh` regenerates `review/rerun.log`.
Nothing in `review/` imports the lane's scripts; the polynomial is read from `statements/degenerate_axis.md` by my own
loader (`review/phat.py`).
- Lane: `check.py` on a scratch copy whose sha256 sums match `lane/SHA256SUMS.txt`: passes, 0.8 s.
- `review/check_reduced.py` (5 s): the dimension theorem re-derived from X59's reduced system (fact 9, ACCEPTED),
  not from the lane's code.
  - The second moment solved for b' is (7).
  - The compatibility condition (8) as a polynomial in (x, y, m, b). Its Newton polygon in (b, m) has, for
    n = deg P = 3, 2, 1, exactly one upper edge, from b^5 to m^(2n), with every other monomial strictly inside. The
    edge balance is B^5 = -Q_n^2/(r^2 y).
  - The chart identities and both equations of (9); the exact identities (11) and (12); the operator L with exponents
    -1 ± 1/sqrt 2; B_0 = 32E - 32r/7 and J_0(E) = 384E^2/7.
  - (13), the drift identity (5), the quadrature (4), the curvature cubic, the sphere convexity.
- `review/check_families.py` (1.4 s): the moving solutions, straight from Phat.
  - The jets p_j are computed along the constant-b magnetic flow and substituted into Phat; no reduced moments are
    used.
  - On that flow: w Im(Phat)/8 = (d_FG m + d_GG j)' and Re(Phat) = 4 a_FFF + 8 H (u u')'.
  - Hence: both roots b of H = 0 give Phat = 0 exactly (checked at a rational state, with surds); helices give
    (u u')' = 0; a state with H != 0 gives Re(Phat) != 0.
- `review/check_weights.py` (8 s): the speed equation on a fixed hyperbolic shape, straight from Phat.
  - For every seven constants, w Im(Phat) has degree 6 in the speed, with top coefficient 2 (u k_ll)_l; for
    constant k it has degree 4, with top coefficient -2k (u w_ll)_l.
  - The constants and I enter only in degrees <= 3. Jet weights in Phat are <= 6, and <= 3 in terms with a constant.
- `review/elimination_ext.py`: REVIEW_2's mod-p fibre and invariance test (a second engine: Singular, a different
  formulation), run at the loci X62 treats by separate arguments. About 6 min.
  - P constant (c = d = g_0 = 0, k != 0): no non-stationary orbit (mod 32003 and 1000003). This is the lane's
    "a_0 = 0, then H = 0, k = 0" step.
  - P linear (d = g_0 = 0, c != 0), two primes; and P with a triple root: likewise none.
  - At c = d = g_0 = k = 0 (guard w Q H x): every invariant set lies in {H = 0} or {x = 0}, the magnetic and helical
    families. Control: without H in the guard, the 2-dimensional set {H = 0} appears.

## Summary

- **The main claim holds.** At a_F = a_G = 0, with any d_FG, d_GG, eta, a_FF, a_FFF, every solution with periodic
  kappa, tau and m is a circle. **proved | ACCEPTED.**
  - This settles the statement's question in this sector.
  - Hypotheses: periodicity of kappa, tau, m only. Closure of the space curve is not used, and stops of mu are allowed.
  - I read the decisive proof line by line and re-derived every identity it uses with my own code. The positive side
    (which solutions exist locally) I confirmed directly from Phat.
- **The decisive new step is the algebraic dimension theorem.** Suppose (c, d, g_0) != 0. Then on any moving arc,
  m and kappa^2 are algebraically dependent.
  - The proof is a Puiseux expansion at a place over m = ∞, first with coefficients in C(u, p)-bar, then in a chart
    adapted to the horizontal Killing momentum.
  - With X59's accepted algebraic-trajectory theorem it already gives the global result for (d_FG, d_GG) != 0; X59's
    dilation theorem covers d_FG = d_GG = 0. The lane also gives a self-contained route through a complete local
    classification and a drift identity.
- **The classification on the energy level is complete.** Take a nonstationary local solution with E, C, K constant
  (as on every periodic solution). It exists only if d_FG = d_GG = c = k = 0, and it is one of:
  - a circular helix;
  - the constant-b magnetic flow on the momentum level H = 0, i.e. P_0 = 2wy - bw = 8E^2/b - 4Eb.

  On both, P_0 Δm = ½∮w > 0 over a period of (kappa, tau), so m is never periodic. All cases are covered: stops,
  y ≡ 0, constant w, the branch rb + Ey ≡ 0, the degrees n = 1, 2, 3 of P, multiple roots, and constant P. No
  exceptional constants.
- **Consistency with REVIEW_2's mod-p evidence: complete.** The helices and magnetic families exist only at
  c = d = g_0 = k = 0, which is REVIEW_2's positive-control point ("helix"). REVIEW_2 sampled generic constants and
  the slices d = k = 0 and g_0 = c = 0, where it found no non-stationary solution; the theorem says exactly that. My
  six extra runs at the loci the proof treats separately agree as well.
- **The elimination lane is unnecessary.** REVIEW_2 asked for an exact elimination to prove "finite type" (step 1).
  X62 proves more, for all parameters: no non-stationary local solution at all unless d_FG = d_GG = c = k = 0. The
  mod-p runs remain as corroboration from a second engine.
- **The brief's question (variational? integrable?) has a deflating answer.** The lane does not say this plainly.
  - The system at a_F = a_G = 0 is overdetermined.
  - Where moving solutions exist, they are the constant-field magnetic flow ∇_s v = -∇w/2 + bJv on a fixed level of
    energy and horizontal momentum. Equivalently, they are Kirchhoff rods (∫(kappa^2/2 + E + b tau)ds). Both are
    trivially variational and Liouville integrable, by the horizontal translation.
  - The length action (3), its Hamiltonian, and the Kaluza-Klein lift with a cyclic angle are correct reformulations
    of that flow with b eliminated. They add nothing to the classification.
  - The "obstruction to a single regular first-order action" is an artifact of eliminating b.
  - The one useful negative is the magnetic obstruction for (a_F, a_G) != 0.
- **The theorems for all seven constants** (graded below):
  - spherical axes: ACCEPTED, but not new beyond X60 plus the main theorem;
  - hyperbolic image on a Euclidean ellipse, including every hyperbolic circle: ACCEPTED, new;
  - for a_G = 0, a_F != 0, images on a nondegenerate conic: ACCEPTED;
  - for a_G = 0, a_F != 0, squared curvature a finite Fourier series or elliptic: accepted in outline.
- **No mathematical error found.** The overstatements are about framing (see Errors).
- **Candid verdict on progress.**
  - Real progress: the dimension theorem, the classification, the drift. About 200 lines, a clean transcendence
    argument, and it closes a sector that X59 and REVIEW_2 left open.
  - Decorative: the variational sections (about 90 lines). They are correct, but they describe solutions that exist
    only at the special constants and never close.
  - Patchwork-type: the a_F != 0 results (about 180 lines). They add special classes (conics, ellipses, Fourier or
    elliptic curvature) to X59's list. The residue tool behind them is new and reusable; the list is not a route to
    the general case.
- **The stellarator-symmetric case (a_G = d_FG = 0, a_F != 0) is not within reach of this proof.** All three of its
  ingredients weaken there:
  - E is not constant;
  - there is one first integral, not two;
  - there is no "algebraic ⇒ circle" theorem at variable energy.

  See Next steps for the one diagnostic I would allow before any lane.

## Verdicts

Notation as in result.md: w = kappa^2, u = 1/w, p = x + iy, r = x^2 + y^2, E = r + w/4, j = (m^2 + u^2)/2,
d = d_FG, g_0 = d_GG, S = rb + wy/2, H = 2E^2 - bS, a = S' = rb', P(t) = k + 3ct - 3dt^2/2 - g_0 t^3/2.

1. **Reduced moments and their smooth extension** (l. 11-30). X59 fact 9, already ACCEPTED (REVIEW_2 verdict 1). It is
   rechecked by the lane's `check.py` and used unchanged.

2. **Algebraic dimension theorem** (l. 148-274). Statement: fix E, C = c, K = k with (c, d, g_0) != 0. On every
   regular real arc with w' != 0 and y != 0, m and w are algebraically dependent; hence w and w' are.
   **proved | ACCEPTED.**
   - Part 1: the transcendence degree is at most 2 (l. 166-192).
     - b is algebraic over C(u, p, m) by (8).
     - At a place over m = ∞, b must have positive degree α, else W = uΞ would be bounded against (6).
     - I replaced the lane's term-by-term degree bound by an exact Newton polygon of the numerator of (8) (check A).
       The only edge is b^5 ↔ m^(2n), so α = 2n/5 and B^5 = -Q_n^2/(r^2 y).
     - The derivative of b then has degree 4n/5, with coefficient B·VB != 0 (VB/B = -x/(5y)). But (7) gives b' of
       degree 3n/5. Correct.
     - The branch rb + Ey ≡ 0 is correct: (6) then makes P(m) algebraic over C(u, p).
   - Part 2: m and w cannot be independent (l. 194-274).
     - The chart: r, ζ = m - i/w, dot = d/dr, A, J. I re-derived (9) from the flow with b', b'' free (check B).
     - The existence of a place with N/Y → i (conjugate place): correct. The bound 3ℓ >= n: correct.
     - Leading coefficients r D D_rr and D^2 (r D_r/D)_r: rechecked.
     - The algebraic solutions of D D_rr = c_1/r: I redid the local exponent analysis at finite r, r = 0 and
       infinity. Only D ∝ sqrt r. So the shapes (10) are D = s, tr or c_0 sqrt r.
     - The affine shapes: identity (11) rechecked. B_0 constant because dr/r has no algebraic primitive. Then
       (1/w)_r has a double pole at r = E against a regular right side.
     - The square-root shape: identity (12) rechecked. The kernel of L has irrational exponents. The particular
       solution B_0 and J_0(E) = 384E^2/7 != 0 give the same double-pole contradiction.
   - Citations: Newton-Puiseux over an algebraically closed field of characteristic 0 (the cited introduction of
     Kedlaya, PAMS 2001, states it), and unique extension of derivations to separable algebraic extensions. Both
     standard.
   - Scope: all real (c, d, g_0) != 0, all k, all E > 0. No exceptional parameter: Q_n, P_n and J_0(E) never vanish.

3. **Meromorphic step on an algebraic arc** (l. 276-301). This is X59's algebraic-trajectory argument (fact 10,
   ACCEPTED), made local and extended to multiple roots of P. **proved | ACCEPTED.**
   - At a higher pole of ω the lane gets h(1 - j/2) = -1 and the coefficient equation (3j/2)(3j/2 - 1) = j. Hence
     j = 10/9, against j > 2.
   - I recomputed both coefficients. At h = 1 they reproduce X59's -45/4 against -3/2 (ratio 15/2).

4. **Completing the classification** (l. 303-327). **proved | ACCEPTED.**
   - Nonconstant P:
     - S' = 0 gives Φ = 0, so the arc lies on a hyperbolic geodesic.
     - Hess w = w g makes dw(ν) constant. The normal component of the magnetic equation then forces b = 0 and a
       vertical tangent.
   - P = k constant, a_0 = S' != 0:
     - First a place over S = ∞ in C(r, S). Bounded Y is impossible, and Y = 4S + O(1/S) would need an algebraic
       primitive of dr/r. So r is algebraic over C(S), i.e. over C(s).
     - Then the place s = ∞. Bounded w is impossible. For w ~ C_1 s^j one gets Ξ/w ~ -3j/(8s), against the
       constant k. (Here S ~ -wy/4 forces j = 2/3, and the coefficient is still nonzero; I checked.)
     - (13) rechecked (check D).
   - Then a_0 = 0, so b and H are constant and k = H u u'. H != 0 is impossible by the cubic coefficient of
     (u u')^2.
   - Exceptional directions:
     - y ≡ 0: then b = 0 and g_0 = 0, and the same cubic coefficient applies.
     - w constant: helices; comparing coefficients of the affine m gives d = g_0 = c = k = 0.
   - Stops: S = 2E^2/b != 0 on a magnetic arc, while the smooth S vanishes at a stop; r = y^2 > 0 on a helix. So no
     regular component ends at a stop, and no analyticity at stops is needed.
   - Mod-p corroboration at P constant, P linear and a triple root: `review/rerun.log`.

5. **Local classification on the energy level** (l. 30-40). Statement: let E > 0 be fixed, with C, K constant and
   a_F = a_G = 0. Every nonstationary solution has d = g_0 = C = K = 0. It is a circular helix, or the constant-b
   magnetic flow with H = 0. Both roots b of (2) occur. **proved | ACCEPTED.**
   - Exhaustiveness: verdicts 2-4.
   - Existence: `review/check_families.py` evaluates Phat directly on the constant-b flow. It finds
     Re(Phat) = 4a_FFF + 8H(u u')' and w Im(Phat)/8 = (dm + g_0 j)'. Both roots of H = 0 give Phat = 0 exactly.
   - Remark: the "two families" are one, namely the constant-b flow (b of either sign) on the level
     P_0 = 8E^2/b - 4Eb. The two "branches" are the two roots of (2) at a fixed state.

6. **Drift identity (5), quadrature (4), elliptic curvature** (l. 108-123). **exact | ACCEPTED** (check E).
   - Drift: 2x' = P_0 m' - w/2, so P_0[m(s+L) - m(s)] = ½∫w over any period of (kappa, tau). This is X59's dilation
     drift (8) at constant b, in another form.
   - The Weierstrass invariants are correct.

7. **Global theorem** (l. 3-5, and "Periodicity gives a_FFF = 0" on l. 29). **proved | ACCEPTED.**
   - Periodicity gives I = 0 and a_FFF = 0 (fact 9). Verdicts 5 and 6 then leave only the stationary case.
   - Alternative route: verdict 2 for (d, g_0) != 0 together with X59 fact 10; X59's dilation theorem for
     d = g_0 = 0.

8. **Length action (3), its Hamiltonian, minimization on graphs, the Kaluza-Klein lift, the rod action, the
   action obstruction** (l. 42-106). Incidental. The grades:
   - the rod criticality (Kirchhoff functional, standard first variation): accepted in outline. Both coefficients
     vanish by the frame equations, which I checked by hand.
   - the identity ∂L_σ/∂ṁ = -σ log(|b_σ|/sqrt(2E)), with b_σ the σ-root of (2): accepted in outline. I re-derived it.
   - Liouville integrability and the lift: CLAIM.
   - The obstruction is correct but trivial: two roots of a quadratic give two accelerations.

9. **Spatial period conditions and Z_* = 0 on a branch** (l. 125-146). Incidental (spatial closure of a family whose
   m never closes).
   - Z_* = 0: accepted in outline; I checked f(-3) = 20/3 at t = 3 and the root w = 2 at t = 8.
   - The closure criterion: CLAIM.

10. **Magnetic obstruction for (a_F, a_G) != 0** (l. 331-338). Statement: no natural magnetic flow (hyperbolic kinetic
    metric, any potential U, any field B) conserves I on an open set of TH^2. **proved | ACCEPTED.**
    - I re-derived I = g(X, v) - a_F m - a_G j with X^♭ = (u/4)(dw - 2dU).
    - X must be Killing, wX^♭ is closed, and the dm∧du coefficient 3(α + βm + δm^2)/u^4 + δ/u^2 kills every Killing
      field.
    - A precise negative in a narrow class (brief item 3).

11. **Variable-energy rod balance and the stellarator dilation identity** (l. 340-352).
    - |F| = E, G' = t×F and F' = bG' + λ(F - Et): **exact | ACCEPTED**. I checked all three Frenet components by
      hand from p' = i(b - 2y)p - w/4 + λp.
    - The weighted identity (ρ g(D_1, v) - ρ b m w)' = ρw/2 - (ρb)' m w, with ρ periodic for even kappa, tau:
      **ACCEPTED** (re-derived).
    - Consequences:
      - b' = λb cannot close;
      - constant b forces a_F b < 0.

      Accepted in outline. They are narrow and no step toward the stellarator case.

12. **Spherical axes, all seven constants** (l. 354-361). **proved | ACCEPTED.**
    - On the sphere u_m = -tan θ and j_mm = sec^2 θ/2 (check F).
    - V vanishes at both extremes of m, so a convex or affine V gives a fixed sign, against ∮Vw = 0.
    - a_F = a_G = 0 is verdict 7.
    - What is new compared with X60: see Errors 4 and proposed fact 18.

13. **Conic images in the stretch sector a_G = 0, a_F != 0** (l. 363-393). **proved | ACCEPTED.**
    - Proper arcs: three zeros of m - m_* on a line, against a conic.
    - Whole noncircular ellipse:
      - the speed v_0 is algebraic, by the v^5 or v^3 coefficient of the flux;
      - the residue -4aλ sqrt(1+λ^2) at infinity is nonzero;
      - the pole orders in (14) are incompatible.
    - Euclidean (= hyperbolic) circle:
      - U = U_* + O(1/w) near u = 0, since u is a coordinate there;
      - the residue of the exact dw would be a nonzero multiple of U_*^2 (U_* = -4V sqrt(1+m_u^2) at u = 0, nonreal);
      - so the speed is constant, and X59's constant-speed theorem applies.
    - Top coefficients: confirmed from Phat (`review/check_weights.py`).

14. **Highest homogeneous part of an algebraic path** (l. 377-379). Statement: a moving arc with a_G = 0, a_F != 0 on
    an irreducible real algebraic curve has a highest part C m^h u^k (m^2 + u^2)^l. **accepted in outline.**
    - The residue argument is the one of verdict 13 and is local.
    - Terse: the passage to finite covers and the real-to-complex irreducibility remark. A second reader would not
      hurt.

15. **Euclidean ellipses, all seven constants** (l. 395-425). **proved | ACCEPTED.** This includes hyperbolic circles
    and ellipses meeting the boundary.
    - The key claim: the full w Im(Phat), not a first integral when a_G != 0, has speed-degree 6 with top coefficient
      (u k_ll)_l/4 (times 8). For constant k it has degree 4. The constants enter only below.
      - I confirmed this straight from Phat on an abstract shape (`review/check_weights.py`), independently of the
        lane's route through the bridge.
    - The residue at infinity -4 sqrt(1+λ^2) λ (a_F + a_G μ), with μ = m_c - λu_c: checked by hand.
    - The t^(-1/3) argument: correct.
    - Circles: the boundary values of V and the final x' = -4a_G u^2 x != 0: correct.
    - Boundary cases: correct, using X59's geodesic theorem.

16. **Stretch sector, temporal obstruction** (l. 427-471). Statement: a_G = 0, a_F != 0, any other constants. If w is a
    finite Fourier series, or algebraic over an elliptic function field of arclength, the closed solution is a circle.
    More generally this holds when ds has at most simple poles and the poles of w all lie over poles of ds, or none
    do. **accepted in outline.**
    - (15) re-derived by hand from X59's (5) and 2yy' = wV - G'.
    - The algebraicity of y and V: the cases g_0 != 0, g_0 = 0 != d and g_0 = d = 0 are all correct.
    - The simple-pole bound: coefficient (γ + δ)(δ - 2γ)/4 != 0 for 0 < δ/γ <= 1/2.
    - The holomorphic-point bound: cases j > 2, 1 < j < 2, j = 2 with W != -4, and j = 2, h = 1, W = -4.
      - In the last case, U = U_* + O(1/w) holds because V - V_* = a(m - m_*) = O(t^3). This should be said.
      - From E' = Vw alone, V - V_* = (E_0^2/8)t + ...; this conflict is a second, shorter contradiction.
    - Missing for ACCEPTED: a second reader of the j = 2 borderline cases with fractional subleading exponents.

17. **Necessary value a_FFF = 3I^2 - 9ν^2ℓ^2/16** for w algebraic over C(e^(iνs)) (l. 473-485). **accepted in
    outline.**
    - It uses X59's real balance (ACCEPTED). The primitive is bounded at a simple pole of ds where u → 0.
    - The arithmetic 12V_*^2 - 6am_*V_* + 3a^2m_*^2 = 9V_*^2 + 3I^2 is correct.

18. **Constant-speed endpoint** (l. 487-495). X59's (ACCEPTED in REVIEW.md, verdict 9), rechecked by the lane.

19. **Sign of the period balance** (l. 497-512). An example of constant-speed stellarator-symmetric data satisfying
    the first equation and the imaginary moment, on which X59's (21) takes either sign. **CLAIM**, incidental, not
    checked.
    - Its message is credible and useful: (21) alone cannot decide the stellarator case.

## Errors and overstatements

No mathematical error found.

1. Title, l. 3-5 and l. 30-40: "two variational branches", "two integrable magnetic families with opposite signs".
   - There is one family: the constant-b magnetic flow on the level P_0 = 8E^2/b - 4Eb (b of either sign).
   - It exists only at d_FG = d_GG = c = k = 0 and never has periodic m.
   - The title advertises the decorative half of the result. A fitting title: "Circle rigidity at a_F = a_G = 0".
2. l. 5 and l. 104-106: the "obstruction to a single regular first-order action" only reflects the elimination of b.
   With b as a constant, the natural Lagrangian ½|v|_g^2 - w/2 + bA (dA the area form) gives the flow. It should be
   stated that way, or dropped.
3. l. 72-76, "Liouville integrability for each branch": true, and immediate from the horizontal translation.
4. l. 7 and l. 354: "for all seven constants, a closed spatial axis contained in a sphere is a circle".
   - For (a_F, a_G) != 0 this is X60's convexity argument; X59's referee noted that X60 needs no embeddedness there.
   - The new part is a_F = a_G = 0, a corollary of the main theorem. X60 should be cited.
5. l. 3: "Every closed solution". The proof uses only periodicity of kappa, tau, m, which is stronger. l. 3 says so
   in the second sentence; the theorem statements should say it too.
6. l. 229: typo "1/2,qquad".
7. l. 468 (temporal theorem, last case): add "since V - V_* = a(m - m_*) = O(t^3)" to justify U = U_* + O(1/w).

## Relation to the graph

The graph index still has no node for the limit system. REVIEW.md facts 1-8 and REVIEW_2 facts 9-14 are unmerged; the
related open node is Q8 [4b1dee36]. "The limit system" means `statements/degenerate_axis.md` (M126's W → 0 limit at
third order; dictionary checked in X59's REVIEW.md). No result below contradicts a fact. Proposed entries, to sit with
those facts:

15. **Circle rigidity of the limit system at a_F = a_G = 0 (X62).**
    - Statement: at a_F = a_G = 0, with any d_FG, d_GG, eta, a_FF, a_FFF, every solution of the limit system with
      periodic kappa, tau, m is a circle.
    - Stops of mu are allowed, and closure of the space curve is not used.
    - In particular, the stellarator-symmetric limit system at a_F = 0 (d_FG = 0) has only circles.
    - Grade: proved | ACCEPTED.
    - Evidence: `swarm/X62/lane/result.md` l. 11-40, 108-123, 148-327; `swarm/X62/review/check_reduced.py`,
      `check_families.py`, `rerun.log`.
16. **No moving local solutions off a codimension-4 set (X62).**
    - Statement: at a_F = a_G = 0, I = 0, a_FFF = 0 (equivalently, E, C, K constant), a nonstationary local solution
      exists only if d_FG = d_GG = c = k = 0.
    - It is then a circular helix, or the constant-b magnetic flow on H = 0 (P_0 = 8E^2/b - 4Eb).
    - Grade: proved | ACCEPTED.
    - Evidence: as for 15, and `review/elimination_ext.py` (mod-p corroboration at P constant, linear, triple root,
      and the decomposition at c = d = g_0 = k = 0).
    - This supersedes REVIEW_2 fact 13 (CLAIM, finite type at sample constants) and answers REVIEW_2 open question 1.
17. **Elliptic images (X62).**
    - Statement: for all seven constants, a closed solution whose image mu lies on a Euclidean ellipse (including
      every hyperbolic circle, and ellipses meeting the boundary) is a circle.
    - For a_G = 0, a_F != 0 the same holds for any nondegenerate Euclidean conic.
    - Grade: proved | ACCEPTED.
    - Evidence: `lane/result.md` l. 363-425; `review/check_weights.py`.
18. **Spherical axes (X62 with X60).**
    - Statement: for all seven constants, a solution whose space curve lies on a round sphere is a circle.
    - No embeddedness is needed.
    - Grade: proved | ACCEPTED.
    - The (a_F, a_G) != 0 part is X60's argument (X60 fact 4, ACCEPTED). The a_F = a_G = 0 part follows from fact 15.
19. **Stretch sector, temporal classes (X62).**
    - Statement: a_G = 0, a_F != 0. If w is a finite Fourier series or algebraic over an elliptic function field of
      arclength, the closed solution is a circle.
    - If w is algebraic over C(e^(iνs)) and the solution is not a circle, then a_FFF = 3I^2 - 9ν^2ℓ^2/16 for a
      nonzero rational ℓ.
    - Grade: proved | accepted in outline.
    - Evidence: `lane/result.md` l. 427-485.
20. **No natural magnetic action for (a_F, a_G) != 0 (X62).**
    - Statement: no flow ∇_s v = -∇U + BJv on H^2 conserves I on an open set of TH^2 unless a_F = a_G = 0.
    - Grade: proved | ACCEPTED.
    - Evidence: `lane/result.md` l. 331-338.

Not for the graph: the actions of verdict 8, the spatial period conditions, the sign example (incidental).

## Open questions

1. **The stretch case a_G = d_FG = 0, a_F != 0 (the stellarator-symmetric limit system).**
   - Is the system of finite type? Its pieces: E' = a m w, the flux (15) = c, and Re(Phat) = 0.
   - If so, at which constants does it admit non-stationary local solutions?
   - The state is 6-dimensional (x, y, w, m, b, b'), against 4 at a_F = 0. With b'' eliminated through the flux, the
     real equation is one algebraic condition R_1 = 0 on it.
2. **An algebraic-trajectory theorem at variable energy (a_G = 0).**
   - If w and w' are algebraically dependent on a moving arc, is the closed solution a circle?
   - X62's residue method does it for conic images and for Fourier or elliptic w only.
3. **a_G != 0, general images**: the same two questions.
4. **Use at small W.** X63's referee found that the mechanics does not lift to W ≠ 0 (`swarm/X63/REVIEW.md`). What
   remains is a compactness use of the limit theorem.
   - The question: does fact 15, with the C^0 isolation of the circle (REVIEW_2 fact 11), give a corner of (N) near
     a_F = a_G = 0? The corner: W small relative to bounded constants, with no noncircular axes.
   - The limit input is now global, with no near-circle or derivative hypothesis.
   - The bound-free scaling step (`swarm/X60/REVIEW.md`, open question 3) is still needed for that.

## What it answers

- **The brief's question** ("variational or integrable, and can that classify closed solutions?").
  - Classification: yes, completely, at a_F = a_G = 0.
  - Variational or integrable: no, in substance. The system is overdetermined. The variational and integrable
    structure X59 saw belongs to the constant-b magnetic flow, which survives only at d_FG = d_GG = c = k = 0.
  - The lane found the classification by abandoning the brief's lead. It used a transcendence argument (REVIEW_2's
    finite-type idea, made into a proof), not a Lagrangian.
- **The statement's question** (`statements/degenerate_axis.md`): answered yes in the sector a_F = a_G = 0. Open for
  (a_F, a_G) != 0, apart from the special classes above.
- **Premise check.**
  - The brief asked the right global question but steered toward Lagrangians and integrability. The brief was
    written before REVIEW_2's mod-p evidence of overdetermination existed (X62 launched in b033778, REVIEW_2 in
    1547b6d), and that evidence was not passed on (`lane/INBOX.md` is empty). So the steer was reasonable when it was
    written, but it pointed the wrong way.
  - The lane spent about a third of its result on actions. Had the brief said "overdetermined; prove finite type for
    all constants", the same theorem would likely have come with less decoration. Lesson for brief writing: when a
    referee is still running on the attached result, say so, and forward its findings to the lane's inbox.
  - The dictionary is unchanged and correct (checked in X59's REVIEW.md). The attachment equals the statement.
- **For the equilibrium problem.** Nothing direct; these are statements about the W → 0 limit system.
  - X63's referee closed the lift of the mechanics to W ≠ 0. So the value is the corner of (N) at small W with
    bounded constants, after the bound-free scaling step. Fact 15 removes the near-circle hypothesis on the limit
    side of that corner at a_F = a_G = 0.
  - It is not progress on (AX), (AX0) or (AX_p) as such.

## Tools and techniques

- **A transcendence-degree bound from a Newton polygon at infinity.** The setting: an overdetermined analytic ODE
  system with one algebraic compatibility condition.
  - Pass to the field generated by an orbit, and take a place over a coordinate at infinity, with the other
    coordinates' function field as coefficients.
  - The compatibility condition's Newton polygon fixes the leading power of the unknown.
  - Then the derivation computed on the Puiseux series disagrees with the ODE at leading order.
  - This turns REVIEW_2's mod-p finite-type evidence into a proof for all parameters, with no elimination. It is the
    reusable tool of the lane, for any limit system with enough first integrals.
- **A chart adapted to a Killing momentum.** Use dot = d/dr with r = E - w/4 and ζ = m - iu. The moment laws become
  Euler-type ODEs for leading coefficients, whose algebraic solutions are few (D ∝ 1, r or sqrt r).
- **The speed as an algebraic function on a fixed shape, plus residues.**
  - Write E' = Vw as the differential identity (14). On a fixed image curve the speed is algebraic by the top
    v-coefficient of Im(Phat).
  - Residues at the points at infinity, or at u = 0, then decide.
  - Good for "does a given curve family in H^2 carry a solution", for any constants.
- Not new: the drift identity (X59 (8)), the rod balances (X59).

## Important

- **The main theorem is ACCEPTED.** At a_F = a_G = 0 the limit system has only circles (periodic kappa, tau, m
  suffice); this closes the sector X59 and REVIEW_2 left open.
- **The exact-elimination lane proposed in REVIEW_2 (next step 1) is unnecessary.** Do not launch it.
- **No accepted fact is shown wrong.** REVIEW_2's fact 13 (CLAIM) is superseded by facts 15-16 above.
- **Case A** (stellarator-symmetric, a_F != 0) is the only limit case without a proof.
  - X61's referee and I name the same single next step for it, the algebraic finite-type test, and no more numerics.
  - X63's referee sees no reason for new lanes for the sake of all W, and leaves this corner to the X61 and X62
    reviews.
  - My recommendation is under Next steps 2.
- **Git.** Every file `result.md` cites is in git: `check.py`, the attachments, and the sums in `SHA256SUMS.txt`
  match. `REVIEW.md` and `review/` are not committed (I do not commit).

## Next steps

1. **No more lane time on a_F = a_G = 0.**
2. **Stellarator-symmetric stretch case: not reachable by transfer of this proof.** All three ingredients weaken
   (constant energy, two first integrals, the algebraic theorem). My recommendation, candidly:
   - Do not start a proof lane, and do not extend the special-class results (conics, Fourier, elliptic). That would be
     patchwork.
   - At most one computational diagnostic first (REVIEW_2 next step 2, reformulated). REVIEW_2's naive version
     (fibre tests in 6 variables, 5-6 prolongations of a polynomial of degree ≈ 20+) is likely too heavy.
     - Use the symmetry instead. At a symmetry section x = m = b' = 0, so stellarator-symmetric orbits cross the
       3-dimensional section (y, w, b).
     - The even Taylor coefficients R_1, R_1'', R_1'''', ... of Re(Phat) along the orbit must vanish there, the odd
       ones vanishing by symmetry. Their parameters: a_F, d_GG, c, a_FFF, one of them removable by scaling.
     - Test mod p, at random parameters, whether the first four have a common zero with r w != 0. This is X61's open
       question 1, cut from 6 dimensions to 3.
     - Controls at a_F = 0:
       - with a_FFF = 0 and d_GG != 0 or c != 0, facts 15-16 predict no common zero;
       - with d_GG = c = a_FFF = 0, the helices and the magnetic family must give a 2-dimensional set.
     - Stop rule: if the set is empty at generic parameters, a 2-h proof lane in X62's style is justified, with
       facts 15-16 and this test as known results. If not, hand the points to X61's shooting code as initial data.
       In either case nothing beyond.
   - Weigh the project value first. Even a complete limit classification gives (N) only in a corner (small W, bounded
     constants) and only after the bound-free scaling step. X63 removed the hope of a structure valid for all W.
     - My verdict: stop the degenerate-axis route here, unless the orchestrator wants the limit system closed as a
       theorem in its own right.
     - If it does, the section test is the one slot I would spend, and only with its stop rule.
3. **Graph merge:** X59 REVIEW.md facts 1-8, REVIEW_2 facts 9-12 and 14, and facts 15-20 above, under Q8 [4b1dee36].
   Drop REVIEW_2 fact 13 (superseded). `statements/degenerate_axis.md` could note that a_F = a_G = 0 is settled
   (orchestrator's call).
