# Pressure continuation from a transverse two-jet along a symmetry line

Scope update: the uniqueness theorem below is unaffected by the exact
off-cylinder stage-fourteen jet in `model_audit.md`. That computation
does invalidate the proposed cylindrical finite matching assertions
through stage fourteen. An isodynamic comparison solution need not be
cylindrical, and existence of such a same-profile comparison solution
does not follow from the uniqueness theorem. See
`pressure_isodynamic_gap.md` for the direct propagation issue.

Evidence: complete characteristic-zero proof. This is a theorem about
actual analytic solutions with the **same** profiles. It does not assert
that finite jets extend to fields or that finite line conditions force
agreement with a cylindrical field.

## Theorem U_p

Let `(B_1,p_1)` and `(B_2,p_2)` be real-analytic solutions of the full
one-system near an open interval `I` of the straight line
`ell={(x,0,0)}`, using the same analytic profile functions `C(p),D(p)`:

```
u_i=(C(p_i) B_i+grad p_i cross B_i)/F_i,   F_i=B_i.B_i,
curl B_i=-u_i-D(p_i)B_i,   div B_i=0,
B_i(p_i)=0,   u_i(F_i)=0.
```

Assume both solutions are stellarator symmetric about `ell`:
`p_i(x,-y,-z)=p_i(x,y,z)` and `B_i(sigma x)=-D sigma B_i(x)`.
Assume `B_i!=0` and `C(p_i)!=0` near the interval. Suppose

```
B_1-B_2=O(rho^3),   p_1-p_2=O(rho^3) along I,
rho=sqrt(y^2+z^2),
```

meaning agreement of all normal derivatives of order at most two
along the interval. If the common total pressure on the line
`P0(x)=p_i(x,0,0)+|B_i(x,0,0)|^2/2` is not constant, then the two
solutions agree near `I`. On any common connected analytic domain,
they agree throughout that domain.

The result also applies if the nonzero/nonconstant assumptions hold
only on a nonempty subinterval. No `G=0` hypothesis is needed.

## Proof by normal homogeneous induction

Write `delta B=B_1-B_2`, `delta p=p_1-p_2`. Suppose for an integer
`m>=3` they are `O(rho^m)`. Let `b_m,q_m` be their homogeneous normal
parts of degree `m`. We prove these vanish, giving the next order.
All coefficients are analytic functions of `x`.

At a fixed point of the interval, rotate the normal coordinates to
`(eta,zeta)` so that the common line field is `B0=b0 e_zeta`, `b0>0`.
Choose `e_eta=e_zeta cross e_x` so `(e_x,e_eta,e_zeta)` is oriented.
Parity gives the common line gradient `grad p0=p0' e_x` and
`grad F0=F0' e_x`. The common witness value is

```
u0=(0,-p0'/b0,C(p0)/b0).
```

A rotation of the normal frame depending on `x` causes no problem:
its connection terms preserve normal degree. Only normal derivatives
lower the degree, and the leading computations below have degree
`m-1`; equivalently one can make a constant rotation separately at
each fixed `x`.

Because the profiles are the same,

```
C(p_1)-C(p_2)=O(rho^m),
D(p_1)-D(p_2)=O(rho^m).
```

Taylor expanding the algebraic witness therefore gives

```
[u_1-u_2]_(m-1)=(grad_perp q_m cross B0)/F0.              (1)
```

Every contribution from `delta B`, `delta p` without a normal
derivative, or a change in a denominator is `O(rho^m)`. The parity
of the background is used only for its values and gradients on the
line, not for discarding an unknown difference coefficient.

The difference of `B_i(p_i)=0` at degree `m-1` gives

```
partial_zeta q_m=0,
q_m=Q(x) eta^m.                                          (2)
```

Using (1)-(2), the curl and divergence equations at degree `m-1` are

