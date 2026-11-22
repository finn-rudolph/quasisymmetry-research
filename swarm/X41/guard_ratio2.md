Last updated 2026-11-22 18:16 by X41 (Codex), structural assistant

# The conditional family on g=2h and global four-core descent

Evidence: exact polynomial certificates with written proofs, unrefereed. This is an analysis of the specialized conditional polynomials. The line g=2h was excluded by an old reconstruction guard; conclusions about all original normalized resonances there require a separate forward-map/equivalence audit.

## 1. Every stage-10 fibre on this line has length eight

For h!=0 put z=1/h^2, A=a2/h^3 and B=a3/h^5. The exact weighted transformations give F_old=h^11*F and G_old=h^14*G. Write

    F=a*B^2+b*B+c,  G=e*B^2+f*B+l,
    a=-36864,
    U=a*f-e*b, V=a*l-e*c.

The exact relations are

    a*G-e*F=U*B+V,
    R=Res_B(F,G)=(a*V^2-b*U*V+c*U^2)/a.

R has degree eight in A, coefficient content one, and leading coefficient

    902859135297100185600*z.

It therefore has degree eight at every z!=0. The source polynomials, resultant and all identities are stored in `runs/guard_ratio2.json.gz`.

**Theorem.** The conditional F/G algebra on g=2h,h!=0 is finite locally free of rank eight over Q[h,h^-1]. There are no further finite-h degree-drop exceptions on this line.

**Proof.** Work first over Q[z,z^-1]. The identity

    a*R=(U^2+e*L)*F-a*L*G,
    L=a*U*B-a*V+b*U,

puts R in (F,G). Its leading coefficient is a unit, so A is integral of degree at most eight. The coefficient a is a nonzero rational constant, so F/a is monic of degree two in B. Thus the quotient is finite over the parameter base.

For any characteristic-zero geometric parameter z!=0, the algebra k[A,B]/(F) is free of rank two over the PID k[A]. Multiplication by G has determinant R/a^2, up to the harmless fixed-degree resultant convention, which differs only by a nonzero rational unit. Its cokernel is k[A,B]/(F,G). The determinant is nonzero of degree eight; Smith normal form over k[A] shows that this cokernel has k-dimension exactly eight. This remains true when the B degree of G drops, because the leading B coefficient of F is a constant unit.

The finite module has generic rank eight and every fibre dimension eight. The Nakayama/torsion-free-kernel argument used in `parameter_structure.md` makes it locally free of rank eight. Pull back by z=h^-2 and apply the invertible weighted coordinate change. This proves the assertion over Q[h,h^-1]. QED.

## 2. The conditional stage-11 fibre set is empty

Let H1,H2 be the weighted D[0,0,7],D[6,0,1] residuals. Clearing the denominators in H_i(A,-V/U) gives N_i and exact polynomial identities

    U^di*H_i-N_i=(U*B+V)*T_i,

with di the actual B degree. No inversion of U is used. Every solution of F=G=H1=H2=0 therefore satisfies R=N1=N2=0. Form

    M_i(z)=Res_A(R,N_i).

Their degrees are 140 and 111. Let Q14 be the monic degree-fourteen factor stored in `norm_gcd_factors`. Exactly,

    gcd(M1,M2)=z*Q14^4,
    Res_A(U,V)=nonzero rational scalar * Q14.

The first assertion has an explicit rational Bezout certificate in `runs/gamma_ratio2_normbezout.json.gz`. Its two multiplier degrees are 53 and 82. Since z!=0, every possible solution has Q14(z)=0. The graph factor is retained rather than discarded.

Over the finite coefficient algebra K=Q[z]/(Q14), exact Euclidean certificates give an explicit A0 in K and

    gcd(U,V)=A-A0,
    gcd(R,N1,N2)=(A-A0)^2.

