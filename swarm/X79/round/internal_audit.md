# Internal cross-check of the finite-type and ray arguments

Scope is type/two_step.md, type/bound.md and type/round_ray.md. This is an
internal check in X79. The checks below supplement the exact axis
Cartesian computation round/two_step.py.

For (7), the s³ coefficient in −Δh_(m+2) is
−Δ[k·(DU)k−2k·L P]/3. The term with P is (4/3)(k·∇)(M:L).
It cancels −div[S((2/3)Lk)P]. The remaining product S(LP−E k/2)k
has divergence zero: div(LP−Ek/2)=0 and k·Δ(LP−Ek/2)=0, both
by (5) and harmonicity. The t₂ term is div(2L c)=0. This leaves
−(k·∇)(k·ΔU)/3, as stated. For (10), taking U=ℓζ^m makes
D(Ek)=2m(m−1)κ ℓ⊗ℓ ζ^(m−2); its contraction with (3M+Mᵀ)/2
is twice the subtracted ((k·∇)E):M. For the ridge e₂x^m,
the three contractions divided by m(m−1)x^(m−2) are
κ(3M₂₁+M₁₂)/2, −κ(M₂₁+M₁₂), and −κ M₂₁−c₂. Their sum is
−Γ/2. These computations give the real ranks at m=2,3 used
in type/bound.md: the s² row has a nonzero real image at m=2;
at m=3 the s³ row on H has rank one and the s² row on the harmonic
U subspace gives both linear target coordinates.

In the bound, all equalities of the W spaces used for prolongation
are on an open constant-rank stratum. Nested subbundles of equal rank
coincide there. For a polynomial representing an n-jet, the derivatives
of its moving (n−1)-jet equation rows vanish at the base point.
Consequently the differentiated annihilating sections of W_(n−1)
give invariance of W_n under the reconstructed connection. The same
reasoning applied to the reconstructed 6-jet relations yields curvature
zero on W_n for n≥7. The tautological derivative entries in the connection
make parallel sections holonomic. The initial 14-dimensional bound and
the six Killing directions leave at most eight strict decreases, so n=14
suffices, corresponding to X18 stage 15.

For the ray proof, the φ-free constant and linear coefficients in the
longitudinal variable s have independent absorbers ΔH₂ and k·ΔU₁. An
H₁ correction by a harmonic polynomial cannot change the s² or s³
coefficients because its possible contribution contains ∇ΔH₁. At
conformal M, for H=ζ^m one has ℓ·M X = λ ζ for a constant λ, so
Pᵀ L P is harmonic, checking the Laplacian cancellation in (12).
In the original unflipped cylindrical frame at the axis, derivatives in
the longitudinal Cartesian direction of the two ratios B_trans/B_s
along s=0 are −(1+r²)/R and −r t/R. Their transverse gradients at
the critical point are (1/R²,0) and (0,0), so (12) indeed becomes
−kᵀLk there. This gives the claimed two harmonic unit pivots independent
of the real ridge unit. In the Schur step, shear-free M at every nearby
point makes (12) harmonic even when N varies. Its complementary
components therefore have at least the order of the shear, rather than
merely being O(t). Together with the rank-two leading s³ block this
gives both orders 2j. This is the second-prolongation obstruction with
fixed lower jet, as stated in type/round_ray.md.
