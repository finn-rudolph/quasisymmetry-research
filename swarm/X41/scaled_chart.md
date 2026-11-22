Last updated 2026-11-22 16:58 by X41 (Codex)

# Exact weighted sign quotient on h != 0

Evidence: exact termwise identities checked by programs, with the algebraic proof below; unrefereed. The unconditional statement is relative to the exact affine reduction in parameter_structure.md. No low-normal candidate equation is imposed in this statement.

## 1. The unconditional chart

Let

    D=h*g*(g+8h)*(g+16h)*(g-2h)*(g-8h),
    delta(r)=r*(r+8)*(r+16)*(r-2)*(r-8).

For the normalized first-order system v_s0=1, use the five retained variables v_s1,v_nr2,v_nr3,a2,a3 of affine10/11. On D!=0 set

    r=g/h,          z=1/h^2,
    S=v_s1/h^2,    R2=v_nr2/h,    R3=v_nr3/h^3,
    A=a2/h^3,      B=a3/h^5.

The new guard is exactly z*delta(r)!=0. No E41 or 6h+g factor is introduced.

Assign weights

    wt(h)=wt(g)=1,
    wt(v_s1)=2, wt(v_nr2)=1, wt(v_nr3)=3,
    wt(a2)=3, wt(a3)=5.

For every nonzero affine row f, let W be its maximum monomial weight. The computation checks that every monomial weight has the same parity as W. A term

    c*h^i*g^j*v_s1^p*v_nr2^q*v_nr3^s*a2^k*a3^l

therefore becomes

    c*S^p*R2^q*R3^s*A^k*B^l*r^j*z^n,
    n=(W-i-j-2p-q-3s-3k-5l)/2 >= 0.

This defines a polynomial f_scaled and gives the exact identity

    f=h^W*f_scaled(S,R2,R3,A,B,r,z).

The script verifies every identity by the inverse exponent map, reconstructing the original polynomial with exact rational coefficients. It also transforms every recorded affine guard: each is homogeneous in h,g and, after removing a unit power of h, has no factors outside delta(r).

## 2. Scheme equivalence after a finite etale double cover

Work in characteristic zero. Put

    R=Q[S,R2,R3,A,B,r,z,(z*delta(r))^(-1)]

and

    R'=R[H]/(H^2-1/z).

Because z is invertible, R' is free of rank two over R, with basis 1,H. The element H is invertible and 2H is invertible, so this extension is finite etale and faithfully flat.

There is an isomorphism from R' to the original localized polynomial ring in h,g,v_s1,v_nr2,v_nr3,a2,a3 with D inverted, given by the chart in Section 1 and H=h. Its inverse is

    h=H, g=rH, v_s1=S*H^2, v_nr2=R2*H,
    v_nr3=R3*H^3, a2=A*H^3, a3=B*H^5.

Also D=H^6*delta(r). Thus the guards correspond exactly. Since each equation is multiplied by the unit H^W, the original affine ideal equals the base change of the scaled ideal. This is a scheme-level statement; nilpotents and multiplicities are preserved under the stated faithfully flat base change.

The involution H -> -H fixes S,R2,R3,A,B,r,z. In original coordinates it sends

    (h,g,v_s1,v_nr2,v_nr3,a2,a3)
      -> (-h,-g,v_s1,-v_nr2,-v_nr3,-a2,-a3).

The scaled equations are therefore the exact quotient by this sign involution on the chart. Over an algebraically closed field, every scaled solution has two lifts, obtained by choosing either square root of 1/z.

For the parameter projection, a scaled point (r,z) with z*delta(r)!=0 corresponds to the two parameter pairs

    h=+/-1/sqrt(z),   g=r*h.

Thus finiteness of the normalized resonance projection on this chart is equivalent to finiteness of its scaled projection. This statement does not replace projection by closure or claim that elimination has already been carried out.

Over R, a real lift exists precisely when z>0. The elliptic boundary inequality becomes

    g*(g-4h)=r*(r-4)/z>0,

so for real lifts it is equivalent to r*(r-4)>0.

## 3. Exact artifacts and sizes

The script is scaled_affine.py. It writes new files and leaves all registered job drivers unchanged.

| stage | source rows | distinct rows | terms in distinct rows | largest z degree | compressed output |
|---|---:|---:|---:|---:|---:|
| 10 | 21 | 17 | 26510 | 9 | 189386 bytes |
| 11 | 49 | 44 | 155591 | 11 | 1253979 bytes |

Every one of the 85/92 stored guards passed the exact factor-support check. Runs took 0.89s/5.32s and about43/68MiB RSS.

- runs/scaled_affine10.json.gz: SHA256 50eab62f5bf8aeb5c8ff80e1db00a4f8623b4ea3d49bd732e0f6a8ad0a498989.
- runs/scaled_affine11.json.gz: SHA256 49899f562e5a5cb3d22c0538e832bd98d54cc6bd43f2cb3d5130797e1f71663e.
- Corresponding .txt logs record every row's weight range and variable degrees.

Reproduce sequentially, with no solver:

    swarm/sw run X41 swarm/X41/scaled_affine.py --L 10
    swarm/sw run X41 swarm/X41/scaled_affine.py --L 11

## 4. The conditional smaller model

scaled_conditional.py applies the same termwise construction to all thirteen rows of the candidate cubic/quartic family, with weights h=g=1,a2=3,a3=5. Every row has fixed parity, and every inverse exponent identity passes.

The cubic F has weights 3,5,7,9,11 and z degree4; the quartic G has weights4,6,8,10,12,14 and z degree5. The two distinguished stage11 rows have weights6,8,10,12,14,16,18 and z degree6. Thus the transformation alone gives no individual equation linear in z.

runs/scaled_conditional.json is53789 bytes, SHA256 90d818cb962b069110d426fc09f9cc4726a50098b0ec41e6fdc5f6617eb648b3. It remains conditional on the low-normal formulas. The unconditional models of Section3 avoid that hypothesis.

## 5. Possible use, not an accomplished elimination

One may now keep only r as a coefficient parameter and regard z as an additional unknown. An exact identity

    E(r)=sum C_i(r,z,S,R2,R3,A,B,zinv)*f_i

for the guarded stage11 system would confine all normalized resonances on D!=0 to the finitely many ratios E(r)=0. This is a possible K65 one-parameter certificate formulation. Its fibres and all old guard strata would still require analysis.

The transformation does not claim such an identity exists or is computationally inexpensive. It does not treat h=0, the other original guard strata, kernels with v_s0=0, or the full nonlinear stage system. No F4, Groebner basis, or resultant calculation was run for this model.