The second identity is computed after normalizing the unit leading coefficient of R and taking polynomial remainders; all normalization and remainder data are stored. Every coefficient inverse has a Bezout witness against Q14, so no component of the coefficient algebra is omitted and irreducibility of Q14 is not assumed.

At A=A0, the relation aG-eF=UB+V shows that F=0 also forces G=0. The final certificate gives

    w0(B)*F(A0,B)+w1(B)*H1(A0,B)+w2(B)*H2(A0,B)=1.

Thus there is no vertical-fibre solution. More strongly, (A-A0)^2 belongs to the full four-core ideal, while the last identity makes 1 belong to that ideal modulo A-A0. The explicit nilpotent identity in `gamma_minus6.md` Section 2 then proves that the four-core ideal itself is the unit ideal over K[A,B]. This covers every Q14 root.

**Conclusion.** The specialized conditional stage-11 family has no point on g=2h,h!=0. This includes the entire graph-degenerate stratum. The result is not a conclusion about any additional original-J component outside this conditional polynomial family.

The ratio-two scripts are `guard_ratio2.py`, `gamma_minus6_normbezout.py --ratio2` and `gamma_minus6_exception.py --ratio2`. The finite-algebra certificate is `runs/gamma_ratio2_exception.json.gz`, about 1.60 MB; its run took about 19 seconds and 58 MB. The norm Bezout certificate is about 1.31 MB and took about two seconds. All runs finished and no file exceeds 2 MB.

## 3. The four-core ideal equality on the whole g!=0 plane

The two exceptional-line classifications complete a broader descent argument for the CONDITIONAL polynomials. Let

    R0=Q[h,g,1/g],
    A0=R0[X,Y]/(F,G).

The rank-nine finite-flat theorem of `parameter_structure.md` applies whenever g*(6h+g)*(2h-g)!=0; it already includes h=0. The omitted lines with g!=0 are exactly g=-6h and g=2h, where h is necessarily nonzero. Their fibres have finite lengths eight/seven and eight, respectively, by `guard_minus6.md` and Section 1 above. Thus EVERY geometric fibre of Spec(A0) -> Spec(R0) is finite.

As in `guard_minus6.md` Section 5, F,G are a regular sequence: they are generically coprime, and the constant nonzero X^2*Y coefficient of F precludes a common parameter-only factor. The quotient A0 is therefore a pure-dimensional two-dimensional complete intersection with no embedded associated primes.

Let q be ANY nonzero element of the parameter ring R0. Its vanishing set in the two-dimensional base has dimension at most one. Since every fibre of A0 is zero-dimensional, Spec(A0/(q)) also has dimension at most one. No dimension-two associated component of A0 can lie in q=0. Hence q is a nonzerodivisor on A0. This proves that A0 is torsion-free as an R0-module; global finiteness is neither asserted nor needed.

The checked graph identities show that every residual other than F,G,H1,H2 has zero class after inverting the old parameter guards, 6h+g, and the graph resultant. These are nonzero elements of R0. Torsion-freeness therefore descends all those zero classes to A0 itself. Consequently,

    I_all=(F,G,H_D[0,0,7],H_D[6,0,1])

holds in Q[h,g,1/g,X,Y], with no h, ratio-line, 6h+g or E41 exclusions. This is an equality of the conditional polynomial ideals. Extending the actual original-J forward maps, and proving necessity of the low-normal formulas in the full incidence, remain separate issues.

Subsequent original-map audit: these H1,H2 are the legacy reduced residuals. The directly reconstructed original-J remainders satisfy [H_old]=(h^2/960)*[H_new] in the F/G quotient. Thus the legacy ideal equality remains correct but has a spurious component at h=0; it must not be interpreted as an original-J equivalence there. `guard_hzero.md` proves emptiness for the NEW original-forward remainders at h=0, including every graph-degenerate fibre. On the present g=2h,h!=0 line the h^2 factor is a unit, so the emptiness conclusion is unaffected.
