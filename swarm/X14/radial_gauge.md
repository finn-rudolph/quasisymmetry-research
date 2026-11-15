# Radial relabeling in the planar closed-line tower

Let an exact local closed-line map X(r,s,z) satisfy L2's equations, with
B=lambda(r) X_s and p=p(r). Make the local change r_old=f(r)=r+a r^3,
keeping s,z fixed. Its derivative at r=0 is one, so it is invertible
locally. Since f is odd, transverse polynomial parity and reflection
X(r,s,-z)=R X(r,s,z) are preserved. Set

    X_new(r,s,z)=X_old(f(r),s,z),
    lambda_new(r)=lambda_old(f(r)), p_new(r)=p_old(f(r)).

These describe the identical physical B and pressure. In particular:

    X1_new=X1, X2_new=X2, X3_new=X3+a X1,
    X4_new=X4+2a X2, X5_new=X5+3a X3.

Here the coefficients are the map coefficients; the omitted r^5 term
in f is fixed to zero. The Jacobian J=det(X_r,X_s,X_z) transforms as
J_new=f' J_old(f), so for J=j1 r+j3 r^3+j5 r^5+...

    j1_new=j1, j3_new=j3+4a j1,
    j5_new=j5+6a j3+3a^2 j1.

The one-form coefficient c=g_sz transforms by composition:

    c1_new=c1, c2_new=c2, c3_new=c3+a c1,
    c4_new=c4+2a c2, c5_new=c5+3a c3.

The pressure derivative coefficients are defined by
p'(r)=P1 r+P3 r^3+... and hence

    P1_new=P1, P3_new=P3+4a P1.

Likewise lam2_new=lam2 and lam4_new=lam4+2a lam2. The free tangent
means satisfy g2_new=g2 and g4_new=g4+2a g2.

For Q=partial_s(g_rs,z-g_sz,r), composition gives Q_new=f' Q_old(f).
Indeed g_rs,new=f' g_rs,old(f), c_new=c_old(f), and f is independent of
s,z. Thus every retained Q coefficient vanishes whenever the necessary
lower radial coefficients vanish. Nonconstant s coefficients of Phi are
precisely the Q equations. The conversion at radial degree n only uses
lower radial equations, whose conservative valid s degrees are larger.
Consequently this transformation preserves finite S5 zeros too.

Since j1!=0, choosing a=-j3/(4j1) sets j3_new=0. This changes no axis
data, P1, or j1 and is a genuine local coordinate normalization. It is
not a reason to claim the residual map is invariant away from its zero
set: the Q coefficients transform triangularly. It does not establish
that any S5 zero exists or extends to a periodic/global field.

This proof applies to the geometrical map. Representation by the
eliminated tower also requires its binormal top-cosine gauge. In the
reflection-planar class all binormal components are odd in z, so this
gauge is automatically preserved by adding lower odd components. The
transformed c_n are embedded by their harmonic labels. The equations
constructing X_n have unique solutions with the given tangent means,
profile data and planar parity at nonzero unit denominators. Therefore
the transformed data give the displayed transformed map.

Implementation validation: passed exact two-prime map and Q checks at K16 and K30 (runs/radial_gauge.txt);
the formula is used by the five-gauge continuation in solve_decimal.py.
