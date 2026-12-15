# Signed endpoints from the three lower rows

The Lean sources use the prefix `QS/Proofs/AlgSignedLimit` and namespace
`QS.ParticularAlg.ConicEnd`. This is a guide to the argument in those
files. In particular, the preliminary exact computations are aids to
finding identities. Each identity is checked in Lean.

## Which endpoint suffices

Use $E=D/(p-X)$, $G=p^2+T^2$, $U=EG$, $H=E^2G$, $A=4U+2k^2$,
$Γ=4H-2U+dk^2$. The goal has the **opposite** sign of the scaled
derivation. For that reverse derivation the coefficient in the target
is $A/k^2$. When $A=0$, $G+k^2/4$ is constant. Take any place with
$1/k$ small, and take $w=0$. The eigenvector $1/k$ and the constants
generate every residue assertion there, including all derivatives.
See Reverse and Input.

## At a pole of p over the field of algebraic functions of k

Assume $A≠0$. For a bounded differential algebra, quotient by the
largest differential ideal in its ideal of small elements. The ideal
is prime by the iterated product rule in characteristic zero. Thus the
natural leading-term substitution is compatible with differentiation
even though the entire valuation ring need not be stable (Core).
In Chart and Stable use generators $1/p$, $T/p$, one of $X/p,p/X$,
and inverses of $T/p$ and the normalized speed denominator. Their
derivatives are computed from the exact speed law in Speed.
Here and below the forward rate is $w=Dp/(pr)$ for scale $r$.

If $X$ grows faster, first suppose $Γ≠0$ and use $r=-ΓX^2/(Ap)$.
Then every generator has zero projected derivative while $w$ projects
to one. The fading lemma applied to the dependence of $p$ on $X$
excludes this (Fast). Thus in this chart $Γ=0$ and we take $r=X$.
In all other cases take $r=p$. If the two coordinates are independent,
choose a place with $X$ bounded and kill $X/p$ along with $1/p$.
Otherwise $X/p$ is algebraic over the base with $p$ adjoined. After
specialization all generators are algebraic over the base, so the
quotient is a field of transcendence degree one (Residue, Pole, Curve).

Put $a=p/r,b=X/r,v=Dr/r^2,t=T/p$ in the quotient. We have $t^2=-1$.
In the ordinary chart $a=1,v=w,(1-b)Eb=b(b-w)$, and in the faster
chart $a=0,b=v=1$. The projected derivative is $δ=(a-b)E$ by
separability. Let $g=G/k^2,h=EG/G,j=E^2G/G,Z=(I^2+3tB)/k^2$.
The speed law becomes
$$
g[(8h-4j)a^2+(8j-6h+4)ab-(4j-2h)b^2-4haw]+a[(6-4Z)b-2w]-db^2=0.
$$
In the faster chart retain also
$(4hg+2)w=(8j-6h+4)g-4Z+6$.
If $a=b$, comparison of the projected $U,H$ to the Euler jets only
gives their multiples by $a-b$. This happens in the ordinary chart
with $a=b=1$. The tilt equation then forces $w=1$ and all the
corresponding terms cancel (Extract).

For the higher rows let $P_0=S_0=1$ and
$$
P_{i+1}=δP_i+(w+iv)P_i,\quad
S_{i+1}=δS_i+((a-b)h-w+iv)S_i.
$$
Then $P_i=D^i p/(pr^i)$ and the angular determinant divided by $r^i$
equals $tG(P_i-S_i)/2$ (Jet). The two weight bounds of X199 apply
to all terms. With these slots, the top angular and magnetic forms
are $6tk^2 C$ and $2 M$ with the polynomials in Poly. In the faster
chart keep the maximum derivative count within the top weight (Bi,
Slots, Formula). The zero mode at slot 19 is used in this evaluation.

## Comparison over k infinity

Extend the order with $o(k)=-1$. Clock applies the repository's Euler
logarithmic derivative rule over algebraic extensions. Tend obtains
complex residues by specializing a relation at $1/k=0$ and factoring
over the complex numbers. Write $λ=-o(G)$, so $h,j$ tend to $λ,λ^2$.
Differentiating any finite scaled quantity by $E$ gives residue zero.
The table in Compare reads all three rows with a common multiplier,
so the same proof covers small, unit and large $g$.

In the faster chart $2E^2A-5EA+2A=0$ and $2E(Aw)=7EA-2A$.
Thus $EA/A$ has limit $1/2$ or $2$. A pole of $w$ would give a positive
logarithmic rate equal to the negative of that limit. Consequently $w$
is finite with limit $3/2$ or $3$ (FastRate). An ordinary $b$ with a pole
can be treated by changing scale to $X$ again (Rescale). Now $a=1/b$
tends to zero and the new $w$ tends to $1+o(a)>1$. In either situation
the large and unit cases for $g$ are excluded directly. For small $g$,
$d=0$ follows, and the comparison is between $a$ and $g$. Equality of
orders gives $λ=3-w_0$, and the resulting three polynomials are
inconsistent (LargeTable, Tied, Escape).

When $b$ tends to zero the logarithmic speed rule gives a positive
limiting speed if $g$ tends to $-1/4$. For identically zero $b$ use
$w=-E\log(A/k^2)$, and otherwise use the tilt equation. The ordinary
table forces $g$ to have that limit and $w$ to tend to $0,-1$ or $-2$.
The only remaining possibility is the finite nonzero direction $x$
with $g$ of order zero (Normal, OrdinaryTable, Select).

## Exceptional directions

Eliminating the leading equations at this nonzero $x$ gives
$$
f(x)=(x-2)(9x^3-42x^2-120x-32)=0.
$$
It also gives explicit cubic polynomials $g_0(x),d(x)$ (Roots) and
$$
835584g_0^4+243456g_0^3+19472g_0^2+568g_0+5=0.
$$
In particular $g$ cannot be identically $g_0$. Such an identity would
hold in the original germ field by injectivity, giving a positive
real value by evaluating at the centre.

Choose $ε$ of least order among the nonzero deviations
$g-g_0,b-x,Z$. Write $Y,X,Z_1$ for the respective first coefficients
after division by $ε$, and $L=-o(ε)$. At least one coefficient is
nonzero, and $Z_1≠0$ implies $L=-2$. For any quantity with such an
expansion, its Euler derivative has constant coefficient zero and
first coefficient $L$ times the original first coefficient, by the
product rule (Variation, Choose). Thus
$$
h_1=LY/g_0,\quad j_1=(L+4)h_1,\quad w_1=X-(1-x)LX/x.
$$
Directions and JetVar propagate this through the jets. Diff and Matrix
take first coefficients in $Q,C,M$ and multiply by $x$ to clear the
remaining denominators. This gives a matrix over $ℚ[x,L]/(f)$.
When $L=-2$ the full matrix is invertible. For arbitrary $L$ the two
columns on $X,Y$ admit a polynomial left inverse of degree five in $L$.
Rank checks the identities as linear combinations after clearing
denominators. In both cases all first coefficients vanish, a
contradiction. Thus this route does not need the higher N row or the
modified residual estimate.

## Reproduction

Run `swarm/sw run X222 swarm/X222/forms.py` to compare the top forms
with X199's regrouping, and `swarm/sw run X222 swarm/X222/certify.py`
to regenerate Roots, Diff, Matrix and Rank. The generator uses exact
polynomial algebra and a linear system over the rationals for the
left inverse. The proofs in these modules check the identities without
calling either script.
