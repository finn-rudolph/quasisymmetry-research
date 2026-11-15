# An exact three-level enlargement of the exceptional tail family

Evidence: **conditional geometric theorem with a precisely stated finite
linear-algebra input**. This note proves the construction and identifies
the remaining rank requirement. It does not silently promote a sampled
rank at one base point to a neighborhood rank theorem.

Let `A` be the six-dimensional rotational exceptional family of
`pressure_exception.md`. Let `s` denote the chosen actual analytic
stage-L extension of a member of A, and let `e_s` be its full analytic
extra linearized mode, normalized by `(e_s)_1=0` using Section 9 there.
Assume `L>=7` (this conservative bound avoids every low-level product
coincidence below).

## 1. The affine background fiber has dimension L+20

Inside X18's exact `N_L`, fix the projection through stage L-3 to the
jet of s. The allowed stage-(L-2) base is symmetric. Its four newest
symmetric coefficients are free, since

    Sym_(L-2) -> Sym_(L-3)

has a four-dimensional fiber. At each such base, X18's penultimate
transfer kernel has dimension nine and its final symbol has dimension
L+7. Thus the fiber has dimension

    4+9+(L+7)=L+20.                               (1)

More strongly it is an affine linear subspace through s, locally, and
its underlying vector space `F_s` is analytic in s. To see linearity,
all altered coefficients have level at least L-2. Their weights are
therefore at least L-3, while an equation at stage at most L has weight
at most L-1. For `L>=7`, products of two altered coefficients have
weight at least `2L-6>L-1` and disappear. The same count applies to the
symmetric CK recursion with the Killing generator and lower profiles
fixed: the four newest symmetric coefficients have levels at least
L-2 and enter their extensions affinely through stage L. Constant-rank
symbol right inverses then identify the entire fiber with `s+F_s`.

In particular every `h in F_s` obeys `E_L(s+h)=0` exactly. This is not
merely an infinitesimal description of the background zero set.

## 2. The persistence problem is one exact linear map

Let `W_s` be the ambient vector space of all variations supported in
levels at least L-2; no equation is imposed in its definition. Let

    A_s=J_L(s)|W_s,
    M_s:F_s -> target/im A_s,
    M_s(h)=[D^2 E_L(s)(e_s,h)].                    (2)

The coefficients of these maps are analytic in s. Only a finite number
of low coefficients of s and e_s enter the second derivative in (2),
because h has high level and `(e_s)_1=0`.

For z=s+h, the exact weight count gives

    J_L(z)e_s=D^2E_L(s)(e_s,h),
    J_L(z)w=J_L(s)w   for every w in W_s.          (3)

The first identity has no constant term because `J_L(s)e_s=0`; it has
no quadratic h term because two such high-level factors cannot occur
through stage L. The second identity holds for the same reason.

It follows that `e_s+w` is a full stage-L linearized solution at z for
some high-level correction w **if and only if** `M_s(h)=0`. When the
relevant ranks are constant, w can be selected analytically by a matrix
right inverse. Its normalized-witness base strain remains that of e_s,
because all correction coefficients have level at least L-2.

## 3. Conditional dimension theorem

**Theorem.** Suppose, on a neighborhood in A, the map A_s in (2) has
constant rank and the induced map M_s has constant rank r. Then

    D_L^high={s+h : s in A, h in ker M_s}

is an embedded analytic submanifold of exact stage-L zeros, contained
in `N_L`, with

    dim D_L^high = 6+(L+20)-r=L+26-r.              (4)

At every one of its points there is a stage-L kernel vector transverse
to `T N_L`. In particular `r=2` yields dimension `L+24`.

**Proof.** Constant rank makes the spaces in (2) and their kernels
analytic vector bundles; apply constant-rank right inverses to (3).
The stage-(L-3) projection recovers the six parameters of A, by the
first-level inverse already proved, and the remaining projection
recovers h. Thus the parameter map is embedded and has dimension (4).
Equation (1) puts its image in `N_L` and (3) supplies the transverse
mode. This proves every assertion. QED.

The earlier `rotational_tail_family.md` is an unconditional subfamily:
its seven penultimate directions and all L+7 final directions lie in
`ker M_s`, so `r<=6` wherever M_s is defined. This bound alone does not
give r=2 or the larger dimension L+24.

## 4. What certifies the rank input

An exact rational calculation of r at a single member of A does not
prove its constancy in all six parameters: higher minors could vanish
at that member and become nonzero nearby. A nonzero minor gives a
neighborhood lower bound, while an analytic identity or geometric
kernel family is needed for the matching upper bound.

Spatial rotations, physical spatial scaling and magnetic amplitude
scaling reduce the genuinely variable geometric data here to the
ratio z/R at the Taylor base. They preserve the point-centered jet
filtration and the rank question. Moving the hyperboloid center relative
to a fixed Taylor base changes that ratio; it is not removed by a
point-centered Euclidean jet automorphism. Thus one possible complete
certificate is a rational-function computation in this single ratio
(with the algebraic relation defining t), plus a nonzero rank-two
minor at the base. Another is a hand proof that the image of M_s has
dimension at most two for every nearby member.

Until such an upper bound is supplied, (4) remains conditional, and
the unconditional dimension is L+20 from the earlier tail theorem.

## 5. Deeper affine fibers and the completed bounded tests

The same geometric construction works with increments in the last d
levels, fixing the symmetric base through stage `L-d`, provided
`d>=3` and `L>=2d`. There are `4(d-2)` newest symmetric base coefficients,
nine penultimate transfer-kernel directions, and L+7 top-symbol
directions. Hence the affine background fiber has dimension

    dim F_s^(d)=4(d-2)+9+(L+7)=L+4d+8.

The inequality `2(L-d)>L-1` excludes products of two high increments
in the retained equations and proves the counterparts of (3). A
constant-rank obstruction map of rank r would therefore give

    dim D_L^(d)=6+(L+4d+8)-r=L+4d+14-r.

The root lane completed the following bounded exact finite-field tests
at L=14 and at both primes 32003 and 32009. The two primes give identical
values. These are **CLAIM, exact mod p at the displayed point**, not a
proved neighborhood upper-rank calculation.

| depth d | high columns | rank J_high | background fiber | augmented rank | obstruction rank | persistent fiber | candidate total with base six |
|---:|---:|---:|---:|---:|---:|---:|---:|
|3|1144|1110|34|1115|5|29|35|
|4|1422|1384|38|1392|8|30|36|
|6|1847|1801|46|1817|16|30|36|

The files are `runs/high_tail_rotation_L14_d3.{json,txt}`,
`runs/high_tail_rotation_L14_d4.{json,txt}` and
`runs/high_tail_rotation_L14_d6.{json,txt}`. Every process ended.

The separate stage-14 augmented-Hessian calculation would require an
exceptional family of dimension 38 for the divided-equation closure.
Even if all ranks in this table were lifted to characteristic zero and
proved constant nearby, the largest candidate produced here has
dimension only 36. Thus broadening these affine tails did **not** close
the higher-contact gap. The matching rational/neighborhood rank upper
bounds also remain unproved. No enlarged D_L beyond the unconditional
L+20 construction is claimed from these sampled calculations.

This completes the bounded tail-family follow-up. Nonlinear rigidity
against branches with higher contact remains open; no further tail or
ansatz computation is running.
