# Geometry of the obstruction

## Coordinates from the potential

Write $Xf=X\cdot\nabla f$. Where $W\ne0$, the functions $(t,f,j)=(\chi,F,G)$ are coordinates, with oriented volume density $1/W$. By definition $ut=1$ and $uf=uj=0$. Thus
$$
u=\partial_t,\qquad B=f\partial_t+j\partial_f+H\partial_j.
$$
The exact equations $T=D=0$ say $\partial_t H=\partial_t W=0$. In these coordinates $[u,B]=0$ follows immediately. Harmonicity of $\chi$ is $\operatorname{div} B=0$, so
$$
\partial_f(j/W)+\partial_j(H/W)=0.
$$
Consequently one can choose a local flux function $\psi(f,j)$ with $\psi_j=j/W$ and $\psi_f=-H/W$. At the axis-type point $B=u$, so $j=H=0$ and $d\psi=0$. This construction works in formal power series because $W(0)$ is a unit.

There is a simple geometric meaning for the strain. Since $B$ is a gradient and $u\cdot B=1$,
$$
[u,B]=-(Du+Du^{\mathsf T})B=-2S_u B.
$$
Also $\operatorname{div}u=-D/W^2$. Thus under the exact equations $S_u$ annihilates $B$ and has trace zero. At the origin the half-turn symmetry makes $xz$ the only possible nonzero off-diagonal pair after one imposes $S_uB=0$, and makes all diagonal entries zero. In particular $S_{u,xz}=-s_0$. The problem asks whether a nonzero transverse strain of this type can survive every finite prolongation.

## Why formal solutions over larger ordered fields matter

Fix real $h,g,s$ with $gs\ne0$. Nonemptiness of every $J_L(h,g,s)$ is equivalent to existence of a formal solution over some real closed extension of $\mathbb R$, with these same three parameters. Indeed, take a nonprincipal ultrapower of $\mathbb R$ and a sequence of stage-$L$ jets. A fixed coefficient has a representative in the sequence after padding each polynomial by zeros. Every fixed-degree equation holds eventually and hence holds in the ultrapower. Rational expressions in $u$ can be interpreted in formal series since $W(0)=2g$. Conversely, every finite subsystem of equations and inequalities realized in a real closed extension is realized in $\mathbb R$ by quantifier elimination for real closed fields. This avoids assuming that the finite nonempty fibers have compatible real representatives or that a formal solution converges.

## An exact family on the excluded plane

For every $g\ne0$ and every $h$, an explicit harmonic potential realizes $J_L(h,g,0)$ for all $L$. Put
$$
\nu=g/2-h,\quad q=\sqrt{1+\nu^2},\quad R=q^{-2},\quad a=(0,\nu,-1)/q.
$$
Use cylindrical coordinates $(\rho,\Theta,Z)$ about the oriented line $Re_x+\mathbb R a$. Take $Z=0$ at $Re_x$, and choose the local angle near the origin with $\Theta=0$ on the ray in direction $-e_x$. The Killing field
$$
K=e_y+(0,\nu,-1)\times(x,y,z)=q\partial_\Theta+(\nu/q)\partial_Z
$$
satisfies $K(0)=e_y$. Define
$$
\chi=(\nu/q)Z+\Theta/q^3-\frac{g}{2q^3}\log(\rho/R)\left(Z-\nu\Theta/q^2\right).
$$
The three functions $Z,\Theta,\log\rho$ are harmonic near the origin. The gradient of $\log\rho$ is perpendicular to both $\nabla Z$ and $\nabla\Theta$, so the product in this formula is harmonic as well. The half-turn negates $Z$ and $\Theta$ while preserving $\rho$. Directly, $K\chi=1$. Since $K$ is Killing, $[K,B]=0$, $KF=0$, and $KG=0$.

On the symmetry line $\rho=R-x$, and the angular unit vector is $e_\Theta=(0,1,\nu)/q$. Differentiating gives
$$
B(0)=\frac{\nu}{q}a+\frac{1}{q}e_\Theta=e_y,\qquad
\partial_xB(0)=q e_\Theta+\frac{g}{2q}(a-\nu e_\Theta)=e_y-h e_z.
$$
Thus $\nabla F(0)=2e_x$. Differentiating $KF=0$ gives $\nabla^2 F\,K=DK\,\nabla F$ because $DK$ is skew. Using $K(0)=B(0)$ yields
$$
\nabla G(0)=(DK+\nabla^2\chi)\nabla F(0)=-2(\nu+h)e_z=-g e_z.
$$
Hence $W(0)=2g$. The equations $K\chi=1$ and $KF=KG=0$ now identify $u=K$. Its strain vanishes and the determinant conditions hold identically. Taylor truncation to each degree $L$ preserves harmonicity, the prescribed parameters and every condition of nominal stage at most $L$.
