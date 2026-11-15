# X24 internal independent audit

Auditor: the core subagent, independent of the strain and transfer derivations.
This is an algebraic audit, not an external referee decision. Read versions of
`strain_derivation.md` and `transfer_derivation.md` available during this audit;
any later-added sections need separate checking. No new CPU job was used.

## A. Strain derivation, through Theorem S

**Result:** no algebraic, sign, factor-of-two, or Taylor-order error found.

The following steps were independently recomputed, rather than inferred from
reported check-script output.

1. With A_ij=partial_j B_i, the contraction of
   `L_u h=L_B S+sym grad[u,B]` gives
   `h:(u.grad)h=h:(B.grad)S+2 tr(h S Omega)+h:grad[u,B]`.
   The sign of the skew contribution agrees with equation (7).

2. Expanding the off-shell Phi and inserting
   `[u,J]=[u,E]-D[u,B]-(u.grad D)B` yields exactly the operator and
   residual of equations (4)--(6). In particular the derivative-of-D terms
   combine to `-2DF u.grad D`, the mixed `D e.J` terms cancel, and the
   remaining bracket contribution is `-2D^2 B.e`. The vorticity identity
   `[u,curl u]=2curl(Su)-(div u)curl u` has the stated sign.

3. Cartan's identity gives
   `2SB=(C'-D)g+DtB-u cross E-e`. Dividing u by a(p), where
   `a'/a=(C'-D)/C`, cancels the g term and leaves precisely equation (17),
   including `-alpha E3 u`.

4. For b=TB, delta=div v, direct product differentiation gives
   `B.(Delta T)B=Delta(B.b)-2Delta B.b-4A:grad b+2T:(AA^T)`.
   Contracting the identically zero linearized Ricci tensor then produces
   equation (18) exactly. The `AA^T` ordering is correct for the chosen
   A convention; replacing it by A^T A would be wrong.

5. `AB=grad(p+F/2)+E cross B-tB` agrees with the force-residual convention.
   At Z_(L-1), E,r,Q=O(L-2), E3=O(L-1). The identities in (11) imply
   d,e=O(L-2), and hence b,delta=O(L-2). Terms discarded in the passage
   from (18) to (20) have strictly higher degree than L-4.

6. The frozen calculation (22) was rederived in coordinates
   B=e_z, u=(0,-1,c), g=e_x, F=1, C=c. Writing d=c r-E_x-q gives

   ```
   2a b = (E_z+c E_y+t_y, -c E_x-t_x+r, -2E_x-q).
   ```

   Substitution into `-B.Delta(2ab)+2(B.grad)div(2ab)-2(B.grad)^2d`
   yields M19's Phi plus `2 partial_x(div E)`, exactly the sign and
   coefficient in (22). The t contribution cancels. M19 identity I1
   indeed forces div E_N=0 at this order.

7. The final multiplication by a is legitimate because the lower
   coefficients of the operator vanish: L(T)=O(L-4). Thus the coefficient
   of degree L-4 in a L is a0 times that coefficient in L.

The harmonic vacuum identity is also consistent: A=h and grad p=0 reduce
L(T) to M21's Lop(T), and Phi=2L(T). The hypotheses C0!=0 for the normalized
formula and F0!=0 are used where stated. The unnormalized off-shell formula
does not need C0!=0. Neither operator alone is an equivalent field system.

## B. Transfer T1 and T2, and the displayed ridge response

**Result:** no error found. The asserted range n>=5 (equivalently L>=6) is
necessary for the image-dimension argument and should not be shortened.

1. Linearizing the algebraic witness gives exactly

   ```
   v=(c b1+q_y, c b2-q_x+b3,
      b2-c b3+gamma x^(n-1)).
   ```

   The signs of b3 in the second and third components include the
   derivative of F^-1; omitting that derivative would change the formula.

2. Directly taking the z-component of curl of the coupling gives

   ```
   (curl e)_z=-Delta q
     +delta[(n-2)x^(n-3)(Ax)_2-2(c+d)x^(n-2)].
   ```

   Here q_zz=-partial_z b1 and curl b has only its z-component; these
   facts are needed to simplify the derivative of v.

3. The delta part of `Delta[2(u0.grad)((Ax).b)]` is
   `-2delta(n-2)U23 x^(n-3)`, with
   `U23=-A22+c A23=A11+(1+c^2)A33`. It cancels the delta term from
   `2(u0.grad)(curl e)_z`. The remaining profile contribution is
   `2A33(n-2)[(n-1)gamma-(1+c^2)delta]x^(n-3)`.

4. The pressure terms reduce to
   `(-2c A33 partial_x+2A13 partial_y)Delta q`; this uses
   `partial_z Delta q=-Delta b1=0` and A31=A13-1. The flux-scaled
   part of sym U contracts to zero against Hess(d_z h), by
   `(u0.grad)d_z h=0`. Thus the normalized H is the correct tensor.

5. For zeta=i sqrt(1+c^2)x+cy+z, the H contraction is
   `-(1+2c^2)s+2i c sqrt(1+c^2)t`. This reproduces both factors and
   the discriminant in T2. The two extra powers are independent modulo
   P_m(x,y) for m>=2; the proof does not apply at m=1. Pressure-stream
   surjectivity is valid because cG0!=0 makes w nonzero over the reals.
   The complex statement appropriately excludes c=0 and 1+c^2=0.

6. The ridge response b_next=-psi e_z cancels the curl/witness coupling.
   Its Q equation is exactly w.grad psi=0. Differentiating the displayed
   q_next with respect to z cancels `(Ax).grad psi`; its sign and z^2/2
   coefficient are correct.

This audit does not establish second-, third-, or fourth-generation transfer
formulas that were not in the inspected version. It does not promote sampled
rank computations to universal statements.

## C. Core model and finite-type logic

The fixed second jet used by `core_export.py` has

```
u1=(4y+2z, x+5z, -2x-5y),
```

so its normalized strain is exactly the displayed nonzero tensor. The W
formula and the counts1218=238+980,1386 raw rows,202 retained low rows and
1010 retained high rows were independently recounted.

Every denominator-cleared level-l monomial has weight<=l-1, where a level-j
coefficient has weight j-1. Fixing levels1,2 leaves variable weight>=2.
Therefore degree<=5 and affine dependence on levels>=7 at stage11 follow
without sampling. The finer column-degree bounds in core_design.md follow
by subtracting the high column's weight. Multiplication by F and the stated
inductive divergence syzygy do not lose components.

The conditional recurrence argument in core_design.md is sound. A pointwise
kernel-projection result alone is insufficient to prove an open finite-type
patch; a structural upper bound/constant-rank statement for the remaining
columns is required. The counterexample there demonstrates the issue.
Neither the saved polynomial system nor the conditional recurrence proves
convergence, existence, real solvability, or global toroidal geometry.
