Last updated 2026-11-22 18:23 by X41 (Codex), independent assistant

# Why the degree-six Macaulay set remains a container

Evidence: exact auxiliary counterexample, independently checked in Singular,
and the complete argument below; unrefereed. No counterexample within the
actual X41 parameter family is asserted.

The current proof establishes containment of the conditional resonance
projection in the rank-deficiency locus of the degree-six Macaulay matrix.
It does not establish equality. Finite flatness of the F/G algebra of rank
nine, the degrees (3,4,4,4), and the fixed length-two infinity subscheme
are insufficient to supply the missing converse.

## 1. An exact counterexample to that proposed general implication

Over Q[A,B], put

    F=B^2+A^2*B+A^3,
    G=A^4+A*B^2+1,
    H1=G+1+B*F,
    H2=A^2*B^2+B*F.

All four equations have the indicated degrees. The last two both have
B degree three, as do the X41 conditional stage-11 generators. Nevertheless

    H1-G-B*F=1,

so the four equations have no common solution and generate the unit ideal.
This unit identity already uses products of degree at most four.

Form exactly the same Macaulay construction as for X41: all monomial
multiples of each polynomial whose total degree is at most six, and all
monomials occurring in these products as columns. There are 28 rows and
26 supported columns. The exact matrix has rank 24. Thus its full-column-rank
criterion fails despite the explicit low-degree unit identity. In particular,
even the presence of 1 in the truncated row span does not force that span
to contain every supported monomial of degree at most six.

`macaulay_truncation_example.py` stores the two independent rational right
kernel vectors and a nonzero 24-by-24 minor. Singular independently checks
the kernel products, minor determinant and displayed unit identity. The
data and successful transcript are `runs/macaulay_truncation_example.json`
and `runs/macaulay_truncation_example.txt`.

## 2. The F/G algebra still has exactly nine dimensions

Set U=G-A*F. Two exact identities are

    U=1-A^3*B,
    P=A^9+A^5+1=A^6*F+U*(A^3*B+1+A^5).

In the quotient by F,G, P=0 makes A invertible because P(0)=1, and U=0
forces B=A^-3. Conversely, substitution B=A^-3 gives A^6*F=P and G-AF=0.
Thus the quotient is exactly Q[A]/(P), of dimension nine. Extending
coefficients to any parameter ring over Q gives a constant finite free
family of rank nine; flatness does not remove the counterexample.

## 3. The infinity behaviour also matches the proposed hypothesis

Homogenize F to degree three and G,H1,H2 to degree four. F and G have only
one common point at infinity, [A:B:Z]=[0:1:0]. In the chart B=1, write
x=A/B and w=Z/B. Their equations become

    F^h=w+x^2+x^3,
    G^h=x^4+x*w+w^4.

Eliminating w using F^h gives G^h=-x^3+terms of order at least eight.
The F/G intersection multiplicity at infinity is therefore three, agreeing
with projective Bezout length twelve minus affine length nine.

Modulo F^h, H2^h is x^2. Modulo F^h and x^2, G^h and H1^h vanish.
Consequently the common infinity subscheme of all four generators is
exactly the length-two scheme defined locally by (F^h,x^2). Yet the
degree-six Macaulay quotient has dimension four rather than two. The
extra dimensions are a truncation phenomenon, not affine solutions.

## 4. Consequence for the actual X41 family

For X41, the degree-six F/G rows alone have dimension 16, leaving a
ten-dimensional quotient of the 26 supported columns. The affine F/G
algebra has dimension nine on r(r-2)(r+6)!=0. These spaces cannot be
identified directly. The counterexample shows that even accounting for
the fixed infinity subscheme does not justify full-rank necessity from
finite-flatness and degree data alone.

An actual-family converse would require an additional proof: for example,
a uniform regularity/saturation bound for this specific four-generator
ideal, or exact closure identities making an appropriate truncated
quotient into the full affine algebra. No such identity was established
in this audit. The independently proved finite container in
`conditional_container.md` is unaffected and remains the supported claim.
