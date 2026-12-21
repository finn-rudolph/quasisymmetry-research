# A local verifier of the lower inputs of 19π

This is a supplement to [NL1b §8](NL1b.md#reducing-93-physical-inputs-to-17-base-fields).
It uses the same $k,b$ powers, including signed odd powers in $N,L$, and
the same chart extended to 35 constant coordinates. Its purpose is to
supply the fields of [BaseCheck](FifthBase.lean). Neither the fifth
displacement nor a profile pivot is needed here.

## Verify the increments in their order of use

For a fixed $l$ put
$[P]_m=\sum_{i=0}^m [u^{m-i}v^i]P(l)\,z^i$, an ordinary polynomial.
The table certificate for that part supplies
$\sum z^i k(l)^p b(l)^e f(y)$ in signed $k$ powers with $e=0,1$.
Equality is asserted at every $l$ of the arc, so coefficient derivatives
of a certified part can be used there.

Start with $N_1=k^{-1}, L_1=k^{-1}b+kz,T_1=0$. These are exactly the
leading parts from the tilt law. At $m=2,3,4$ let $X$ be the cumulative
shape through $m-1$. Write $T_m,N_m,L_m$ for the three proposed top parts.
Use the actual partial updates
$Y=(X.N,X.L,(\mathrm{pre}\ d\ m).T)$ and
$Z=((\mathrm{pre}\ d\ m).N,X.L,(\mathrm{pre}\ d\ m).T)$.
All three lower components have zero part at $m$. Check the following
in order.

| Equation | Consequence |
|---|---|
| $[\operatorname{euler}(X)]_m+mT_m=0$ | The proposed $T_m$ is the part of $Y.T$. |
| $[\operatorname{longResidual}(Y)]_m-2kN_m=0$ | The proposed $N_m$ is the part of $Z.N$. |
| $[\operatorname{jacResidual}(Z)]_{m-1}+k^{-1}\partial_zL_m=0$ | The proposed $L_m$ is the binormal part after trying its own constant coefficient. |
| $[z^1][\partial_uP_v(B)-\partial_vP_u(B)]_{m-1}=0$ | The trial coefficient is exactly the solved coefficient in 19. |

In the last line $B$ is the pre-free triple plus $[z^0]L_m$ in the
$u^m$ slot of the binormal. The first two implications are direct from
the definition of beforeFree. For the third, disk integration in $v$
has zero constant term in $z$ and the derivative of its degree-$m$
part is its integrand's degree-$(m-1)$ part. Equality of derivatives
and of the constant coefficient gives equality of the polynomials.
This uses the factor $1/(i+1)$ in the definition of integralV. For
the last implication, division by $m+1$ converts the displayed zero
to column 1. Apply DiskRows.var_pivot using $k>0$ and $n\ne0$.
This also explains why checking only a single curl column at each
of these stages suffices.

[The generic implications](FifthStep.lean) only refer to the current
stage. [FifthStart](FifthStart.lean) supplies the central parts. The
generated Jet structures hold the certified lower values, their two disk
derivatives and their two velocities. The stayAt lemmas transport them
to a triple agreeing through $m-1$ using Close, frame_close, vel_close,
du_close and dv_close. No fresh differentiation of the partial solve
is needed for those lower parts. The top velocities are obtained by
the rules in [FifthVelocity](FifthVelocity.lean) only after the actual
input parts have been established.

There are two details about the products that help keep them small.

1. For the longitudinal solve the two top tangent velocities on $Y$
   omit $-kN_m$. Call them shortF and shortW. The generator reconstructs
   these as full tangent velocities plus $kN_m$ but verifies the two
   formulas using the empty top normal list. That check uses no claim
   about the unproved normal component.
2. In the determinant for $Z$ the degree-$m$ binormal is zero. Its
   derivatives enter only in the extra $k^{-1}\partial_zL_m$ being
   tested. No derivative in arclength of the proposed constant binormal
   is needed until $B$ has been constructed with that very constant.

[emit_lower.py](emit_lower.py) generates the actual ordered products
and the proofs connecting them to the four equations, including the
changes of triple. In the determinant one sums over $i,j\ge1$ and
$r\ge0$ with $i+j+r=m+1$. The first two parts are the disk derivatives
of displacements of degrees $i,j$ and the third is $F_r$. For the curl,
$i+j=m+1$ gives the two derivative parts of $W_i,V_j$ with their skew
signs. The source contribution is $[R(Sβ)]_{m-1}-(m+1)[SJ_*]_{m-1}$.
These are the conventions of NL1b §6.

## Verify a zero expression

[FifthNull](FifthNull.lean) checks a list of signed products at a specified
disk index, or the whole polynomial when given a bound on that index.
For these equations all raw powers are even. A common shift of $-24$
is a computational choice. For every term the checker verifies the shift
inequality, parity and $0\le e\le3$ before using the $b^2$ relation.
It groups contributions by the resulting index and bit. Every nonempty
group is tested with the integer checker from NL1b §8. Empty groups are
zero by the coefficient formula. For a full equality the check also
tests the degree bound before it loops over all disk indices.

For the denominator witness at a term with signed multiplier $c$ and
factor denominators $d_i$ it proposes
$c\lfloor D/\prod_i d_i\rfloor$. The kernel checks the exact
cross-multiplication identity and $\prod_i d_i\ne0$. All computations
permit the two unit relations for $A,\omega$ and their inverses. The
choice of a comfortably large common $D$ affects checking performance
but introduces no field assumption.

## Supply the twenty scalar parts

At each $m=2,3,4,5$ use
$[qSβ]_m,[SG_*]_m,[S]_{m-1},[R(Sβ)]_{m-1},[SJ_*]_{m-1}$.
The degree-five entries are exactly the five source fields of BaseCheck.
These parts can be verified without a conic table of vector entries.

[FifthSourceJet](FifthSourceJet.lean) uses six homogeneous parts, degrees
0 through 5, with a proof of equality to the actual scalar polynomial
on the arc. Check each scalar sum, difference or product by subtracting
its proposed table and using the preceding zero check. Multiplication
uses the convolution of homogeneous parts. Rotation uses the polynomial
operator from [FifthDisk](FifthDisk.lean). The angular means take the
specified coefficient and return it at degree zero. Truncation and
degree extraction simply mask the lists. In combined the last summand
is a multiple of $q^3$ of order at least 6. The high-order lemma
therefore allows it to be omitted. The mean of degree four used in
particular is retained.

The constant slots after the 22 statement variables are the six
strengths of degree five in increasing $v$ order, $I_6,j_4$, pp4 and
the four quartic amplitudes. [FifthAngles](FifthAngles.lean) fixes them
on the entire arc. It uses $Z=\xi+iη$ with $\xi=k^2-A$, $η=-b$.
At type 1 the degree-2 harmonic uses $Z$ and the two quartics use
$Z,Z^2$. At type 2 the degree-3 first harmonic uses $Z$ and the two
quartics use $Z^2,Z^4$. Absent inputs are zero on the arc.
The only strength set to zero is $b_{03}$, by CompatibleOn.

[emit_source.py](emit_source.py) follows PressureSources through
the reciprocal square, the profiles, the centered particular solution,
the transported harmonics and the twenty desired parts. It constructs
small intermediate tables and a proof applying the corresponding
compositional rule at each step. A separate final comparison permits
the physical inputs to use a different monomial order or shared aliases.
