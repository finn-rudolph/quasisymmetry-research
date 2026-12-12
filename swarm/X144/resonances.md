# What remains at nonzero shear

This file gives two **CLAIMs** with proofs. The first is an exact scalar range criterion on an annulus in the drift chart of [formal-shear.md](formal-shear.md). The second is a no-continuation test for the **linearized** full system on a periodic cylinder. Neither implies that a nonlinear sheared equilibrium in the curved tube is impossible.

## 1. Infinite conditions away from the specified leaf

Suppose the equations of [radial-shear.md](radial-shear.md) hold exactly on an open annulus at fixed $\gamma\ne0$. Replace $\theta$ by the regular normalized angle $\alpha$ with $\partial_\theta\alpha=k/\langle k\rangle_\theta$, keeping $x,\tau$. In these coordinates the density is $\psi'(x)=\langle k\rangle_\theta$ and the drift in fast-cell notation is
\[
 \partial_\tau+\nu(x)\partial_\alpha,\qquad
 \nu(x)=\frac{\gamma\rho(x)}{R(x)\psi'(x)} .
\]
Thus $\nu(0)=0$, $\nu'(0)=\gamma/C\ne0$. Use the newly computed radial covector coefficient $v$ at fixed $\alpha$. The determinant, covector and force formulas are invariant under this time-independent change, in particular
\[
        (\partial_\tau+\nu\partial_\alpha)Qv=\gamma Qh/R^2.
\]
Take a scalar time harmonic $\exp(i n m\tau)$, $n\ne0$, and angular harmonic $\exp(i j\alpha)$. Exact solvability requires
\[
    h_{nj}(x_*)=0\quad\text{whenever}\quad nm+j\nu(x_*)=0.       \tag{1}
\]
This concerns pressure-active annuli. It follows without any QS hypothesis on their other tori. For every fixed nonzero $n$ there are such points on **both** sides accumulating at the design torus as $|j|\to\infty$. For a fixed harmonic pair with $n\ne0$ there is no such point sufficiently close to the design torus. This distinction explains why a coefficient recursion at $x=0$ does not detect all the conditions.

Here is also a sufficient estimate for the isolated transport equation with smooth right side $F$ of zero time mean. Work on compact intervals $I\subset\operatorname{int} I_+$ inside an interval of invertibility of $x\mapsto z=\nu(x)$. Suppose $F_{nj}(x_*)=0$ at every crossing in $I_+$. For $j=0$ divide by $i n m$. For $j\ne0$ put $z_*=-nm/j$. If $z_*$ belongs to the larger image interval, use
\[
 v_{nj}(z)=\frac{1}{ij}\int_0^1
                  \partial_z F_{nj}(z_*+t(z-z_*))\,dt .
\]
Here the coefficients are written in the $z$ variable. Otherwise divide by $ij(z-z_*)$ on the smaller interval. The gap of the two image boundaries is positive. Hence through any fixed order $l$ on the smaller interval the $C^l$ norm for $j\ne0$ costs at most a constant times $|j|^{-1}$ times the $C^{l+1}$ norm of $F_{nj}$ on the larger interval. The constant in $x$ coordinates can depend on the inverse shear. Fourier summation gives a smooth solution, unique on the smaller open interval in the zero-time-mean class since the complement of each possible crossing is dense for that mode. This estimate describes the lost derivative and the missing range conditions separately.

The conditions are genuine for arbitrary smooth right sides even under the two discrete symmetries. For example take a nonzero positive function away from $x=0$ flat there, such as $\exp(-1/x^2)$, multiplied by
\[
        \sum_{j\equiv 1\pmod 5} e^{-2|j|}\cos(m\tau+j\alpha).
\]
The symmetry angle can be chosen to transform by $\alpha\mapsto\alpha+2\pi/5$ and by $\alpha\mapsto-\alpha$ because $k$ has these symmetries. The time shift in the first operation is $m\tau\mapsto m\tau-2\pi/5$. This function respects both symmetries, has zero time average and zero radial jets at the design torus, and violates (1) arbitrarily close on both sides. Multiplying by $\exp(-1/\gamma^2)$ makes it flat in shear as well. This is a **scalar forcing example**. It does not identify the values of the Fourier coefficients of the unknown geometric solution. In particular the freedom to change the smooth realization by terms flat on the surface remains.

## 2. A test with the full linearized force equation

Consider the product of a disk with a $2\pi$-periodic axial coordinate $z$ in the flat cylindrical metric $dr^2+r^2d\theta^2+dz^2$. This is a model of a section before bending, without the global Euclidean embedding required in the question. Let
\[
 B=r h(r)e_\theta+ f(r)e_z,\quad f>0,\quad b=h/f,\qquad
 p'=-f f'-2r h^2-r^2 h h'.
\]
Here $h$ denotes the azimuthal field component divided by radius, unrelated to the action length. The pressure equation follows by the radial component of $(B\cdot\nabla)B=\nabla(p+|B|^2/2)$. The transform is $b$. Restrict to an annulus with $b\ne0$ and $b'\ne0$.

**Test.** For a perturbation of a smooth nested equilibrium in this fixed flat metric, take a harmonic $e^{i(j\theta+n z)}$ with $j\ne0$. Suppose it meets a surface $r_*$ on this annulus where $n+j b=0$ and $p'(r_*)<0$. Then the variation of the surface displacement and the Eulerian variations of field and pressure of that harmonic vanish on the connected monotone annulus. More generally this holds unless
\[
          \frac{2 b^2 p'}{r f^2(b')^2}\bigg|_{r_*}
                    \in\{d(d+1): d=0,1,2,\ldots\}.              \tag{2}
\]
Here the perturbation is differentiable with smooth spatial derivatives and smooth normal displacement. There is no forcing within this annulus other than through the unknown variations of the equilibrium. No assumption on wall conditions is used.

