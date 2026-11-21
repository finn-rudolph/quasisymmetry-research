Last updated 2026-11-21 09:09 by X38 (Codex)

# Boundary geometry and fixed-support certificate lemmas

Evidence: complete written proofs below, **unrefereed**. The displayed algebraic identities are exact.
These statements do not decide (AX)(i), identify its exceptional locus, or prove that a boundary change causes a
certificate pole. Boundary-family formulas are from `swarm/M46/theorem.md`, Section 3, and `families.py`.

## 1. The factor g + 4h changes a boundary projection

Let k be algebraically closed of characteristic different from 2 and 3, and fix h,g with hg(g+16h) != 0.
The following rational curve is M46's C2 in the chart nr2 = 1:

    S1 = 4/h - 4(g+8h)t^2/(gh),
    I2 = -2/h + 2(g+16h)t^2/(gh),
    N3 = 4(1-3t^2+2t^3)/(3h^2),
    S2 = -8(t-1)^2((3g+16h)t^2-2gt-g)/(gh^3).

**Lemma 1.** This curve satisfies

    S2 = 24(g+4h)N3/(gh) - 2(3g+16h)(g I2-32)^2/[hg(g+16h)^2].       (1)

The projection forgetting N3 is birational onto its image if g+4h != 0, and has degree two if g=-4h.

*Proof.* Put v=t^2. The formula for I2 gives g I2-32=2(g+16h)(v-1)/h. Substitution into the right
side of (1) and collection of powers of t gives

    [8g-(48g+128h)t^2+64(g+4h)t^3-8(3g+16h)t^4]/(gh^3),

which is the expansion of S2. The projected coordinate I2 determines t^2. If g+4h != 0, (1) also
determines N3 and therefore t^3=(3h^2 N3-4+12t^2)/8. On t != 0 their ratio recovers t, proving
birationality. If g=-4h the projected coordinates are instead

    S1 = 4(1+t^2)/h,   I2 = -2(1+3t^2)/h,   S2 = 8(t^2-1)^2/h^3.

Their function field is exactly k(t^2). The full curve has function field k(t), since N3 still recovers
t^3. The separable extension k(t)/k(t^2) has degree two in characteristic different from 2. QED.

This is a projection degeneracy, not a disappearance of C2 and not a proof of any finite stage-10 jet.
Its occurrence at the shared certificate factor 4h+g is a structural observation; causation is heuristic.

## 2. The factor g - 2h changes boundary incidence

Let char(k) differ from 2 and 3, set q=g-2h, and assume s != 0. M46's C4 has chart coordinates

    (S1,S2,N3,I2) = (-8(5q+8s)/q^2, 64(15q+32s)/q^4,
                     16/(3q^2), 4(9q+16s)/q^2),                 q != 0.

**Lemma 2.** For weights B=(2,4,1,3,2) on (s1,s2,nr2,nr3,ni2), C4 admits the cone representative

    X(q,s) = (-40q-64s, 960q+2048s, q, 16q/3, 36q+64s).

At q=0 this extends to a nonzero point on C1={nr2=nr3=0, s1=-ni2}.

*Proof.* Apply the weighted scaling lambda=q to the representative (S1,S2,1,N3,I2).
Multiplication by (q^2,q^4,q,q^3,q^2) gives X(q,s) exactly. Its value at q=0 is
(-64s,2048s,0,0,64s), which is nonzero and satisfies the displayed equations of C1. Each polynomial
boundary identity valid on q != 0 remains an identity after substituting X and hence holds at q=0.
This last assertion is polynomial specialization; it is also valid over finite fields after reduction
of the cleared identities wherever their constant denominators are invertible. QED.

C4 exits the nr2 chart at g=2h and meets C1 in the weighted projective boundary. This does not show
that affine solutions of the full stage-10 system escape there.

## 3. Guarded monomial rescaling preserves non-guard poles

Let R=k[p_1,...,p_d,G^-1], where G is the guard product, and K=Frac(R). Let F_i(p,x) be polynomials
in x over R. Fix finite cofactor supports S_i; their coefficient matrix A has column (i,e), e in S_i,
and row alpha, the coefficient of x^alpha in x^e F_i. Include the constant row and write e0 for its
unit vector. Assume a selected square subsystem gives a rational solution u of A u=e0, with all
non-selected columns set to zero and all rows satisfied. Let D be the least common denominator of
the entries of u, up to a nonzero constant and the chosen polynomial-ring normalization.

