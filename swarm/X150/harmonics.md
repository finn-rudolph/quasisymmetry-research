# Nonzero mixed forcing at every multiple of the selected crossing

**CLAIM.** At the limiting cylinder of [matching.md](matching.md), the analog of its source $C$ in (7) is nontrivial for **every** positive integer wave number. This file proves the statement by continuation in the cylinder radius. [multiple.md](multiple.md) uses it to solve simultaneous forced crossings at nonzero shear.

## 1. The coefficient problem

Use $b=1$, $f=(1+r^2)^{-1}$, $p'=0$, $J=fH$, $U,Z,W,D$ as in [value.md](value.md). Fix $m\ge1$. Use a pure positive bending harmonic and one infinitesimal wave with axial frequency $n=-2m$. We work with the following finite coefficients in two formal variables $d,\mu$.

* The base section at degree zero is $r e_r$. Use the section metric factor $l=1+d(x_1+i x_2)$ in the axial direction. The pure bend coefficients of degree $i=1,\ldots,m$ have indices $(i,0)$. Here $i$ as a degree is an integer, while the $i$ in complex expressions denotes the imaginary unit.
* Keep only terms linear in $\mu$. The coefficient of $\mu d^s$ has indices $(m+s,-2m)$ for $0\le s\le m$. At $s=0$ take the nonzero regular homogeneous wave with these indices. The bend and all lower mixed modes $s<m$ solve the regular bulk equations. One can impose their required traces as explained in multiple.md, but this lemma allows arbitrary regular homogeneous constants.
* At the final mode $s=m$, impose just the tangential equation and $J_{m,\mathrm{wave}}=0$, where this subscript denotes the coefficient of $\mu d^m$. By (1) of value.md the tangential equation here is $W_{m,\mathrm{wave}}=0$. Denote the resulting coefficient of $\partial_\theta Z-U'$ by $C_m$.

These equations give exactly the linear contribution of a new waveform harmonic to its first possible crossing after $m$ bends. Indeed $x_1$ in the real bend metric is the sum of the two complex polarizations $(x_1\pm i x_2)/2$, shifting the meridional index by $\pm1$. To increase the index by $m$ in $m$ steps only the positive shifts enter. The factor $1/2$ per bend is immaterial. Real conjugates cannot enter this coefficient. Complex calculations below are identities of finite Taylor coefficients.

For the final particular solution, start with zero radial displacement and eliminate the tangential displacement. This gives a regular Cartesian correction as in matching.md §3. By (3) there an additional radial displacement times $r$, denoted by $y$, adds $2 y/(1+r^2)$ to $J_{m,\mathrm{wave}}$ after tangential elimination. The existing coefficient is a Cartesian scalar of index $2m$, hence $r^{2m}$ times an even analytic function, so there is a unique regular correction setting it to zero. The new $C_m$ is $r^{2m+1}$ times an even analytic function. In fact it is minus the polar coefficient of the two-form $d B^\flat$ against the two section directions, carrying a factor $r$. All coefficients continue analytically to every real $r>0$. At lower steps this follows from regular linear equations there since $j+n\ne0$, and at the final mode only algebraic operations and derivatives are used. All continuations are of finite coefficients about the cylinder. They require no finite-bend map at large radius.

We show $C_m\not\equiv0$. Suppose it vanishes on an interval, hence on the whole positive axis. In label coordinates every retained coefficient then obeys the **stronger** force-free equation
\[
                    \operatorname{curl}B=2 f(r) B .              \tag{25}
\]
Indeed $\partial_\theta Z-U'$ already vanishes in every nonconstant lower mode by $p'=0$ and (1) of value.md. At order zero $U=r^2 f$ and $U'=2r f^2$. Thus the $dr\wedge d\theta$ coefficient of $dB^\flat$ is $2r f^2$. The others follow by the tangential equation and $W_{jn}=(1+n/j)U_{jn}$, yielding $dB^\flat=2r f^2 dr\wedge(d\theta-dt)$. This is (25) by the flux formula.

## 2. The base section at large radius

In this proof $O_*(r^a)$ allows an unspecified finite power of $\log r$ and the same type of bound after any fixed number of Euler derivatives $r\partial_r$. In the first bending order the power is at most one and is displayed where needed. For the base map $x^0(r,\theta)$, its coefficient at order $i\ge1$ is
\[
 [x^0]_i=O_*(r^{i+1}),\qquad
 [x^0]_1\cdot e_r=e^{i\theta}\big(-\tfrac12 r^2\log r+O(r^2)\big).
                                                                    \tag{26}
\]
Here and below the angular factors are suppressed in bounds. For degree one use $X_b'=-(1+r^2)/r-E_0(1+r^2)^2/r^3$ in matching.md, with $E_0=\log r+O(1)$. Its tangential component follows from (3).