To prove the test let $\xi$ be the radial displacement, $B_1$ the Eulerian variation of $B$, and $P$ the Eulerian variation of total pressure. Put
\[
 K=(j/r,n),\quad D=|K|^2,\quad q=j h+n f,\quad
 c=(r h'+2h,f').
\]
Write $B_{1a}$ for the pair of orthonormal tangential components. Tangency to displaced surfaces gives $B_{1r}=i q\xi$. Linearizing the momentum equation gives
\[
 P'=-q^2\xi-2h B_{1\theta},\qquad
 K P=q(B_{1a}+c\,\xi).
\]
The curvature of the cylindrical frame contributes both $-2h B_{1\theta}$ and the second copy of $h$ in the first component of $c$. Use also
$(r B_{1r})'/r+i K\cdot B_{1a}=0$ and $K\cdot c=q'+2 j h/r$. On either side of the crossing eliminate $B_{1a}$ and put $y=r\xi$. The result is
\[
 P=-F y'+G y,\qquad
 F=\frac{q^2}{rD},\quad G=\frac{2j h q}{r^2 D},\qquad
 (F y')'=V y,
\]
\[
       V=G'+\frac{q^2-2h(r h'+2h)}{r}
                       +\frac{4 j^2 h^2}{r^3 D}.                \tag{3}
\]
For example, substituting $B_{1\theta}=(j/r)P/q-(r h'+2h)\xi$ into the radial equation gives a $-(G/F)P$ term, which cancels the first derivative term from $G y$ after substitution. The quotient $G^2/F$ extends smoothly as the last term in (3).

At the crossing $q'=j f b'\ne0$. With $t=r-r_*$ we have $F=t^2 F_0(t)$ and
\[
       F_0(0)=\frac{r f^2(b')^2}{1+r^2 b^2},\qquad
       V(r_*)=\frac{2 b^2 p'}{1+r^2 b^2}.
\]
In the second calculation use $G'=2h(h'-b f')/(1+r^2 b^2)$ there and the pressure formula above. If a first nonzero Taylor term of $y$ has degree $d$, (3) forces $d(d+1)F_0(0)=V(r_*)$. Otherwise $y$ is flat. In the latter case the vector $(y,t y')$ obeys $t U'=A(t)U$ with bounded matrix on each side by (3). Growth from $|t_1|$ to a larger $|t_2|$ on the same side costs at most $(|t_2|/|t_1|)^{\sup\|A\|}$ by integration. Flatness and $t_1\to0$ force $U(t_2)=0$. Ordinary uniqueness away from the crossing then proves $y=0$ throughout. Recover $P$ and all the field components by the preceding formulas and smoothness. These in turn give zero pressure variation. This proves the test for smooth data, with no analyticity hypothesis.

## 3. Implication for a high-spin perturbation and next test

One can realize the adverse sign in §2 smoothly through the cylindrical core. For example set $b=m+\delta(r^2-1)$ with small $\delta\ne0$, take $f=(1+r^2 b^2)^{-1}$ and compute $p'$ from equilibrium. Alternatively prescribe $p'=-\eta r$ with $\eta>0$ and solve
\[
 (1+r^2 b^2)(f^2)' + (4r b^2+2r^2 b b')f^2=2\eta r
\]
from any positive value at zero. The second choice guarantees the required pressure sign, with $f^2$ positive by the integrating factor and smooth in $r^2$. In the first choice the sign is that of $b b'$ for $r>0$, so take $\delta<0$ with $b>0$.
For a fixed nonzero fast harmonic $s$, consider modes $n=m(s-j)$ in §2. Their frequency is $q/f=ms+j(b-m)$. For all sufficiently large $|j|$ they cross in any given open annulus about $r=1$. With negative pressure derivative the test kills **every** such sufficiently high mode in a smooth first variation, even if no boundary data are imposed on the inner side. In particular the full nonuniform Fourier tail of (2) of transverse.md cannot simply be prescribed at first variation on such a sheared cylinder. A unit-modulus finite Laurent polynomial can have only one harmonic, as is seen by examining the largest difference frequency in its squared modulus.

This model does not linearize around the actual curved, nonaxisymmetric fields of flat.md. Curvature and couplings can supply inhomogeneous terms in (3). Also at the actual design surface the angular spacing is a flux quantity and need not be the geometric polar angle. The test does rule out an unqualified right inverse on arbitrary high-frequency boundary data about the indicated symmetric cylinders. It suggests measuring the missing compatibility in the **coupled** linear problem, rather than truncating to a fixed band of fast and meridional frequencies. The best next test I see is to prescribe forcing and one trace on a cylinder with a simple crossing, solve (3) from its regular singular point, and compute the resulting trace functional including bending terms. Compare the free phase and profile variations with this functional over the infinite sideband family. The fully curved tube would require control of the mode coupling as well as the simultaneous conditions (1). A further formal expansion at the chosen torus alone will not test these conditions.

