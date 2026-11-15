# Independent audit of the universal three-generation relabel tail

Auditor: X24 strain subagent, independently of the transfer calculation.
Files audited: `transfer_derivation.md`, Section 3, and
`relabel_symbolic.py`, with `runs/relabel_symbolic.txt`.

**Conclusion:** Lemma R and its structural 26-dimensional tail lower
bound are correct on the stated real normal-form patch. The symbolic-n
calculation is of the actual third-generation complete compatibility
functional. It includes the pressure/profile argument corrections.
A stage-four background is sufficient; an exact solution germ is not
required. The conclusion is a finite-jet statement.

## 1. Pseudofamily and profile argument

Let `f=f(p)` and use the variations in (13). Evaluating the profile
changes at the varied pressure adds `C' q` and `D' q`. Thus the total
changes are exactly `delta C=f'C` and `delta D=-Cf'`. Since the witness
is homogeneous of degree -1 in B, its total variation is
`delta u=(f'+f)u` for arbitrary off-shell data, and
`delta F=-2fF`. Direct differentiation gives all four off-shell identities
(15). In particular,

    delta E1=[2f+(1-F)f']u-fE1,

with no missing term involving C',D' or B.grad p. The identity
`grad p cross B=F u-CB` is algebraic and does not require E3=0.
For Q the term `-2C f'E3` follows from
`F u.grad p=C E3`; it has been retained correctly.

The lowest weighted terms of f=p^n are
`q_n=x^n`, `gamma_(n-1)=n c`, with b and d starting one level higher.
Hence (12) is exactly the leading symbol vector, not a different
pressure variation.

## 2. Why only stage four is needed

On Z4, E1,E2,Q are O(3), and E3 is O(4). Since f=O(n), f'=O(n-1),
the extra off-shell terms in (15) have orders

    delta E1 extra: O(n+3),
    delta E2 extra: O(n+3),
    delta Q extra:  O(n+2),
    delta E3 extra: O(n+3).

Through stage n+3 the E1,E2,Q rows only inspect degrees <=n+1,
and E3 only degrees <=n+2. Thus every displayed extra term is above
its required row cutoff. Also

    u(a)=[2f'+(1-F)f'']u(p)-f'Q=O(n+2),

which is more than sufficient for
`D a_(n+1)=-u1.grad a_n`. This relation does not assume vanishing
of any unspecified high background coefficient. The high-block
coefficients depend on background levels at most four by the weighted
level count, consistent with these direct bounds.

## 3. Response and the third-generation functional

The script's `dd` operation differentiates the actual function `x^n g`:
`partial_j(x^n g)=x^n dd(g,j)`. Consequently repeated derivatives,
the formal n dependence, and negative powers of x used in bookkeeping
are all handled correctly. The restored expressions are polynomials
for n>=5.

The displayed response has degree n+2 in q and n+1 in B, so it is
exactly a level-(n+2) response. Differentiating (16) by hand gives
`Delta H=(1+c^2)a_n`, since H is affine in `tau=cy+z`.
The resulting curl, divergence, D b3 and pressure transport identities
in (17) follow directly. The script checks all of these identities
with symbolic n and independent lower-jet coefficients.

At the next level the pseudofamily contributes
`E1_(n+1)=a_n u1+a_(n+1)u0`, while its other residual rows vanish.
The complete M19 functional is therefore
`2D[e_z.curl(E1_(n+1))]`. Expanding this expression and substituting
`D a_(n+1)=-u1.grad a_n` gives (18), including both terms
`(U e_x).grad a_n` and `u1.grad(partial_x a_n)`.
Thus the potentially unknown a_(n+1) terms have been eliminated by
a valid lower identity rather than dropped.

For the appended response, the next witness variation is

    (c b1+q_y, c b2-q_x+b3, b2-c b3),

and the next Q coupling is exactly

    v.grad F0+2D((A x).b)+2u1.grad b3.

Terms involving a pressure argument shift in C or D from this appended
q have degree >=n+2 and lie above the next E1/Q degree n+1; they are
correctly absent. Both next profile increments for this response are
zero. Applying `Delta r+2D(e_z.curl e)` therefore computes the actual
next complete compatibility functional.

The saved symbolic output is precisely the first line of (19).
Independently differentiating the witness gives

    2c H12=2c^2 A12-c^3-c^2d
             +c(p_yy-p_xx+A13-1)+C'(0)-d,

confirming its reduction to `8c A33 n H12 x^(n-1)`.
The stream correction (20) has
`Delta psi=4H12 x^n`; its first-transfer image is
`(-2c A33)partial_x Delta psi`, which cancels (19) with the stated sign.

## 4. Extension and the rank bound

After this cancellation, M19's complete top-block cokernel theorem
supplies a level-(n+3) response. At an actual solution background this
is immediate from the linearized extension equations. For a background
known only through Z4, the off-shell bounds in Section 2 make the same
linearized syzygies vanish at the relevant degrees, so the same
argument applies to the homogeneous high-level block.

For n>=5, any product of two altered variables has weight at least
`2(n-1)>n+2`, whereas the largest row weight through stage n+3 is
n+2. These affine tails are therefore exact finite tails, not merely
first derivatives of hypothetical families.

At stage ten, the K10 block contributes 17 independent directions;
the K9 first-transfer kernel contributes seven with distinct level-nine
leading terms; Lemma R contributes one beginning at level eight and
one beginning at level seven. Successive projection onto the lowest
nonzero level proves their independence. Thus the lower bound 26 is
structural on the specified patch. It can legitimately be combined
with a maximal nonzero minor to obtain constant tail rank in a
neighborhood.

This audit does not prove that the relabel direction survives generation
four, nor does it interpret it as an actual gauge symmetry of MHS.