For higher degrees observe that $W-U=B\cdot X_t=f l^2/J$ in the base, since $x^0$ is independent of $t$. Tangential closure forces $J=l^2$ in these positive degrees. Assume the estimates up to degree $i-1$. With the new displacement initially zero, known products in $J,l^2$ are $O_*(r^i)$ by the determinant formula. Solving $J=l^2$ with zero new radial part requires tangential displacement $O_*(r^{i+1})$ because its multiplier on the real amplitude $z$ in (3) is $-i/r$ with $i$ here the degree. With this particular correction $U=O_*(r^i)$ and $Z=O_*(r^{i-1})$ in degree $i$ by the dot products. Thus the radial residual $f(\partial_\theta Z-U')$ has size $O_*(r^{i-3})$. The homogeneous tangential elimination for the remaining radial amplitude $x_i$ gives
\[
        (r^3 f^2 x_i')'-(i^2-1)r f^2 x_i=O_*(r^{i-2}).
\]
In $\log r$ this is the constant-coefficient Euler equation with exponents $1\pm i$ (both real, $i$ the degree), plus exponentially decreasing coefficient perturbations and forcing $O_*(r^{i+1})$. Dividing the first-order system by $r^{i+1}$ leaves a bounded forward semigroup for its constant part, an integrable perturbation and polynomial forcing in $\log r$. Variation of constants and Gronwall give a polynomial bound, then the equation bounds all Euler derivatives. This proves (26) by (3).

Let $(\rho,\beta)$ be Eulerian section polar coordinates. The base map in these coordinates satisfies
\[
         [\rho]_i=O_*(r^{i+1}),\qquad [\beta-\theta]_i=O_*(r^i).
\]
The first $\rho$ correction is the radial term in (26). The inverse map has the same estimates with $r,\rho$ exchanged. These facts follow by finite series substitution, each radial derivative of a base coefficient costing one power of the radius. In the Eulerian orthonormal frame the base field $B^0$, multiplier $\alpha=2f(r)$ and gradient of the inverse label satisfy
\[
 [B^0]_i=O_*(\rho^{i-1}),\quad [\alpha]_i=O_*(\rho^{i-2}),\quad
 [\nabla r]_i=O_*(\rho^i) .                                    \tag{27}
\]
These follow from $B^0=f DX^0/J^0$ and $J^0=l^2$ in labels. For $i=1$ the log powers in all these estimates are at most one. Derivatives of the base strength square in labels have bounds $[\partial_r |B^0|^2]_i=O_*(r^{i-3})$ and $[\partial_\theta |B^0|^2]_i=O_*(r^{i-2})$, the latter vanishing at degree zero.

## 3. The wave and the size of the Eulerian corrections

Let $N=2m$, $\mathcal B(r)=e^{Nr}r^{-1/2}$, and $D_s(r)=r^{2s}(\log r)^s$ for $r>2$. Write $b_1$ for the Eulerian first variation in $\mu$ of the **field**, unrelated to the pitch, with orthonormal components $(u,v,w)$ and degree-$s$ coefficients $b_s^{\rm E}=(u_s,v_s,w_s)$. Use the base chart for label compositions. Decompose the Lagrangian section variation into $x^0_r\xi+x^0_\theta\eta$. Write $\Delta$ for variation at fixed labels. The following equations are identities at retained degrees:
\[
 \begin{split}
   (b_1\cdot\nabla r)\circ x^0&=(f/J^0)D\xi,\\
   (b_1\cdot\nabla(\theta-t))\circ x^0&=(f/J^0)D\eta,\\
   \Delta J&=-(J^0)^2\big[(b_1^t\circ x^0)+
                         (\xi\partial_r+\eta\partial_\theta)(f/J^0)\big]/f .
 \end{split}                                                     \tag{28}
\]
Here $b_1^t=w/l$ and the gradients use the inverse base chart. The first two follow by varying the invariants $r,\theta-t$, whose Eulerian variations in the base chart are $-\xi,-\eta$. The third follows by varying the time component. At $s<m$, $D$ has multiplier $i(s-m)\ne0$ on the wave.

At degree zero of the wave
\[
          u_0(r)\sim c_0\mathcal B(r),\qquad c_0\ne0             \tag{29}
\]
after removal of the Fourier character, with the $h$-th ordinary derivative asymptotic to $N^h c_0\mathcal B$ for each fixed $h$. Indeed $u_0=-i m f y/r$ by (28). The regular homogeneous equation (4) for $y$ has $F=rf^2/(1+4r^2)$ and $V_m=V_1+(m^2-1)f^2/r>0$ where $V_1$ is the fundamental wave potential. Thus $y$ may be chosen positive increasing. The equation for $z=\sqrt F y$ is $z''=(N^2+O(r^{-2}))z$ with rational coefficients. Its solutions have a basis asymptotic to $e^{\pm Nr}$ with the corresponding derivative estimates. For example solve for the decreasing solution $e^{-Nr}h$ by integrating $h''-2N h'=O(r^{-2}) h$ from infinity with $h\to1$. The two integrations have kernel bounded by $1/(2N)$ against the integrable perturbation, a contraction on a sufficiently remote ray. Reduction of order gives the increasing solution, and the differential equation gives all fixed higher derivatives. The decreasing solution cannot yield our increasing $y$. Since $F\sim r^{-5}/4$, (29) follows. The other components are $O(\mathcal B)$ with fixed ordinary derivatives. This follows also from the Eulerian field variation $[B^0,\text{displacement}]-(\operatorname{div}\text{displacement}) B^0$ at the cylinder. In particular the axial component is $-f' y/r-f(y'-m z_w)/r$ where $z_w$ is the tangential amplitude from (3). It is $O(\mathcal B)$, and the first curl component of (25) gives the same for $v_0$.

The key estimate, to be proved by induction, is
\[
    b_s^{\rm E}=O\big(\mathcal B(\rho)\rho^{2s}(\log\rho)^{s-1}\big),
                   \qquad 1\le s\le m .                        \tag{30}
\]
For $s<m$ it includes all fixed ordinary radial derivatives. Losing one power of the logarithm relative to $D_s$ is crucial.

Here are the details controlling the multiplier in the curl equation. Suppose (30) holds through $s-1$. A wave coefficient at degree $h<s$, composed with the base map or its inverse at additional degree $j$, gains at most $D_j$ in the bound, and likewise for derivatives if the corresponding wave derivatives are available. In fact Taylor expansion gives a factor $O(r^2\log r)$ for each first radial shift. Any higher shift of degree $i\ge2$ costs $O_*(r^{i+1})$, strictly smaller in powers of $r$ than $r^{2i}$. Angular shifts cost $O_*(r^i)$ and the same holds for the frame changes. This also proves the estimates for differentiated compositions by the chain rule. At degree $s$ the still unknown $b_s^{\rm E}$ enters a composition only unchanged.

By (28), at lower degrees $h<s$,
\[
      \xi_h,\eta_h,\Delta J_h,\Delta W_h=O(r^2 D_h\mathcal B).
                                                                    \tag{31}
\]
The $\xi,\eta$ estimates use $1/f=O(r^2)$ and the nonzero multiplier of $D$. For $\Delta J$ use the last line of (28) with $[f/J^0]_i=O_*(r^{i-2})$. For $\Delta W$ use $W=J |B|^2/f$ and
\[
     \Delta |B|^2=2B^0\cdot(b_1\circ x^0)
                  +(\xi\partial_r+\eta\partial_\theta)|B^0|^2 .    \tag{32}
\]
The base field in that dot product is evaluated at the base map. In particular $[\Delta |B|^2]_h=O(r^{-1}D_h\mathcal B)$ by (27), since the angular derivative has no degree-zero term. These bounds apply with fixed ordinary derivatives for the lower degrees.

For $s<m$, (28) gives $|\xi_s|\le C r^2(|b_s^{\rm E}|+D_s\mathcal B)$. For $s=m$ the same inequality follows instead from (32). Indeed $\Delta J_m=\Delta W_m=0$ by the final prescription. The identity $|B|^2=f W/J$ and (31) give $\Delta |B|_m^2=O(r^{-1}D_m\mathcal B)$, since at least one base degree is positive. In (32) the coefficient of $\eta_m$ is zero, and that of $\xi_m$ is $f'\sim-2r^{-3}$. The unknown field term is $O(r^{-1}|b_m^{\rm E}|)$ and the remaining terms are $O(r^{-1}D_m\mathcal B)$, as required.

In Eulerian variables (25) implies
\[
    \operatorname{curl} b_1=\alpha b_1+g,\qquad
    g=-(2 f'(r)\xi)\circ (x^0)^{-1}\,B^0 .
\]
From the preceding estimates, $|g_s|\le C\rho^{-2}(|b_s^{\rm E}|+D_s\mathcal B)$. This uses (27), $f'=O(r^{-3})$ and the composition bounds on lower terms. In particular the source involving the missing resonant displacement is two powers below the leading field size.

## 4. Eulerian estimate and contradiction

In the physical polar frame let $l=1+d\rho e^{i\beta}$. The divergence and first two curl components are
\[
 \begin{split}
 (\rho l u)_\rho+ (l v)_\beta+\rho w_t&=0,\\
 (l w)_\beta-\rho v_t&=\rho l(\alpha u+g_\rho),\\
 u_t-(l w)_\rho&=l(\alpha v+g_\beta).
 \end{split}                                                       \tag{33}
\]
Here the subscripts on $g$ index orthonormal components. These are the usual orthogonal-coordinate expressions with scale factors $1,\rho,l$, or follow directly by exterior differentiation. At wave degree $s$, divide the first two equations by $\rho$ and move lower-degree terms to the right. Write
\[
       T_s=\mathcal B\rho^{2s-1}(\log \rho)^{s-1}.
\]
After extracting the displayed constant metric coefficients at $d=0$, all terms on the right are $O(T_s+\rho^{-2}|b_s^{\rm E}|)$. Indeed the metric perturbation costs at most $\rho$ on the preceding field and its first derivative. This gives the stated bound even for $s=1$ by (29). Positive-degree multiplier terms use (27). For example the degree-one multiplier times the preceding field is bounded by $O(\rho^{-1}\log\rho)$ times that field. The bound on $g_s$ suffices because $\rho^{-2}D_s\mathcal B=O(T_s)$.

The second equation is algebraic in $v_s$ since $\partial_t=in$, $n=-N$. It gives
\[
       |v_s|\le C(\rho^{-1}|w_s|+\rho^{-2}|u_s|+T_s)
\]
on a sufficiently remote ray by absorbing the $\rho^{-2}|v_s|$ error. Thus $P_s=(u_s,w_s)^t$ satisfies
\[
    P_s'=\begin{pmatrix}-1/\rho&-in\\ in&0\end{pmatrix}P_s
                          +O(\rho^{-2}|P_s|+T_s).
\]
The matrix is Hermitian with largest eigenvalue $N-1/(2\rho)+O(\rho^{-2})$. Consequently
\[
     (|P_s|/\mathcal B)'\le C\rho^{-2}|P_s|/\mathcal B
                               +C\rho^{2s-1}(\log \rho)^{s-1}.
\]
Integration proves (30). For $s<m$ the differentiated bounds follow recursively from (33). More explicitly (28) expresses the current-degree part of $g_s$ as a linear combination of the field components with rational $O(\rho^{-2})$ coefficients, since $D$ has nonzero multiplier. The remaining part uses only lower degrees with the derivative bounds above. The algebraic elimination of $v_s$ thus divides by a nonzero constant plus $O(\rho^{-2})$ with bounded derivatives of its reciprocal. Differentiating the resulting two ODEs and the algebraic formula gives the required bounds at every fixed order. This completes the induction.

Finally consider the first equation in (28) at $s=m$. Its resonant content is the vanishing of
\[
              [ J^0 (b_1\cdot\nabla r)\circ x^0 ]_m ,
\]
since $D$ has zero multiplier on the right after multiplication by $J^0$. The sole term of order $D_m(r)\mathcal B(r)$ in that coefficient is
\[
      \frac{X_b(r)^m}{m!}\partial_r^m u_0(r)
       \sim \frac{(-N/2)^m c_0}{m!}D_m(r)\mathcal B(r)
\]
with the common Fourier character omitted. Indeed this uses $m$ first radial shifts in the composition. A higher radial shift, an angular shift or any positive-degree factor from $J^0$, the frame or $\nabla r$ loses a power of the radius by (26)–(27). A positive wave degree loses at least one logarithm by (30). The zeroth gradient is just the radial unit vector. Thus the nonzero leading term cannot vanish. This contradicts (25) and proves $C_m\not\equiv0$.

The estimates compare finite coefficients on the positive real axis. The frequency is fixed throughout the proof for each $m$. There is no uniform estimate in $m$ and no assertion that the continued section series converges at any bend.
