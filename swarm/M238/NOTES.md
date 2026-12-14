STATUS 15:35 | now: skeleton of QS.PreferredHelicity.proof | since last: read brief, sources, defs | next: compile skeleton with named open lemmas, then fill

# M238 notes

Target: `lean-pressure/QS/Proofs/PreferredHelicity.lean`, `QS.PreferredHelicity.proof`.

## Plan (route)

For one leaf S = S_t and one primitive representation (X, M, N, b):

1. Arguments on the plane: W_e∘X and Z_{e,d}∘X are nonzero continuous doubly periodic maps ℝ² → ℝ²;
   lift through `Complex.exp` (covering on {0}ᶜ, ℝ² simply connected) to continuous arguments A with
   A(u + 2π(a,b)) = A(u) + 2π(a k1 + b k2). The windings of the coordinate cycles are (k1, k2)
   (uniqueness of windings by connectedness of [0, 2π]).
2. Rotation orbit: lift v ↦ T_v(X 0) through X (X is a covering of S: T² → S is a continuous bijection
   of a compact space onto a Hausdorff one). End point c(2π) = 2π(p, q).
   - |B| invariant, b nonconstant ⇒ Mp = Nq.
   - W_e invariant ⇒ p k1 + q k2 = 0.
   - Z rotates by v ⇒ p n1 + q n2 = 1.
3. Topological input (open lemma): the matrix of windings of (W_e, Z_{e,d}) on the coordinate cycles is
   unimodular and S avoids the rotation line.
4. Integer algebra ⇒ (k1, k2) = ±(M, -N).
5. Existence: re-mark by the integer matrix G = D⁻¹ diag(-1, 1); choose f = ±e by the sign of
   B(o + r d)·(e × d) (B is tangent to the circle and nonzero). The hypotheses are symmetric under e ↦ -e.
