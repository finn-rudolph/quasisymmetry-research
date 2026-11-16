# Independent analytical audit of the pressure continuation and global implications

Audit by X36 pressure-R subagent. Read `pressure_uniqueness.md` and
`pressure_global.md` in full, including the completed cylindrical
matching Lemma CM and Proposition RP. This audit concerns the written
proofs; it does not verify the universal finite hypotheses `(P_p)`,
`(B_p[L])`, or `(R*_p[L_R])`.

## U_p: accepted

I independently derived the leading normal-degree difference equations.
If `delta p=q_m=Q eta^m` and `delta B=b_m`, tangency at degree m-1
forces the displayed form of q_m. The leading witness difference is
`grad_perp q_m cross B0/F0`, with radial component `q_eta/b0`.
The curl equation then has sign

    (b_m)_zeta,eta-(b_m)_eta,zeta=-q_eta/b0.

Together with divergence this gives
`Delta_perp (b_m)_zeta=-q_etaeta/b0`. The leading QS difference is
exactly

    2(-p0' d_eta+C d_zeta)(b_m)_zeta
          +(F0'/b0)q_eta=0.

Its normal Laplacian is `(2P0'/b0)q_etaetaeta=0`. No omitted term
has normal degree m-1: all profile differences, undifferentiated field
differences, background factors vanishing on the line, and x derivatives
have at least degree m. Products of differences are higher for m>=3.
The real harmonic directional lemma then kills b_m. This proves the
normal induction; analyticity legitimately supplies continuation.

The same-profile, real-coefficient, and nonconstant-total-pressure
hypotheses are all used explicitly. Agreement through normal degree two
is the correct threshold for this proof. There is no finite-jet
existence claim.

## Global and axis implications: accepted

Checked the pressure-normalization scaling:
`Cbar=L0*C/b^2`, `Dbar=L0*D`, `ubar=L0*u/b`, with
`L0=b^2/p_x`. Checked the axis identities, including the sign

    W=-h^(-1)(Jq).Q(Jq).

The analytic dense-set arguments in P0a and P0b are valid on an interval.
The use of M24's strain propagation requires P_x, and the hypotheses
provide it. A nonzero Killing field tangent to a regular closed magnetic
axis must be a pure rotation: translation and nonzero-pitch screw orbits
are not closed. The conclusion is axisymmetry, not pressure
nonexistence. The isodynamic alternative is excluded in P2 by the
explicit hypothesis of nonconstant strength on a regular pressure torus.

## Cylinder matching: accepted

Differentiated `B(p)=0` and used parity to recover
`B_a=-e_x(H B0)_a`. Force balance gives
`P_x=-B0.H.B0`, so P_x nonzero ensures H nonzero. With det H=0 and
H symmetric, `H^2=(tr H)H`; hence the matrix Riccati equation forces
`H=ww^T/(x-xc)` with one fixed w and xc. This supplies exactly the
point-to-point geometric consistency missing from the cone alone.

Independently checked the signed-radius construction. Put
`s=x-xc`, `r=epsilon*sqrt(s^2+y^2)` with epsilon fixed so r=s on
the chosen interval, and `e_phi=(-y e_x+s w)/r`. Then on the line

    r_y=0, r_yy=1/s,
    (e_phi)_y=-e_x/s, (e_phi)_yy=-w/s^2.

Thus a cylindrical field with line value B0 has precisely
`B_ab=H_ab(B0'-H B0)`, including the negative-s branch. The pressure
Hessian is p_x H. All components and parity match through normal
degree two. The model's residual is rotation/translation invariant,
so its vanishing on the entire radial interval implies vanishing on a
neighborhood. This correctly verifies the same given profiles C,D,
rather than selecting new profiles for the comparison solution.
Theorem U_p therefore applies.

Proposition RP uses the finite condition only at actual field jets on
an interval where all nonzero guards hold; this is a legitimate
finite-to-field implication. The line visibility bound j<=L_R-3 for
W is consistent with magnetic degree L_R-1. R2 uses the third pressure
jet and R3 the second magnetic jet, so the targets are finite.

## Scope and remaining uncertainty

No proof gap found in these implications. The finite assertions remain
unproved in general. In particular the strong cylinder matching target
R*_p is a sufficient algebraic target, not an established classification
of every pressure W=0 line jet. The cone by itself proves neither
R2 nor R3, and isolated modular samples cannot establish any of the
universal real statements.