Choose guard-supported units m_j,q_i in R, and set F'_i(p,y)=F_i(p,m y)/q_i. Use the identical
cofactor supports and square pivot indices for A', with corresponding solution u' and denominator D'.

**Lemma 3.** For every irreducible f in k[p] not dividing G, v_f(D')=v_f(D). At any specialization
where the scaling units are defined and nonzero, diagonal scaling also preserves the ordered rank
profiles used to select pivots. Thus identical ordered RREF selection selects identical pivot indices.

*Proof.* Put m^alpha=product_j m_j^alpha_j. Direct coefficient comparison gives

    A'_[alpha,(i,e)] = m^alpha A_[alpha,(i,e)]/(q_i m^e),
    A' = Rdiag A Cdiag,   Rdiag_[alpha,alpha]=m^alpha,
    Cdiag_[(i,e),(i,e)]=1/(q_i m^e).

Both diagonals are invertible over R and Rdiag e0=e0. Hence the corresponding rational solution
is u'_(i,e)=q_i m^e u_(i,e), including the zero non-pivot entries. Since these multiplying factors
have f-valuation zero, every entry retains its f-valuation, so

    v_f(D') = max(0,-min_(i,e) v_f(u'_(i,e))) = v_f(D).

At a good specialized point, every submatrix has its rank unchanged by the two diagonal factors.
The ranks of all ordered prefixes, and therefore the pivot indices determined by those ranks, are
unchanged. This applies to both the column selection and the transposed row selection. QED.

Consequently the guard-stripped denominators coincide on the same parameter line under such a
rescaling. This lemma excludes changed supports, added equations, and changes of parameter coordinates.
It does not assert that every support-learning algorithm returns the same support after rescaling.

## 4. The support ideal and a specialization caveat

For a fixed matrix A over R=k[p,G^-1], define

    J_S = {D in R : D e0 is in im(A)} = Ann_R([e0] in coker(A)).

This is an ideal: im(A) is an R-submodule, so sums and R-multiples retain the stated property.
Each cleared certificate denominator belongs to J_S. Two chosen denominators need not generate J_S;
their common factors need not be intrinsic to the unrestricted polynomial ideal. Lemma 3's diagonal
relation also gives J'_S=J_S over R, since Rdiag fixes e0.

At a parameter point p, if rank([A(p)|e0])>rank(A(p)), then every D in J_S vanishes at p: otherwise
specializing A u=D e0 and dividing by D(p) would give the forbidden fibre solution. The converse fails.

**Example.** Over k[t] take A=[[t,1],[0,t]] and e0=(1,0)^T. At t=0 a fibre solution is (0,1)^T.
Over k[t]_(t), however, the second equation forces u2=0, and the first forces u1=1/t, which is not
regular. More generally A u=D e0 forces D=t u1, so J_S=(t). Fibre consistency alone does not
remove a local support obstruction when the matrix rank drops.

If instead rank(A(p)) equals the generic rank r, and the generic equation A u=e0 is consistent, a
regular local solution does exist. Choose an r by r minor nonzero at p and solve on those columns.
Its inverse is regular near p. The remaining equations hold over the fraction field by generic
consistency and the rank r assumption; consequently their regular residuals are zero. This proves
the assertion and explains the extra rank hypothesis needed for the fibre test.

## 5. A fixed affine line does not certify finiteness

The tested line in h=3 has (g,s)=(-7+2t,2+11t), hence ell=11g-2s+81=0. Over an algebraically closed
field of characteristic different from 2, the irreducible curve ell=1 is disjoint from this line;
its open part gs != 0 is still a nonempty curve. Thus absence of solutions on the tested line does
not imply that a possible exceptional set elsewhere in the plane is finite.

Likewise two bivariate polynomials may share the factor ell-1 while their line restrictions are
coprime: take D1=ell-1 and D2=(ell-1)g. On ell=0 their restrictions are -1 and -g, with gcd 1.
Therefore a small denominator gcd on this single line cannot establish the complete common-curve
locus in the plane. An explicit bivariate computation or additional justified geometric hypotheses
are required. QED.
