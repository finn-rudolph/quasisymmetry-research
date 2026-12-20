# The return obstruction from the embedded surface

**CLAIM. Proposition 15.** In [Theorem Q](trace.md) take an analytic field with all lines closed in a collar of a regular torus $S$ and pressure constant on each of the supplied tori. Use $B$ also for its recovered tangent trace on $S$. Assume the primitive period $T$ in magnetic time is constant on $S$, automatic at nonconstant pressure by [G §1](commuting.md). Let $n$ denote the outward unit normal, and put
$$
          \mathrm{II}(V,W)=n\cdot\nabla_V W\qquad (V,W\in TS).
$$
Take any positive surface function $f$ with $\operatorname{div}_S(f B)=0$. Use the minimizer $\xi$ in [Q (3)](trace.md) at the initial point of each orbit and its transported values $\xi_t=P_t^{-T}\xi$, with $P_t=d\Phi_t|_{TS}$ for the magnetic flow. Form
$$
        \mathcal K=\int_0^T f\,\mathrm{II}(B,\xi_t^\sharp)\,dt.       \tag{1}
$$
This is an orbit function. Its zero set depends **only on the tangent trace and the embedded torus**, independently of the supplied torus spacing. The same applies with the inward normal if just the zero test is needed.

An ambient isometry preserving $S$, the strength on it, and the unoriented orbit class is a symmetry of the analytic field up to the corresponding sign on the common connected domain containing $S$, if **any** orbit has $\mathcal K\ne0$. At constant pressure no test is needed. A rotational scalar trace on a torus of revolution with this nonvanishing gives a rotation commuting with the field on the connected analytic domain. This needs no assumption of symmetry of the pressure, period or total pressure away from the torus. At nonconstant pressure the rotation preserves the supplied filling, by constancy of pressure on its regular leaves, density of levels with nonzero pressure derivative, and continuity through the axis.

## 1. Radial return formula

We may assume nonconstant pressure. For a supplied outward-increasing defining coordinate $x$ with $S$ at zero, identify the levels smoothly with $S$ using the flow of $\nabla x/|\nabla x|^2$. The normal velocity is $f n$ where $f=1/|\nabla x|$ initially. Indeed $\operatorname{div}_S(f B)=0$ by solenoidality and tangency on all levels. Any other such $f$ has ratio constant along each orbit. Since $P_T$ is identity on tangent vectors by constancy of $T$ on $S$, the minimizer transported along the orbit is periodic and is the minimizer based at any new initial point by a shift of the integral. This verifies the asserted independence and also provides a way to compute $f$ along a line by a scalar linear ODE with any positive initial value.

Write $C$ for the derivative at zero of the magnetic vector fields pulled back to $S$ by the identifications, $g$ for the induced metric and primes for $x$ derivatives. On $S$ the derivative of the metric is $g'=-2f\,\mathrm{II}$. Differentiating $Q=p+|B|^2/2$ and using $\nabla Q=\nabla_B B$ gives
$$
        p'+B\cdot C-f\,\mathrm{II}(B,B)=f\,\mathrm{II}(B,B).
$$
The covector
$$
              \eta=C^\flat-2f\,\mathrm{II}(B,\cdot)
$$
is the derivative of the closed tangent magnetic one-forms. Thus $d_S\eta=0$ and $\eta(B)=-p'$ is constant on the torus, so $\mathcal L_B\eta=0$.

The primitive time return is the identity on the fixed surface for every member of this family, with period $T(x)$ by G §1. Differentiating this identity at $x=0$ by variation of constants yields
$$
                   \int_0^T P_t^{-1} C(\Phi_t)\,dt=-T' B .
$$
Pair with the initial minimizing covector. Since $\mathcal H(\xi,\cdot)=\Theta\,(\cdot)(B)$ in the notation of Q (3), the transported $\eta$ contributes $-\Theta p'$. Hence
$$
                     T'-\Theta p'=-2\mathcal K .                     \tag{2}
$$
If the field and the appropriately signed isometric copy differ, Q (5) forces the left side to be zero at every orbit. This remains true when $p'=0$ since $T'$ must then also vanish. This proves the proposition.

Equation (2) also applies without an isometry. For a transverse angular torus the generator $Y$ with period $2\pi$ fixes $f$ up to a single scalar by $f|B\times Y|=\mathrm{const}$ from the contravariant form. Thus (2) requires the orbit function $\mathcal K$, computed with this normalization, to be an affine function of $\Theta$ with two scalar coefficients independent of the orbit. These coefficients recover the first period and pressure derivatives in that normalization if $\Theta$ is nonconstant.

## 2. Formula for rotational data

On an embedded torus of revolution assume a rotational trace with both speeds nonzero, including a transverse angular QA torus at finite nonzero transform by [X170 transverse](../X170/transverse.md). In meridional arclength $l$ oriented along the flow let $e_l$ be the meridian tangent and write
$$
 B=v(l)e_l+\ell e_\phi/r,\quad v>0,\quad \ell=\text{constant},
 \quad k=n\cdot\partial_l e_l,\quad n_r=n\cdot e_r,\quad f=1/(rv).
$$
Here $r$ is cylindrical radius, constancy of $\ell$ follows by closedness on the surface, and $f$ satisfies the divergence equation. Using $Y=R=r e_\phi$ in Q (6), the transported minimizing covector pairs with $B,R$ to give $1,c$ respectively, where
$$
      c=\frac{\ell\int (r^2 v^2)^{-1}dt}{\int F/(r^2v^2)\,dt},
      \qquad F=v^2+\ell^2/r^2 .
$$
In the orthonormal frame $e_l,e_\phi$ its dual vector has components $(1-c\ell/r^2)/v,c/r$. The principal normal curvatures in this frame are $k,-n_r/r$. Therefore
$$
      \mathcal K=\int f\left[(1-c\ell/r^2)k-c\ell\,n_r/r^3\right]dt.  \tag{3}
$$
All integrals are over a primitive orbit or, for the zero test, over one meridian with $dt=dl/v$.

For instance if the section is a circle of radius $a$ centered at radius $R_0>a$ and $f$ constant, choose the inward normal and put $t_*=\ell f$, $d=\sqrt{R_0^2-a^2}$. Then $c\ell=t_*^2 R_0 d/(1+t_*^2)$ and (3) per meridian is
$$
               2\pi f^2(R_0-c\ell R_0^2/d^3).
$$
Indeed $r=R_0+a\cos\theta$, $k=1/a$, $n_r=-\cos\theta$, $dt=f r a\,d\theta$, and the integrals of $1/r$ and $1/r^2$ in $\theta$ are $2\pi/d$ and $2\pi R_0/d^3$. Thus the zero test is exceptional exactly at $|t_*|a/d=1$, one azimuthal turn in absolute value per meridian. These are formal trace data. No existence of a nonsymmetric continuation, or even of a continuation, follows from the vanishing criterion.
