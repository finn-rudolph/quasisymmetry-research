# Lemma (C7): vacuum fields with |B| constant along field lines are helicoidal

**Theorem.** Let Ω ⊂ R³ be open and connected and χ ∈ C²(Ω) non-constant with

    Δχ = 0   and   ∇χ·∇|∇χ|² = 0      (harmonic and ∞-harmonic, "perfectly harmonic").

Then, after a rigid motion, on Ω

    χ = a x₃ + b      or      χ = a (φ + λ x₃) + b,     φ = arg(x₁ + i x₂),

with constants a ≠ 0, λ, b (λ = 0: the polar angle). Level sets: parallel planes, a pencil of planes, or
coaxial helicoids.

**Corollary (resonant vacuum quasisymmetry).** A vacuum field B = ∇χ (Δχ = 0) with B·∇|B| = 0 on a connected
open set is, up to a rigid motion, B = a e₃ or B = a(e_φ/ρ + λ e₃). It is invariant under all rotations about
and translations along the x₃ axis. No closed-line or nested-surface hypothesis is needed. In a toroidal domain
(field lines must stay in a compact set) only B = a ∇φ survives, which is axisymmetric.
So the "resonant" branch of quasisymmetry (ι = N/M everywhere, |B| constant along every line) contains no
non-symmetric vacuum field. (C3's Theorem B covers the non-vacuum cases under a closed-line hypothesis.)

Literature: such χ are p-harmonic for every p. In R² the classification (affine or polar angle) is Aronsson,
Ark. Mat. 1967. Hoppe–Tkachev, arXiv:1708.05397, list only x₃, φ and x₃ − φ in R³ and give no classification;
I did not find the R³ statement in the literature.

Evidence level: proof by hand plus exact computer algebra (sympy over Q); every computational step is a
`PASS` line of `ph_proof.py` (run: `swarm/sw run C7 swarm/C7/ph_proof.py`, 50 s). Step numbers below match.

## 0. Reductions

χ is real-analytic. Put B = ∇χ, B = |B|, n = B/B on Ω₀ = {∇χ ≠ 0} (open, dense).
The hypotheses say Hess χ is trace-free and Hess χ(n, n) = 0. Hence
- ∇·n = (Δχ − n·∇B)/B = 0: the level sets are minimal surfaces;
- n·∇B = 0; and since ∇×(Bn) = 0, the field lines have curvature vector (n·∇)n = ∇ln B, tangent to the leaves.

Let ±k be the principal curvatures of the leaves (k ≥ 0, analytic k²) and β = ∇ ln B.

*Case k ≡ 0 on an open set (planar leaves).* Locally the leaves are planes n(t)·x = d(t), t = χ, so
∇χ = n/D, D = d′ − n′·x, and Δχ = −(d″ − n″·x)/D³. Harmonicity gives n″ = c n, d″ = c d with
c = n·n″ = −|n′|², and |n′| = ω is constant. ω = 0: parallel planes, χ affine. ω ≠ 0: n = a cos ωt + b sin ωt,
d = n·x₀: a pencil of planes through a line, χ = φ/ω + const. By analyticity this holds on Ω.

*Case β ≡ 0 on an open set.* Then |∇χ| is constant, ½Δ|∇χ|² = |Hess χ|² = 0, χ is affine.

So assume k ≠ 0 and β ≠ 0 on an open dense set Ω₁ and work there.

## 1. Moving frame

e₃ = n, e₁, e₂ = n × e₁ unit principal directions of the leaf with h(e₁,e₁) = k > 0. With ∇_X e_a = ω_a^b(X) e_b:

    ω_3^1 = k θ¹ + b₁ θ³,   ω_3^2 = −k θ² + b₂ θ³,   ω_1^2 = p θ¹ + q θ² + r θ³,     (b₁, b₂) = (e₁, e₂) ln B.

(The θ³ components of ω_3^a are the components of (n·∇)n = β.)  Commutators:
[e₂,e₃] = r e₁ − k e₂ + b₂ e₃, [e₃,e₁] = −k e₁ + r e₂ − b₁ e₃, [e₁,e₂] = −p e₁ − q e₂.
Flatness dω = ω∧ω and d(d ln B) = 0 give (PASS 1, 1′), with s := e₃k, a := e₁p, c := e₁q:

    e(k)  = (−2kq, 2kp, s)
    e(b₁) = (s + k² + b₁² + b₂p,  2kr + b₁b₂ + b₂q,  r b₂ − k b₁)
    e(b₂) = (2kr + b₁b₂ − b₁p,  −s + k² + b₂² − b₁q,  k b₂ − r b₁)
    e(p)  = (a,  c + p² + q² − k²,  e₁r − pk + qr − r b₁ + k b₂)
    e(q)  = (c,  −a,  e₂r − pr + qk − r b₂ + k b₁).

Notation: N = b₁² + b₂², X = b₁² − b₂², Y = 2b₁b₂.

## 2. First prolongation (PASS 2a–2d)

The identities [e_a,e_b]f = c_ab^c e_c f for f = k, b₁, b₂ give
- (C2) s = e₃k = X/4 (geometrically: the lapse w = 1/B is a Jacobi field on every leaf, and the t-derivative
  of the Jacobi equation is h^{ij}∇_i∇_j w^{3/2} = 0);
- e₁r, e₂r, e₃r as explicit functions of (k, b, p, q, r) (`rtable` in the script);
- (C3) −kN + rY − 4k(b₁q − b₂p) + 4k³ − 8kr² = 0.

Consequences used below: e₃(b₁ − σb₂) = (σr − k)(b₁ + σb₂) for σ = ±1 (PASS 4d), and

**Lemma R.** b₁ e₃(b₁/k) + b₂ e₃(b₂/k) = −X(1 + N/4k²) (PASS 4e). So if b₁/k and b₂/k are both constant on an
open set, then X = 0 there.

## 3. Elimination of p, q (PASS 3a, 3b)

Write β̄(p + iq) = P + iQ, i.e. P = b₁p + b₂q, Q = b₁q − b₂p. (C3) is linear in Q with coefficient −4k, and
C4 := e₃(C3) is linear in P:  C4 = const·k^m·coefP·P + X·(polynomial),  coefP := N r + b₁b₂k.

## 4. Generic branch: coefP ≠ 0 on an open dense set

There p, q are explicit rational functions of z = (k, b₁, b₂, r), so every e_a(z) is an explicit rational
function of z, and the structure equations hold iff 16 rational functions of z vanish along the solution:
agreement of e₃p, e₃q with the table, e₁p + e₂q = 0, the Gauss equation, and the 12 commutator identities for
k, b₁, b₂, r. They are homogeneous (dilations), so k = 1 can be taken in polynomial computations. Results:

- (4a) the first two are b₁F₄G₉ and b₂F₄G₉, F₄ = 32k²r² − (N + 4k²)² − Y²/2, G₉ of degree 9. By analyticity
  F₄ ≡ 0 (case A) or G₉ ≡ 0 (case B) along the solution.
- **X ≡ 0.** Then b₂ = σb₁ and by (4d) r = σk. On W₁ = {b₂ = σb₁, r = σk} all 16 conditions vanish, W₁ is
  invariant, and p = σk²/(2b₁), q = −k²/(2b₁) (PASS 4b, 4c). These are exactly the invariants of
  χ_h = φ + λx₃, computed directly from the function (PASS 7): k = r = λ/(1 + λ²ρ²),
  b₁ = b₂ = −1/(√2 ρ(1 + λ²ρ²)), p = −q = −λ²ρ/(√2(1 + λ²ρ²)) for λ > 0 (frame e₁,₂ = (e_ρ ∓ t)/√2,
  t = (λρ e_φ − e_z)/√(1+λ²ρ²)); every (k > 0, b₁ ≠ 0, σ) occurs for a suitable λ, ρ, sign of λ and frame flip.
  *Uniqueness.* On W₁ the frame and (k, b₁) satisfy, along any curve γ, the ODE ė_a = ω_a^b(γ̇)e_b,
  (k, b₁)˙ = F_c(k, b₁)(γ̇·e_c) with coefficients that are fixed functions of (k, b₁). Two solutions with the same
  frame and (k, b₁) at one point therefore have the same frame field, hence the same n and the same d ln B:
  ∇χ = c∇χ_h after a rigid motion. So χ = a(φ + λx₃) + b.
- **X ≢ 0, case B** (G₉ ≡ 0, F₄ ≢ 0). Then also G₁₁ = 0 (Gauss equation = F₄G₁₁) and G₁₃ = 0
  (e₁p + e₂q = X·G₁₃) (PASS 4f). After removing factors that vanish only on {XN = 0} or are positive definite,
  Res_r(G₉,G₁₁) and Res_r(G₉,G₁₃) are coprime (PASS 4g), so (b₁/k, b₂/k) takes finitely many values, hence is
  constant, and Lemma R gives X = 0: contradiction.
- **X ≢ 0, case A** (F₄ ≡ 0; this hypersurface is e₃-invariant). G₁₃ = 0, and Res_r(F₄,G₁₃) vanishes at real
  points with XN ≠ 0 only on g₆ := 9N³ − 60N²k² − 128Nk⁴ + 1024k⁶ − 168Y²k² = 0 (PASS 4h). So g₆ ≡ 0 along the
  solution, and e₃(g₆) = 28kX·T with T = 24krY − 3N² − 3Y² + 4k²N + 64k⁴ (PASS 4i) gives T ≡ 0.
  If Y ≡ 0, T = 0 fixes N/k² and (b₁/k, b₂/k) is constant (PASS 4k). Otherwise T = 0 gives r, and the numerator
  of e₁(T) is coprime to g₆ (PASS 4j): again finitely many values of (b₁/k, b₂/k). Lemma R: X = 0, contradiction.
  (On {F₄ = 0, T = 0} all 16 conditions, e_a(F₄) and e₃(T) do vanish, checked to 50 digits in `ph_W3.py`; only
  e₁(T), e₂(T) fail. This branch is the reason the e₃-chain alone does not suffice.)

## 6. Branch coefP ≡ 0 on an open set

Then r = −kb₁b₂/N, and e₃(r) = table value gives P = 3XY(4k² + N)/(8N²) (PASS 6a). With z = (k, b₁, b₂) the
conditions (the 16 above, e_a(r) = table, C4) have, off {XN = 0}, finitely many common zeros in (b₁/k, b₂/k)
(PASS 6b), so X = 0 by Lemma R; but X = 0 forces r = σk while coefP = 0 gives r = −σk/2 (PASS 6c). Empty.

## Conclusion

On Ω₁ the solution has X ≡ 0 and is a helicoid function on an open set; by analyticity on all of Ω. ∎

## Remarks
- Along field lines N + 4k² is conserved (e₃N = −2kX, e₃k = X/4), besides B.
- Files: `ph_proof.py` (certificate), `ph_frame.py`, `ph_chain.py`, `ph_elim.py`, `ph_full.py`, `ph_cases.py`,
  `ph_caseA.py`, `ph_W3.py` (exploration that led to it).