```
partial_eta (b_m)_zeta-partial_zeta (b_m)_eta
    =-partial_eta q_m/b0,
partial_zeta (b_m)_x=partial_eta (b_m)_x=0,
partial_eta (b_m)_eta+partial_zeta (b_m)_zeta=0.           (3)
```

Thus `(b_m)_x=0` by positive homogeneity, and differentiating the
first and last equations yields

```
Delta_perp (b_m)_zeta=-partial_eta^2 q_m/b0.              (4)
```

The difference `delta F` has degree-m normal part
`2 b0 (b_m)_zeta`. Taking the difference of `u_i(F_i)=0`
at degree `m-1`, its two contributions are
`u0.grad_perp [delta F]_m` and
`[delta u]_(m-1).grad F0`. Thus, with
`A=-p0' partial_eta+C(p0) partial_zeta`,

```
2 A (b_m)_zeta+(F0'/b0) partial_eta q_m=0.               (5)
```

Products of two differences have degree at least `2m-2>m-1`, and
all other neglected background factors contribute at least one extra
normal degree. Applying `Delta_perp` to (5), using (2), (4), and
`2p0'+F0'=2P0'`, gives

```
(2P0'/b0) partial_eta^3 q_m=0,
(2P0'/b0) m(m-1)(m-2) Q(x) eta^(m-3)=0.                (6)
```

Where `P0'!=0`, equation (6) implies `Q=0` because `m>=3`.
Then (4)-(5) say that `(b_m)_zeta` is a real homogeneous harmonic
polynomial of degree `m` annihilated by the nonzero real constant
vector derivative `A`. Such a polynomial is zero for degree at least
two: in coordinates along and across `A`, it is a multiple of the
m-th power of the across coordinate, whose Laplacian is nonzero
unless the multiple vanishes. Here `A` is nonzero because `C(p0)!=0`.
The first and last equations of (3) now give both normal derivatives
of `(b_m)_eta` zero; positive homogeneity gives `(b_m)_eta=0`.
We already know `(b_m)_x=0`, so `b_m=q_m=0` at each such line point.

Since `P0` is analytic and nonconstant, `P0'!=0` on a dense subset
of `I`. Continuity of the normal coefficients extends the result
to every point of `I`. Induction from `m=3` proves agreement to
all normal orders. Every tangential derivative of these vanished
normal coefficients also vanishes; hence all Cartesian derivatives
of the differences vanish at each point of `I`. Real analyticity
makes the differences zero in a neighborhood of the interval.
Analytic continuation proves equality on a common connected domain.
QED.

## Corollary U_G

Under Theorem U_p, if the second solution has
`G_2=B_2.grad |B_2|^2=0` identically, then so does the first solution.
Therefore the pressure line alternative is reduced to the following
well-defined matching problem: use finite invariant MHS equations,
with `W` zero to visible line order and normalized strain nonzero,
to show that the actual solution's transverse two-jet along some
line interval agrees with an actual `G=0` solution having the same
profiles. If such a matching statement is proved, Theorem U_p
supplies the pressure analogue of M24's harmonic continuation step.

A second-jet cone at a single point is insufficient. The model
solution must exist over a line interval, share the profile functions,
and match every normal derivative of both `B` and `p` up to order two.
Its line geometry and its pointwise models cannot be chosen
independently at different points. The finite matching problem remains
open in this note.

## Scope

* The total-pressure condition is `P0'` not identically zero, not a
  condition on `F0'` alone. The proof explicitly uses it in (6).
* The threshold in this proof is agreement through normal order two:
  `m=2` makes the coefficient `m(m-1)(m-2)` vanish and is not closed
  by this argument.
* The same-profile assumption is essential to the proof as written.
  It cannot be inferred from an arbitrary pressure field alone in
  the degenerate `G=0` class, where witnesses may be nonunique.
* The result is a uniqueness theorem, not an existence assertion or a
  global classification of `G=0` pressure equilibria.
