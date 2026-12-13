# Two tests at a purely poloidal join

**CLAIM, internally checked by hand.** The first test treats an actual
smooth join with extra hypotheses. The second tests all nonzero Fourier
modes of the strain system on a rotational reference collar with pairing
identically zero. Neither gives the general continuation theorem.

Use [S6's conventions](../../../rounds/R22/strategy/strategy.tex#L55).
Near the join $w\ne0$, so use $\Psi$ with $\nabla\Psi=B\times K$.
Write $b=|B|$, $T=B/b$, $\rho$ for distance to the rotation line and
$R=\partial_\phi$ for the given rotation. Orient $K=R$ on the known
side. On the joining torus $A=B\cdot K=0$ and $B$ runs around the
closed meridians of this torus of revolution. Here $\rho>0$ since the
action is free. All jets there agree with the rotational side.

## 1. A simple zero with a curved meridian

Suppose $A'(\Psi_0)\ne0$ and the meridian has everywhere positive
curvature magnitude. Then the following argument gives $K=R$ on a
collar across the join. In fact it suffices to have a point of positive
curvature where $T(\rho T\log b/\kappa)\ne0$.

**Return and defect.** The return of $B$ to a chosen $K$ circle after
one circuit in the quotient is a translation in the $K$ angle because
$[B,K]=0$. Transversality gives a smooth local lift $\delta(\Psi)$ of
its angle taking value zero at the join. Choose the initial circles
smoothly by flowing a transverse section under $K$. On the known side,
$B\phi=A/\rho^2$, so in meridional arclength
$$
 \delta(\Psi)=A(\Psi)\oint
        \frac{d\ell}{\rho^2\sqrt{b^2-A^2/\rho^2}} .
$$
The factor has a smooth positive limit. Consequently $\delta'$ stays
nonzero across the join, irrational returns are dense and the
transported zero-mean defect in $\mathcal L_K B^\flat=-h\,d\Psi$
vanishes throughout this collar. This step works for any **finite**
order zero of $A$ by the same Taylor argument on each punctured side.

**The two coefficients in the strain equations.** Write $N_f,L$ for
the field-line Frenet normal and binormal, $\kappa>0$ for curvature,
$q_f=N_f\cdot\nabla_{N_f}T$ and
$\gamma=-\kappa N_f\cdot[T,L]$ as in
[S6](../../../rounds/R22/strategy/strategy.tex#L486). Since $K$ kills
$p+b^2/2$ and $\nabla(p+b^2/2)=\nabla_B B$,
$$
 K\cdot N_f=-\frac{A}{b\kappa}T\log b .
$$
Taking the $N_f$ component of $[T,K]=0$ gives an exact factorization
on the patch $K\cdot L\ne0$,
$$
 \gamma=A\,g,\qquad
 g=-\frac{\kappa}{K\cdot L}(T-q_f)
                         \left(\frac{T\log b}{b\kappa}\right).
$$
On the joining torus $K\cdot L=\pm\rho$ and
$q_f=-T\log(b\rho)$ by $\operatorname{div} B=0$ and
$L\cdot\nabla_L T=T\log\rho$. Thus
$$
 g=-\frac{\kappa}{(K\cdot L)b\rho}
                    T\left(\frac{\rho T\log b}{\kappa}\right).
$$
If $\kappa>0$ everywhere and this vanishes identically, then
$T\log b=c\kappa/\rho$ for one constant. Integration forces $c=0$,
contrary to variation of $b$ on the torus. So a patch with $|g|>c_1>0$
exists. The other coefficient $\lambda$ of S6 has imaginary part
$N_f\cdot\nabla_L T+L\cdot\nabla_{N_f}T$. The first summand vanishes
at the join. The second has absolute value $|A'|$ there, by differentiating
the azimuthal component $A/(b\rho)$ on the rotational side and using
$|N_f\Psi|=b\rho$. Hence $|\lambda|$ stays bounded below on a small patch.

**Fourth derivatives.** Put $v=K-R$. It satisfies
$\operatorname{div}v=0$, $(Dv+Dv^\top)B=0$ by the defect step.
The [degree-four calculation](../../../rounds/R22/strategy/strategy.tex#L503)
and [bounded projection](../../../rounds/R22/strategy/REVIEW.md#L113)
give, uniformly across this patch,
$$
 |\nabla^4 v|\le C(1+|\gamma|^{-1})|j^3v|\quad(\gamma\ne0).
$$
Indeed after projection the longitudinal harmonic pair is bounded by
$C|j^3v|$ from $R_3$ since $|\lambda|,\kappa$ are bounded below.
Removing it in $R_2$ costs the same bound. The remaining columns are
$-6\gamma x^2$, $24\kappa\lambda(x+iy)^2$ and its conjugate.
The three unscaled quadratics are independent. Only the first column
costs $1/|\gamma|$. This uses the full $R_2$ row as in
[X79](../../X79/type/two_step.md), without an analyticity assumption.

On the unknown side let $r=|\Psi-\Psi_0|$. Along a smooth transverse
coordinate curve $Y=j^3v$ now satisfies $|\partial_r Y|\le C|Y|/r$.
Integrating from $\epsilon$ to $r$ costs $(r/\epsilon)^C$. All jets
vanish at $r=0$, so $\epsilon\downarrow0$ gives equality on a patch.
Use compactness of the chosen $K$ circle to take a patch containing whole
nearby $K$ circles. Every $B$ line there crosses the chosen circle on
its own torus. Along any line the fields $K,R$ are analytic in magnetic
time by [Q5 §5d](../../../rounds/R22/strategy/REVIEW.md#L129) and
$[B,K]=0$, giving equality on whole tori.

At a zero of order $m>1$, even an estimate losing just $1/|A|$
would give a Grönwall factor $\exp(C\epsilon^{1-m})$, which flatness
alone need not beat. The factorization of $\gamma$ uses the angular
equations and survives a defect. The homogeneous strain estimate
requires its absence.

## 2. All nonzero azimuthal modes on a poloidal reference collar

Take an **exact rotational background** with $A\equiv0$ on a regular
collar. For example in cylindrical coordinates $(\rho,\phi,Z)$ take
$$
 \Psi=(\rho^2-1)^2+\rho^2 Z^2,\qquad
 B=R\times\nabla\Psi/\rho^2,\qquad p=-10\Psi .
$$
Indeed $\Psi_{\rho\rho}-\Psi_\rho/\rho+\Psi_{ZZ}=10\rho^2$, so
$\operatorname{curl}B=10R$ and $B\times R=\nabla\Psi$.
Small positive levels are nested tori, with $b^2=16\Psi$ at $Z=0$
and $b^2=4\Psi+4\Psi^2$ at $\rho=1$. The rotation preserves the leaf
coframe, hence acts as a primitive angular translation. This example
is only a collar control since $B$ vanishes at its central circle.

On any such background test the linear equations for a displacement $v$,
$$
 \operatorname{div}v=0,\qquad (\mathcal L_v g)(B,\cdot)=-h\,d\Psi,
 \qquad Bh=0 ,
$$
where $g$ now denotes the Euclidean metric. For example these follow
by varying the angular generator about $R$ because $\mathcal L_Rg=0$
and the background defect is zero. Keep the defect variation.

Let $E=R/\rho$, $N=T\times E$, $\nabla_T T=kN$, $\nabla_N T=qN$.
Here $k$ is signed and may vanish. Write $t=T\log\rho$, $z=N\log\rho$,
$l=1/(b\rho)$ and $X=lN$, so $X\Psi=1$. Solenoidality gives
$q+t=-T\log b$ and $Tl=lq$, hence $[X,T]=lkT$. For a Fourier
mode $e^{in\phi}$, $n\ne0$, write $v=aT+dN+uR$ and $W=in u$,
suppressing the mode factor. The three strain components and divergence
are exactly
$$
 \begin{aligned}
  Ta&=k d, & TW&=n^2 a/\rho^2, & Th&=0,\\
  Xa&=l(-Td-ka+q d-\rho h), &
  Xd&=-l((q+t)a+z d+W).
 \end{aligned}                                                \tag{1}
$$
Commuting $T$ with $X$ on $W$ and $a$ gives
$$
 \begin{aligned}
  T(XW)&=\frac{n^2 l}{\rho^2}
       \big(-Td-2(k+z)a+q d-\rho h\big),\\
  T^2d&=(k t-Tk)a+k(z-k)d+kW+\rho(T\log b)h .
 \end{aligned}                                                \tag{2}
$$
The second formula uses $Tq-Nk=-k^2-q^2$ from the flat meridional
frame, obtained by applying $[T,N]=-kT-qN$ to the tangent angle.

On each closed meridian set $D=\sup(|a|+|d|)$. Integrate the first
equation of (2) in arclength. After integrating $Td$ by parts the
coefficient of $h$ has magnitude $n^2\oint l/\rho\,d\ell$, so
$|h|\le C D$. From (1), $\operatorname{osc}W\le C n^2 D$.
Multiply the second equation of (2) by $k$ and integrate twice by
parts on the left. This bounds $|\oint k^2 W\,d\ell|\le C D$.
Since $\oint k^2\,d\ell>0$ on the closed curve, even with inflections,
$\sup|W|\le C(1+n^2)D$. Equation (2) bounds $T^2d$, and periodicity
then bounds $Td$ by the same quantity. All constants are uniform on
a sufficiently small compact collar.

Thus (1) gives $\sup(|Xa|+|Xd|)\le C(1+n^2)D$. Transport by $X$
and Grönwall force zero throughout the collar from $a=d=0$ on one
meridian at one flux value. Then $W=h=0$ as well. The calculation
leaves the elementary zero-mode freedom $v=f(\Psi)R$ in the larger
strain system. The actual angular generator has fixed least period.

On this reference the modes separate, so the growing constant costs
nothing for uniqueness. For an actual smooth departure the coefficients
need not be rotational, and adjacent leaves with $A\ne0$ have different
magnetic return. The fixed-mode bound by itself cannot be summed to
give nonlinear continuation.
