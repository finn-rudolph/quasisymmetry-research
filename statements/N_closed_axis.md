# Quasisymmetric vacuum fields along a closed axis: the sign of h_F

*Motivation (one sentence, not part of the statement):* the statement below says that no exactly quasisymmetric
vacuum magnetic field has nested flux tori around a closed magnetic axis, written as an inequality for one Taylor
coefficient at the axis.

Everything is real and real-analytic. $\det(a,b,c)=a\cdot(b\times c)$.

**QS germs.** Let $\Gamma\subset\mathbb R^3$ be a closed embedded curve and $V$ an open neighbourhood of $\Gamma$. A
**QS germ along $\Gamma$** is a vector field $B$ on $V$ with $\nabla\times B=0$, $\nabla\cdot B=0$ (so $B=\nabla\chi$,
$\chi$ harmonic, possibly multivalued around $\Gamma$) such that, with
$F=|B|^2,\ G=B\cdot\nabla F,\ H=B\cdot\nabla G,\ W=\det(\nabla F,\nabla G,B)$:
1. $\Gamma$ is an integral curve of $B$, and $|B|=1$ on $\Gamma$;
2. $W\neq0$ on $\Gamma$;
3. there are real-analytic $h,w$ near $(1,0)\in\mathbb R^2$ with $H=h(F,G)$ and $W=w(F,G)$ near $\Gamma$.

**Constants.** At $(F,G)=(1,0)$: $h_F,h_{FF},h_{FFF}$ are the first three derivatives of $h$ in $F$; $\omega_F,\omega_G$
the first and $\ell_{FF},\ell_{FG},\ell_{GG}$ the second derivatives of $\log|w|$.

**Elliptic axis.** The 1-form $(h\,dF-G\,dG)/w$ is closed near $\Gamma$ and vanishes on $\Gamma$, so it is $d\psi$
with $\psi=0$ on $\Gamma$. The axis is **elliptic** if the Hessian of $\psi$ on the normal planes of $\Gamma$ is definite.

**Statement (N$_h$).** For every closed embedded curve $\Gamma$ and every QS germ along $\Gamma$: $h_F\ge0$.

**Objects along the axis.** $s$ is arclength in the direction of $B$, $T=\gamma'$. $N\to\Gamma$ is the normal bundle
with inner product $\langle\cdot,\cdot\rangle$, area form $\omega(a,b)=\det(a,b,T)$ and normal connection $\nabla$.
$k=T'$ is the curvature vector, $\kappa=|k|$, $\tau=\omega(k,\nabla k)/|k|^2$ the torsion. $M$ is the Hessian of
$\chi$ on $\Gamma$ restricted to the normal planes, a symmetric trace-free endomorphism of $N$, and $D=\nabla+M$, a
connection on $N$. Points near $\Gamma$ are $\gamma(s)+\xi$, $\xi\in N_s$; $f_n(s,\cdot)$ is the homogeneous part of
degree $n$ in $\xi$ of a function $f$, a polynomial on $N_s$. $\mathcal D$ is the derivation of fibrewise polynomials
induced by $D$: $\mathcal D\langle p,\xi\rangle=\langle Dp,\xi\rangle$, extended by the Leibniz rule.
**Level $n$** ($n\ge2$) is the set of conditions $(H-h(F,G))_m=0$ for $m\le n-1$ and $(W-w(F,G))_m=0$ for
$m\le n-2$, with $h,w$ expanded at $(1,0)$. A QS germ satisfies every level. The constants of level 2 are $h_F$ and
$W|_\Gamma$, of level 3 $h_{FF},\omega_F,\omega_G$, of level 4 $h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG}$.
