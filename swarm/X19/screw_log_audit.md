# Spot audit of the homogeneous screw-pitch calculation

Independent hand audit by the X19 secular-rigidity subagent. Target:
`screw_log.md` plus its two exact elimination scripts. Conclusion: the
first-order continuation and the **restricted** second-order obstruction
are correct. No unrestricted pitch obstruction follows.

The screw metric in (R,s,phi) gives meridional B=(-eta_s/R,eta_R/R) and

    F=eta_s²/R²+(eta_R²+1)/(R²+p²),

exactly as stated. For X_psi=(-psi_s/R,psi_R/R), the bracket stream is
{psi,eta}=(psi_R eta_s-psi_s eta_R)/R with the sign in the target file.
When the meridional bracket agrees with grad q, the remaining residual
is purely angular and its contraction with dchi is v(F)-2B(q), confirming
the necessary-and-sufficient reconstruction.

For the order-two ansatz in (9), set S=1-c². Direct differentiation,
without the elimination script, gives

    F0=2/R², F1=-2/(rho R²),
    F2=-(1+2E)/(rho^4 S),
    {psi,eta}_2=(2cE-3S E'-J')/rho.

The stream of grad(rho^-2 Y) is -S Y'/rho, so the bracket equation is
J'=2cE-3S E'+S Y'. Substituting the displayed F coefficients into
v(F)-2B(q)=0 and then using this bracket equation gives exactly

    2cJ=S²(E'-Y').

Independently, the potential reconstructed from eta has second-order
coefficient

    H2=[E'+c/S]/(2rho²).

Its gradient consistency yields S E''+2E=-1-2/S. The contraction q2
is harmonic precisely when S Y''-2cY'+2Y=0. Differentiating
J=S²(E'-Y')/(2c), using these two ODEs and the bracket equation, gives
exactly equation (13) in the target file, including its right side
c(3-c²).

The two small scripts eliminate E,E' from this equation and its
derivative over Q(c,atanh(c),alpha,beta). Their saved residual is the
polynomial numerator (14). Its atanh(c) coefficient is beta times a
nonzero polynomial P. An identity on an open interval therefore forces
beta=0, since atanh cannot be a rational function: its derivative has
nonzero simple-pole residues, whereas a rational derivative has none.
After beta=0 the even polynomial alpha P and the nonzero odd remainder
cannot cancel, so no alpha works. The exclusions of isolated denominator
zeros are valid for an identity on an open interval.

The restriction remains substantial: it fixes the canonical first-order
choice and imposes pure radial homogeneity at second order. In particular
log(rho) terms are not included. The file correctly records that its
finite-type input for V(B0) does not establish semisimplicity of the
larger coupled profile-and-mode deformation problem. The result therefore
must not be used as a general second-order or nonlinear pitch exclusion.
