Last updated 2026-11-18 23:25 by X37

# The stage-10 second chart of (AX)(ii-a)

Let $k_0=1$, $s_0=0$, and $g=g_0\ne0$ for an invariant vacuum stage-10 jet in the Cartesian normalization of M31. Write $h=h_0$ and $r_j+i y_j$ for the $j$-th coefficient of $m$. Assume $r_2=0$.

* Over every characteristic-zero extension, if $h=0$ then $y_2=0$. This is an exact certificate, pending referee review.
* Over each of $\overline{\mathbb F}_{65521}$ and $\overline{\mathbb F}_{32009}$ the computations give $y_2=0$ for **every** $h,g$ with $g\ne0$. This is a two-prime CLAIM.

## Reduction of a putative counterexample

Set $b_j=s_j+(j+1)y_{j+1}/2$. Direct substitution in the raw Cartesian row $D[0,0,1]$ gives exactly $(16h+g)b_1+g y_2=0$ on $r_2=0$. The check over Q in `check_chart.py --decided` obtains multiplier 1. If $16h+g=0$, the conclusion follows from $g\ne0$. For the rest of the argument suppose $y_2\ne0$. Then $B=b_1\ne0$ and $16h+g\ne0$. At $h=0$ one has $B=-y_2$.

Use $B$ itself as a coordinate. Write each $y_j=B Y_j$, each free $r_j=B R_j$, and $b_j=B U_j$ for $j\ge2$, with $U_1=1$. These substitutions have inverses wherever $B\ne0$. The named $D[j-1,0,1]$ rows solve for the $Y_{j+1}$. On this second chart the $T[j,1,0]$ rows solve for $a_j$ beginning at $j=2$. Further eliminations use rows affine in a jet variable with monomial pivots. On $h=0$ the only possible nonconstant pivot factors accepted by the generator are $g$ and $B$. On the bulk chart $h$ is also invertible.

At each elimination a row $cx-n=0$ gives $x=n/c$. Replace every other polynomial $F$ of $x$-degree $d$ by $c^d F(n/c)$. At a solution all substituted rows still vanish since $c\ne0$. Conversely the affine equation reconstructs the eliminated variable. Dividing by an allowed unit, multiplying by a nonzero rational or field constant, and deleting duplicate or identically zero rows preserve the localized zero set. The code checks linearity and the pivot at each step. M31's prior elimination used $g\ne0$. [Generator](generate.py) · [M31's source equations](../M31/qexp.py).

## Exact certificate at $h=0$

Generate M31's genuine stage-10 Cartesian rows over Q, specialize $h=0$, and perform the substitutions above over Q. The 19 affine eliminations leave 11 polynomial equations in $(g,B,N)$ with $N=r_3/B$. Clear the rational coefficient denominators in each row, obtaining integer generators $f_i$. Append $f_*=g^2 B t-1$ in a fourth variable $t$. Any counterexample gives a root of this ideal by setting $t=1/(g^2B)$.

The archived certificate consists of nine nonzero rational polynomial multipliers, indexed by the source row or the guard, with a total of 478 monomials. Singular computed the multipliers and checked $\sum_i q_i f_i+q_* f_*=1$. The FLINT verifier independently regenerates the integer generators and multiplies them by the archived coefficients in $\mathbb Q[g,B,N,t]$. It checks equality of polynomials to the constant 1. Substitution of a common root would give $0=1$ in any characteristic-zero extension. This proves the stated implication subject to referee review. The uncompressed identity is reproducible from `rational.sh second-hzero`. The 1,020,180-byte archive has SHA-256 `386f9b8e1d76a85bf99b50ea7954825b6b6ce19243bd899a5e2a80384805532a`. [Certificate](runs/hzero_s10_imag_Q.certificate.json.xz) · [verification code](lift.py) · [verification output](runs/hzero_s10_imag_Q_verify.txt).

To check the archived identity directly from the repository root, run `swarm/sw run X37 swarm/X37/lift.py --name hzero_s10_imag_Q --verify`.

## Two symbolic parameters at the two primes

On the bulk chart the guard is $h g(16h+g)B$. The 21 reduced equations and one inverse equation involve eight variables including $h$ and $g$. Exact modular F4, with the reduced basis requested, returned the single constant 1 in 153.941 s at 65521 and 156.107 s at 32009. For $h=0$ and $g$ symbolic the 11 equations and $g^2Bt-1$ returned the same basis in 0.024 and 0.022 s. The stage-5 identity covers $16h+g=0$ directly. These cases exhaust the stated domain at both primes. The two-prime result is conditional throughout on $r_2=0$.

The generic stage-10 transformation was checked by reconstructing all 55 original residuals at four assignments on each of two fibres. The $h=0$ transformation was checked on all 54 residuals surviving that specialization. On $(h,g)=(1,6)$ the independent M35 one-system generator with the unsheared hypotheses $r_2=0$ and $y_2t=1$ also returned a unit in Singular at 65521. A separate boundary sample $(0,13)$ gave the same result at 32009 from 22 one-system rows. Independently, M40's stage-9 orbit calculation on $g=6$ found 336 points on this chart at 32003 and 65521 and excluded every stage-10 extension, including the guarded values checked separately. [M40's line checks](../M40/NOTES.md). [Modular driver](secondary.sh) · [raw residual checks](runs/decided_reconstruction.txt) · [independent fibre](runs/independent_imag.txt) · [independent boundary fibre](runs/independent_imag_hzero.txt).
