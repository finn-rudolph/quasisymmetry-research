Last updated 2026-11-22 22:33 by X41 (Codex)

# A certified degree bound for the remaining-chart parameter resultant

Evidence: exact rational computation and the proof below; independent replay
is pending. This is a polynomial identity certificate, not an inference from
sampling the geometry.

Let d0,d1 be the first two primitive B-free determinants in
`runs/scaled_offset_bmodule_support.json.gz`, after division by the common
factor recorded there. Their degrees in A are13 and14. Form the27-by27
Sylvester matrix S(r,z) from their A coefficients, and let R=det(S).
The saved assignment dual vectors u,v satisfy

    deg_z S[i,j] <= u[i]+v[j],    sum(u)+sum(v)=380.

These inequalities are checked term by term on the exact source polynomials.
Let N[i,j](r) be the coefficient of z^(u[i]+v[j]) in S[i,j]. Multilinearity
of the determinant shows that [z^380]R=det(N). Indeed, a determinant term
can reach total degree380 only by selecting precisely these leading entries;
all other choices have smaller degree. This remains valid if some dual
entries are negative: an impossible negative polynomial exponent contributes
zero, and the inequalities still bound every determinant term.

The row-degree bounds for N sum to81. Thus det(N), as a polynomial in r,
has degree at most81. `bfree_leading_identity.py` evaluates all27-by27
rational determinants at the82 distinct integers r=0,...,81 and checks each
is exactly zero. A polynomial of degree at most81 with82 distinct roots is
identically zero. Consequently deg_z R<=379.

The independently retained exact resultant pencil at r=6 has degree379;
the newly retained r=5 pencil has the same degree. Hence379 is the exact
global z degree, and the leading coefficient of R does not vanish at either
specialization. The full matrix, dual vectors, row-degree bounds, exact
zero evaluations and source SHA256 hashes are retained in
`runs/bfree_leading_identity.json.gz`; the run took1.414s and44MB.

This is the degree-preservation hypothesis needed by the K65 argument. If a
global common factor of several necessary parameter polynomials had positive
z degree, divisibility of R forces its z degree to survive at r=5, since R's
degree survives. Thus a constant gcd of all their r=5 pencils excludes such
a factor. Any remaining common factor depends only on r and divides their
z=1 gcd. The complementary module pencils and their geometric consequence
are documented separately by the moving-family proof; this file certifies
only the required global degree bound.
