# Moment equations for the whole case of zero differential of G

X140, R21. CLAIM pending review. Use (18) of [degenerate.md](degenerate.md)
for a normalized pair, when $W$ is not identically zero in a tube,
as justified in [extremum.md §3](extremum.md). Assume $dG=0$ along
the axis. The equations below include the two possible signs and
zero of the shear $\alpha$. They are the same differentiated traces
and transport as in [mixed.md](mixed.md), keeping a general quadratic
in the right sides. They are useful for [uniqueness](uniqueness.md).
Only (81)–(83) are needed there.

## 1. The equations

Use unit axis speed and the letters $x,y,w,r,E,p,q,S$ of
[moment.md](moment.md), with $\nu=1/w$, $H=2E^2+w^2/16-p^2-q^2$.
In particular $q=y'+2xy$, where the prime denotes arclength
differentiation. Here $a,b,c$ and $A_3,B_3,C_3,D_3$ are **new**
constant coefficients defined by
$$
 \begin{aligned}
 G&=2(aX^2+2bXY+cY^2)+A_3 X^3+B_3 X^2Y+C_3 XY^2+D_3Y^3+O(4),\\
 \Psi&=\alpha X^2/2+P_0 X^3-aX^2 Y-bXY^2-cY^3/3+O(4).
 \end{aligned}
$$
The second expansion follows from (18), up to the central constant.
Use (19),(32) and abbreviate
$$
 M=m^2+\nu^2,\qquad P=a+2bm+cM,\qquad L=b+cm,\qquad K=c\nu .
$$
Thus $L$ is now a coefficient, distinct from the arclength variable.
Write $D,T$ for the physical normal Hessians of $X,Y$ in the Frenet
frame and use
$$
 n=\nu(T_{11}-mD_{11})+\nu^2 q+13m/2 .
$$
The first equations are
$$
 m'=\alpha+2\nu y,\qquad E'=wP/2,\qquad
 \alpha=-2\langle\nu y\rangle.                                   \tag{81}
$$
In particular for $c\ne0$ the quadratic of $G$ is indefinite, since
$P=(a-b^2/c)+c[(m+b/c)^2+\nu^2]$ and $\oint wP=0$.
The transport and the binormal moment give
$$
 n'=6P_0+13\alpha/2-6am-6bm^2-2cm^3-\nu^2(4S+8Ey+2L),           \tag{82}
$$
$$
 \begin{aligned}
 &\nu[-4S''+8(yE')'-8(Lx+Ky)'+6wL]\\
 &\quad=B_3/2+C_3m+3D_3M/2-2Pq+b[-2+2\nu(r+2p)]\\
 &\qquad\qquad+c[n+2\nu m(r+2p)-17m/2+4\nu^2q].                 \tag{83}
 \end{aligned}
$$
For completeness set $R_D=3D_{11}+D_{22}$, $R_T=3T_{11}+T_{22}$.
The unshifted companion is
$$
 \begin{aligned}
 &[27E-4\nu H-\nu(8xE'+2E'')+8\nu(Kx-Ly)]'
     +8\nu y S'-16\nu y^2E'+16\nu y(Lx+Ky)-6K\\
 &=w[3A_3+3m B_3+(M+2m^2) C_3+3m M D_3]/2\\
 &\quad +a(R_D-w)+b(R_T+mR_D+2\nu D_{12}-2wm)
                  +c(mR_T+2\nu T_{12}-m^2 w).                  \tag{84}
 \end{aligned}
$$

## 2. Derivation

The linear parts of $X,Y$ on physical normals $s,t$ are $ks,t/k+mks$.
This gives (81) by (19) and $\Delta G=8E'$ as in mixed.md §1.
In the transport calculation after (32) replace $A_*$ there by
$q'+2y(r+p-w)+2L$. In the right side of that calculation the last
parentheses $3P_0-3bm^2$ become
$$
       3P_0-2am-bm^2-m(a+2bm+cm^2)
$$
by the expansions of $\Psi_X$ and $G/2$. These changes yield (82).

To compute the derivatives of $\Delta G/4$ as in (13), the 12 and
22 entries of $k C_1$ acquire the additions $2L,2K$ from
$D^2(G/2)$. Its 11 entry thus acquires $-2K$ by zero trace.
Consequently for $J=k e_2$, $J_*=e_1/k$ the changed terms in the
traces with $2A,3A^2$ are
$$
 \begin{array}{c|rr}
            &V&U\\ \hline
 D_J&-8(Lx+Ky)&6wL\\
 D_{J_*}&8\nu(Kx-Ly)&-6K .
 \end{array}
$$
In particular
$D_J V=-4S'-3(wy)'+8yE'-8(Lx+Ky)$, giving the left side of (83)
after multiplying $D_J(\Delta G/4)$ by $\nu$. The companion uses
$D_{\rm arc}J_*=A J_*-2e_0+2\nu y J$ and
$$
 \begin{aligned}
 D_{J_*}(\Delta G/4)&=(D_{J_*}V+2V)'-2\nu y D_J V+D_{J_*}U,\\
 D_{J_*}V+2V+9r+3p-6w&=27E-4\nu H-\nu(8xE'+2E'')+8\nu(Kx-Ly),\\
 D_{J_*} U&=3(3r+p-2w)'-6yq-6K .
 \end{aligned}
$$
These are the computations in degenerate.md §2 with the displayed
changes, using $2xp+2yq=r'$ and keeping $E'$.

For the right sides apply the normal Laplacian to the stated cubic
in the linear coordinates plus
$$
       4[aX_1 X_2+b(X_1Y_2+Y_1X_2)+cY_1Y_2],
$$
with $X_2,Y_2$ quadratic. Add $-kD^2G(e_1,Z)$ for each final normal
derivative $D_Z$ to account for the two tangent slots, then divide
by four. For instance the $c$ term for $Z=J$ is
$c[T_{11}+3T_{22}+2mw T_{12}-mw]$. Substitution of
$D_{11}=3w+r-p$, $D_{22}=r+p$, $D_{12}=-q$ and (32) gives precisely
(83) after multiplication by $\nu$. For $Z=J_*$ the same product
rule gives (84).

[axis_moments.py](axis_moments.py) checks (81)–(84) directly by the
scalar Frenet calculation of [mixed.md §3](mixed.md) with this new
quadratic. It checks the energy identity before eliminating $y'$, and
keeps $n,n'$ free when testing the two different cubic residuals.
This chart suffices for a nonround axis. For $y=0$ identically,
$\alpha=0$, $m$ is constant and the extrema of $w$ give a circle
by [uniqueness.md §1](uniqueness.md). The trace derivation itself
is valid without this chart restriction. [Output](axis_moments.txt).
