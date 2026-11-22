Last updated 2026-11-22 18:16 by X41 (Codex), structural assistant

# The h=0 line: a spurious legacy component and the original forward equations

Evidence: exact polynomial identities and certificates, with a written proof awaiting independent arithmetic replay. The distinction between the legacy reduced core and the directly reconstructed original-J core is essential on this line.

## 1. Stage ten remains a degree-nine finite-flat family

For h=0,g!=0 set

    z=1/g^2, A=a2/g^3, B=a3/g^5.

The original weighted identities are F_old=g^11*F and G_old=g^14*G. The B^2 coefficient of F is the nonzero constant -4608. The quadratic resultant R=Res_B(F,G) has degree nine in A and constant leading coefficient -82078103208827289600. Thus every z!=0 fibre has length nine. This also follows directly from the earlier rank-nine finite-flat theorem, whose guard g*(6h+g)*(2h-g) is nonzero at h=0,g!=0; that theorem never required h!=0.

All degree-nine stage-10 sheets therefore exist in this explicitly constructed F/G family on the whole punctured h=0 line. The issue is whether they survive the ORIGINAL stage-11 equations.

## 2. Why the legacy core falsely retains all nine sheets

Let H1_old,H2_old denote the conditional residuals from `candidate_presentation.json`. Exact specialization gives

    H1_old|_(h=0)=g^2*(16*a2-9*g)*F|_(h=0),
    H2_old|_(h=0)=-g^2*(16*a2-9*g)*F|_(h=0).

The corresponding weighted identities are H1bar=z*(16A-9z)*Fbar and H2bar=-H1bar. They are checked by `hzero_gcd.py` and stored in `runs/hzero_gcd.json.gz`. Consequently both old graph norms vanish identically, and the entire nine-sheet family is a component of the LEGACY conditional core at h=0.

This does not give an original-J resonance. The moving-family assistant's exact comparison in `runs/candidate_compare.json` supplies, for both residual labels,

    g^2*H_old=A_F*F+A_G*G+(h^2*g^2/960)*H_new.

Here H_new is obtained directly from the regular original-J forward maps and is stored in `runs/candidate_forward_reduce.json`. Thus in the F/G quotient on g!=0,

    [H_old]=(h^2/960)*[H_new].

The old core has acquired an h^2 factor in this quotient. At h=0 its equations disappear while the new original-forward equations do not. Torsion-freeness of the ambient F/G algebra cannot remove a factor from an imposed equation: the quotient by that equation can have h-torsion. This is the failure mode cautioned about in `conditional_hensel.md` Section 2.

The old and new cores are equivalent when h!=0. The hidden factor therefore does not affect the g=-6h and g=2h line analyses, where g!=0 forces h!=0, or the positive-37 Hensel point, where h is a unit. It is decisive at h=0.

## 3. Exact emptiness for the original-forward family at h=0

Use ONLY the two new remainders from `candidate_forward_reduce.json`. They have weight sixteen, so

    H_new|_(h=0)=g^16*Hbar_new(A,B,z).

The original forward-row identities show that on F=G=0 and g!=0, vanishing of all original rows is equivalent to vanishing of these two remainders: exactly two original rows have nonzero remainders, and their multipliers are units depending only on g. The regular map's auxiliary b8 parameter does not occur in those rows. This argument therefore tests the original equations on the regular-map F/G family, including the available b8 freedom.

Write F=aB^2+bB+c and G=eB^2+fB+l, and put

    U=a*f-e*b, V=a*l-e*c,
    a*G-e*F=U*B+V.

Both Hbar_new have B degree three. Clearing their graph substitutions gives N_i and exact identities U^3*H_i-N_i=(UB+V)*T_i. As usual this is a polynomial identity even when U=0. Any solution must satisfy R=N1=N2=0. Their exact norms

    M_i(z)=Res_A(R,N_i)

have degree 146, and

    gcd(M1,M2)=z*Q15(z)^6,

where Q15 is exactly the monic degree-fifteen graph factor of Res_A(U,V). A separate explicit rational Bezout certificate proves this gcd identity. Since z!=0, all possible survivors lie on Q15=0. The norms and clearing identities are stored in `runs/guard_hzero_original.json.gz`; they use the NEW remainders, not the old ones.

Every graph-degenerate parameter is then treated over K=Q[z]/(Q15), without assuming Q15 irreducible. Coefficient divisions carry explicit Bezout inverses against Q15. Exact Euclidean certificates give

    gcd(U,V)=A-A0,
    gcd(R,N1,N2)=(A-A0)^2

for a stored A0 in K. Substituting A=A0 into the uneliminated equations gives the exact unit identity

    w0(B)*F(A0,B)+w1(B)*H1_new(A0,B)
      +w2(B)*H2_new(A0,B)=1.

As in `gamma_minus6.md`, the square (A-A0)^2 in the full ideal and this unit identity modulo A-A0 imply that the full four-core ideal over K[A,B] is the unit ideal. This covers all fifteen exceptional z values, including their vertical B fibres.

**Theorem.** No point of the regular-map F/G family with h=0,g!=0 satisfies all original stage-11 forward equations, for any value of the map's auxiliary b8 parameter. The apparent legacy h=0 component is not an original resonance family.

This is a theorem about the specified regular-map family. It does not prove that every normalized original-J kernel on h=0 is captured by those maps. In particular, it is not a replacement for full low-formula necessity or for analysis of other normal directions on the h=0 guard.

## 4. Evidence and artifact handling

Reproduction uses `guard_ratio2.py --hzero --original`, `gamma_minus6_normbezout.py --hzero-original` and `gamma_minus6_exception.py --hzero-original`. The norm calculation took about 0.6 seconds and 38 MB; its explicit norm Bezout replay took about 0.9 seconds and 44 MB.

The finite-algebra calculation completed in about 51 seconds below 64 MB. Its first save attempt exceeded the 2 MB per-file limit; this was an artifact-size failure after all identities had passed, not a mathematical failure. The diagnostic is retained in `runs/gamma_hzero_original_exception_artifact_limit.txt`. A replay completed in about 54 seconds below 81 MB and saved bounded shards.

`runs/gamma_hzero_original_exception.json.gz` is the manifest. Decompress its four listed `..._partNNN.txt.gz` files in order, concatenate their bytes, check the manifest SHA256, and parse the resulting JSON. It contains all finite-algebra Bezout identities and all coefficient-unit inverses. `runs/gamma_hzero_original_normbezout.json.gz` is a separate 770 KB norm certificate. Every individual artifact is below 2 MB, and all runs finished.
