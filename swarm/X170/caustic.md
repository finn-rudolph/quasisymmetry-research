# A shear test for translated planar magnetic loops

**CLAIM, internal proof.** Consider alternative (2) of [rational.md](rational.md), including $J=1$, with nonconstant normal translation speed $v$. At nonzero shear the real range of $v$ must lie in a **bounded** component of the regular set described below. Each simple, single endpoint of that component fixes a ratio of pressure derivative to shear by (3). In particular the case of strictly convex planar loops with just two simple critical radii about the planar pivot is impossible, including all the circular cases. The result uses physical translations along the instantaneous plane normal. It does not hold by simply varying a pressure or pitch profile in isolation.

## 1. The one real variable

Use [return.md](return.md). Since $J=1$ we can take the primitive phase or its negative as the angle $\tau$ increasing along a magnetic line, with $x$ the line label. Thus $h=0$ in the phase notation of that note, $c=-I\ne0$. Indeed $x=\epsilon u+\mathrm{const}$ for $\epsilon=\pm1$, since the primitive generator advances $x$ at unit speed up to sign and $x$ is constant along the flow. Also $\tau$ is a function of magnetic time only and $I=\epsilon A$. Use planar arclength $s_1$ increasing along the magnetic field, unit tangent $T$, $m=e_3\times T$, and signed curvature $T'=\kappa m$. Here primes mean arclength derivatives. Put
$$
    \omega=k\,a\cdot R_0 e_3,\qquad
    \alpha=\omega\,r\cdot T,\qquad
    \gamma=e_3\cdot(k R_0^{-1}a\times r),\qquad
    f=1/|B|^2=\omega^2(r\cdot m)^2/A^2.
$$
The last formula follows from (5) of rational.md. The transverse projection of $X_u$ in the body frame is $\alpha m+(v+\gamma)e_3$. Write $w$ for a formal real value of $v$ and define
$$
 C^2=\alpha^2+(w+\gamma)^2,\qquad
 \ell^2=f/C^2,\qquad
 a_{\rm nor}=\epsilon\kappa(w+\gamma)/C,\qquad
 d=\frac{\alpha'(w+\gamma)-\alpha\gamma'}{C^2}.                    \tag{1}
$$
Indeed $e=\epsilon(\alpha m+(w+\gamma)e_3)/C$ and $N=e\times T$ in that frame. Thus $a_{\rm nor},d$ are precisely the two curvatures in [return.md](return.md). All line means are against $d\tau/(2\pi)=|B|\,ds_1/(2\pi g)$, a fixed smooth positive probability measure independent of $w$.

Let $\mathcal I$ be the component containing the range of $v$ of the complement in $\mathbb R$ of
$$
                    \{-\gamma(s_1):\ \alpha(s_1)=0\}.
$$
The set removed is finite by analyticity of the planar magnetic curve and nonconstant radius. Immersion requires the range of $v$ to miss it. Let $W$ denote the mean of $\ell^2$, and $E$ the expectation weighted by $\ell^2/W$. For $P=p'(0)$ in the flux coordinate of return.md and normalized shear $m_*$, that note's (8) says
$$
 \frac{m_*^2}{W}-2m_* E(d)+P^2 c^2 W\operatorname{Var}(f)
     -2P\left[c W\operatorname{Cov}(f,d)+\overline{f\ell a_{\rm nor}}\right]
                        =\mathrm{constant}.                      \tag{2}
$$
All terms are real analytic in $w$ on $\mathcal I$. Since $v$ is nonconstant, (2) holds throughout $\mathcal I$. If the component were unbounded, $W$ would be asymptotic to $\bar f/w^2$ as $|w|\to\infty$, and all terms except the first would be bounded. Hence nonzero shear requires a bounded component.

## 2. An endpoint equation

Let $w_0$ be either endpoint. Suppose exactly one arclength $s_0$ gives $\alpha=0$ there and $\alpha'(s_0)\ne0$. With $f_0=f(s_0)$ define
$$
                 Q(w_0)=\overline{\frac{f(f-f_0)}
                                {\alpha^2+(w_0+\gamma)^2}}.
$$
The apparent singularity is bounded, since $f'=0$ at a zero of $\alpha$ by the formula for $f$. Then
$$
                        \boxed{m_*=P c\, Q(w_0).}                \tag{3}
$$

For details put $z=s_1-s_0$, $\delta=w-w_0$, $a_1=\alpha'(s_0)$ and $g_1=\gamma'(s_0)$. Locally $C^2$ is uniformly comparable with $\delta^2+z^2$ and the numerator of $d$ equals $a_1\delta+O(z^2+|\delta z|)$. It follows by scaling $z=\delta y$ that $W$ is asymptotic to a positive multiple of $1/|\delta|$ and
$$
         \delta E(d)\longrightarrow
          a_1 \frac{\int_{\mathbb R}((a_1y)^2+(1+g_1 y)^2)^{-2}\,dy}
                      {\int_{\mathbb R}((a_1y)^2+(1+g_1 y)^2)^{-1}\,dy}
          =\frac{a_1^2+g_1^2}{2a_1}\ne0 .
$$
The lower-order terms contribute zero in this scaling by the quadratic lower bound. Also
$$
 \overline{\ell^2(f-f_0)}\to Q(w_0),\qquad
 \overline{\ell^2(f-f_0)d}=O(1),\qquad W\operatorname{Var}(f)=O(1).
$$
Use $f-f_0=O(z^2)$ and integrate against (1). The final mean in (2) is $O(1+|\log|\delta||)$ by bounded normal curvature. Now
$$
 W\operatorname{Cov}(f,d)
    =\overline{\ell^2(f-f_0)d}-\overline{\ell^2(f-f_0)}E(d).
$$
Multiplying (2) by $\delta$ gives (3).

At critical pressure even **one** such endpoint is therefore impossible under shear. At arbitrary pressure two such endpoints must give the same nonzero $Q$. For a strictly convex loop with exactly two simple radius extrema the two endpoints must be distinct and single since the component is bounded. Moreover $f$ has its opposite global extrema there: $(r\cdot m)'=-\kappa r\cdot T$, the curvature has one weak sign, and the support $r\cdot m$ has strict sign. Thus the two values of $Q$ have opposite signs. This proves the exclusion. A circle with pivot at its center has constant $f$ and was already excluded. A circle containing the pivot off-center has just the required two simple extrema.

This analytic continuation is only in the one real parameter $w$ of the *surface test*. No extension of the physical field to a singular torus was assumed. Multiple coincidences, degenerate extrema and profiles whose endpoint integrals agree require other arguments.
