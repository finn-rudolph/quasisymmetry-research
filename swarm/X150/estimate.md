# An estimate through all rational crossings at a fixed shear

**CLAIM.** The linearized cylinder equations on the **inner disk** admit an a priori estimate with finite loss of derivatives on smooth solutions, at a fixed sufficiently small decreasing shear in the original family. The number of Fourier modes is unrestricted. There is no assertion of surjectivity. This estimate will allow testing actual equilibria without expansions in a parameter in [finite.md](finite.md).

## 1. Setting

Use the units of [matching.md](matching.md), and fix
\[
  b_*=1-\eta(r^2-a_*^2),\qquad f_*=(1+r^2 b_*^2)^{-1}
\]
on the simple stress root from [original.md](original.md), with $\eta>0$ sufficiently small and **fixed**. The center pitch may be rational. Consider smooth even profiles $b,f$ and radii $a$ close to $b_*,f_*,a_*$, with
\[
 b(a)=1,\quad -b'/r\asymp\eta,\qquad
 p_c'=-ff'-2r b^2 f^2-r^2 b f(bf)',\quad -p_c'/r^3\asymp\eta.       \tag{59}
\]
Require closeness also of these last two quotients to their starred values in smooth norms. For example take the same functional prescription $f=(1+r^2 b^2)^{-1}$ and vary the decreasing pitch profile. Only finitely many norms will be used. Uniformity means on a sufficiently small such neighborhood, which may depend on $\eta$. Variable disks may be compared in $r/a$. The pressure $p_c$ in (59) is the one balancing the **reference cylinder**.

Take a smooth Cartesian section displacement $u$ of period $\pi$ in $t$, with zero joint angular mean of its two polar components at each radius. Also set its axial-time mean to zero at the center in Cartesian components, removing the two constant translations. Use the unbent cylinder linearization (1) of [X144](../X144/bending-series.md) at the profiles (59), with these conventions.

* Let $e$ be the resulting transverse force covector in the reference Cartesian section, namely the linearization of the pulled-back physical force. Discard its polar mean. Let $T$ be the nonconstant linearized trace of $S=|B|^2/2$ at $a$ in label angles.
* With $\|u\|_w=\sup_{r\le a,\theta,t}r|u|$, for some $K<\infty$ and $C<\infty$ one has
\[
            \|u\|_w\le C\big(\|e\|_{C^K}+\|T\|_{C^K}\big).       \tag{60}
\]
The trace at $(j,n)=(\pm1,0)$ may be discarded. The same estimate holds for any subset of Fourier indices, summing the solutions only on those indices and using bounds for their data. In particular it applies to the projections used below. Bulk norms use Cartesian section derivatives and $t$. The $C^K$ spaces of periodic functions at the trace use both angles.

Here is a proof. At a mode $\exp(i(j\theta+nt))$ with $j>0$ put $k=-n/j$, $\lambda=b-k$, $A=1+r^2 k^2$, $D=1+r^2 b^2$. Write $x,c$ for the radial and tangential amplitudes of $u$ and $y=rx$. Use conjugation for $j<0$. First subtract the tangential particular displacement
\[
 c_e=-e_\theta/(f^2 D_j),\quad
 D_j=j^2/r^2+n^2,\qquad
 P_e=i(j/r-nrb)e_\theta/D_j .
\]
Its radial force is $-2i n f^2 b c_e-P_e'$ and its strength trace is $P_e(a)$. The remainder solves
\[
 \begin{split}
   -(F y')'+V_j y&=g,\\
   -F y'+f^2(2b\lambda/A-b^2)y&=T_{jn}-P_e(a)=t_0\quad(r=a),\\
   F&=r f^2\lambda^2/A,\qquad
   c-c_e=\frac{i}{j A}\big[(1+r^2 b k)y'-2r b k y\big].
 \end{split}                                                     \tag{61}
\]
Here $g$ is the negative remaining radial force, $-e_r-2i n f^2 b c_e-P_e'$. These expressions follow from the linear force equations or (3),(4) of matching.md. The potential from (4) can be written as
\[
 \begin{split}
 V_j/f^2={}&\left(\frac{j^2}r-\frac{4rb^2}{A D}\right)\lambda^2
  -\frac{4rb k^2}{A^2}\lambda+
    \frac{2(1+r^2bk)b'}{A D}\lambda
  +\frac{2b(b-2\lambda/A)}{D f^2}p_c' .                        \tag{62}
 \end{split}
\]
This follows by substituting (59). For $j=0,n\ne0$, the same subtraction works, and use
\[
 F=f^2/r,\quad V=(n^2 f^2-2bf(r(bf)'+2bf))/r,
 \quad c-c_e=i b(2x-y')/n,
\]
with trace $-Fy'-f^2 b^2 y$.

We use scalar estimates with data size $B_{jn}$ bounding $|t_0|$, $\sup r|c_e|$ and the following forcing bounds. Put $N=1+j+|n|$ for $j\ge0$.
For $j$ sufficiently large take $|g|\le B_{jn}r^5$. For $j$ in a fixed bounded range and $|n|$ large take $|g|\le B_{jn}/r$. These sizes have
\[
            B_{jn}\le C_s N^{-s}(\|e\|_{C^{K_s}}+\|T\|_{C^{K_s}})   \tag{63}
\]
for any fixed $s$, with some finite $K_s$. Indeed for large $j$ the polar components of a smooth Cartesian covector and their radial derivatives of orders $l=0,1$ are bounded by $C r^{5-l}$ times its Cartesian norm of order 5 by Taylor's formula. Polar indices of a Cartesian polynomial of degree below 5 have absolute value at most 5. Arbitrary inverse powers of $N$ follow by applying angular and time derivatives before this estimate, since $\partial_\theta$ is a smooth rotation generator and differentiating the polar frame is just a constant matrix operation. The rational multipliers for $c_e,P_e$ and their first radial derivatives lose at most fixed powers of $N$, using $D_j^{-1}=r^2/(j^2+n^2 r^2)$ for $j>0$. The $j=0$ formulas have no $j/r$ numerator. This proves (63).

## 2. Large $j$ and bounded $k$

Fix a sufficiently large constant $K_0$ and suppose $|k|\le K_0$. Constants in this section may depend on it. Away from a narrow interval around a crossing we will have
\[
 V_j\ge c j^2\lambda^2/r,\qquad
 |V_j|\le C j^2\lambda^2/r,\qquad
         -(F(r^2)')'+V_j r^2\ge c j^2\lambda^2 r\ge c_1 r^5.   \tag{64}
\]
Here and below the last positive constant may depend on $\eta$. To check these bounds, after multiplication by $r/f^2$ the terms in (62) beyond $j^2\lambda^2$ have absolute value at most
\[
             C(\lambda^2+r^2|\lambda|+\eta r^4).
\]
Also $|(F(r^2)')'|/r\le C(\lambda^2+\eta r^2|\lambda|)$. Thus it suffices that
\[
                     j|\lambda|\ge B_0\sqrt\eta\, r^2           \tag{65}
\]
for $B_0$ large enough and $j$ sufficiently large at the fixed $\eta$. The constants before this choice can be fixed uniformly for all small $\eta$, using (59) with the quotients divided by $\eta$ in fixed bounded positive ranges. For $k<1$ we have $j\lambda\ge1$ by the integer gap at the trace, so (65) holds for small $\eta$. For $k\ge b(0)$ we have $|\lambda|\ge c\eta r^2$, which suffices at large $j$.

For $1\le k<b(0)$ let $c_0\in(0,a]$ be its crossing, and set $z=j(r-c_0)/c_0$. Then $|\lambda|\asymp\eta |r^2-c_0^2|$. Outside $|z|<R$ on the disk, (65) holds with $R$ a large constant depending on $\eta$ alone and $j\ge 2R$. Indeed if $r\le2c_0$ use $|r^2-c_0^2|\ge c_0|r-c_0|$, and for larger $r$ use $|r^2-c_0^2|\ge 3r^2/4$. Increase the large-$j$ threshold whenever needed in what follows.

**Inside this interval** smoothness alone bounds the displacement. Set $y=c_0^2 Y(z)$ and divide the radial equation by $c_0^5$. With $\partial_r=(j/c_0)\partial_z$ it becomes
\[
       -(z^2 G Y_z)_z+D_0 Y=q,\qquad
       G=\frac{j^2 F}{c_0^5 z^2},\quad D_0=V_j/c_0^3,\quad q=g/c_0^5.   \tag{66}
\]
On $|z|\le R$ intersected with the disk, $G$ is bounded above and below by strictly positive constants, $G,D_0$ have uniformly bounded first derivatives, and $|q|\le C B_{jn}$. Indeed $r/c_0=1+z/j$ is bounded above and away from zero and
\[
 \frac{j\lambda}{c_0^2 z}
   =\int_0^1\frac{b'(c_0(1+t z/j))}{c_0}\,dt .
\]
Use (59),(62) to bound each term, including $p_c'/c_0^3$. At zero
\[
  \frac{D_0(0)}{G(0)}
       =\frac{2k^2 p_c'(c_0)}{c_0 f(c_0)^2 b'(c_0)^2}
\]
lies in a compact subinterval of $(-\infty,0)$. With $Y_1=zY_z$ the system for $(Y,Y_1)$ has the form $z\,dU/dz=A_0 U+O(z) U+(0,-q/G)^t$. Both eigenvalues of $A_0$ have negative real part by the indicial polynomial $d(d+1)-D_0(0)/G(0)$. The uniform exponential bound $\|e^{s A_0}\|\le C e^{-\alpha s}$ for $s\ge0$ follows from the two-by-two formula, allowing a smaller $\alpha$ to cover a repeated root. In $\log |z|$, integrate this stable system from $-\infty$ using boundedness of the smooth solution for each mode. The perturbation on $|z|\le z_0$ costs at most $C z_0/\alpha$ times the supremum, which can be absorbed. Ordinary continuation on $z_0\le|z|\le R$ on either available side now gives
\[
                |Y|+|zY_z|\le C B_{jn}.
\]
To bound $Y_z$ itself when estimating $c$, include $\sup |g'|/r^4$ in $B_{jn}$, which still satisfies (63) by one extra derivative. The same argument applied after subtracting $U(0)$ bounds $|U-U(0)|\le C B_{jn}|z|$ since $q$ is uniformly Lipschitz with this constant. Thus $|y|\le C B_{jn} r^2$, $|y'|\le C B_{jn}j r$ in the crossing interval. These estimates remain uniform for crossings arbitrarily close to the axis.

**Outside the crossing interval** use $\phi=r^2$ as a comparison function by (64). Wherever the endpoint $a$ needs the boundary condition, the trace of $\phi$ divided by $f^2\phi$ there is
\[
         (2b\lambda-2\lambda^2)/A-b^2\le -b^2/2 .
\]
Consequently $|y|\le C B_{jn}r^2$ on all remaining intervals. Indeed a positive maximum of $y/\phi$ larger than this bound cannot occur at the axis by smoothness ($y=O(r^j)$ for fixed $j$), at the crossing cuts by the previous bound, in the interior by (64), or at $a$ by the sign of the outward derivative there. Apply this to each real component and its negative. The argument also covers the case without any crossing.

For a derivative bound use a one-sided interval of length $\rho=c_2 r/j$ adjacent to a given $r$, staying inside the disk with radii comparable to $r$. For a sufficiently small fixed $c_2$, (65) with $B_0/2$ still holds there and $|\lambda|$ is comparable to its value at $r$ by $|b'|\le C\eta r$. Thus $F$ is comparable throughout and
\[
      |(Fy')'|\le C B_{jn} j^2\lambda^2 r .
\]
At some point $|y'|\le C B_{jn}r^2/\rho$ by the mean value theorem, separately for real and imaginary parts. Integrating the last inequality proves $|y'|\le C B_{jn} j r$ at the given point. Formula (61) controls $r|c|$ as required.

## 3. The remaining modes

For $j>0$, $|k|>K_0$, (62) gives $V_j\asymp f^2 j^2 k^2/r$ uniformly by choosing $K_0$ large. Indeed $r^2 k^2/A\le1$, $r^2/A\le k^{-2}$, $r$ is bounded, and after multiplying by $r$ the last three terms of (62) are at most $C(1+|k|)$. Now use the constant comparison function $1$, whose strength trace is strictly negative uniformly for large $|k|$ at $a$. Since $y(0)=0$, the maximum argument gives $|y|\le C B_{jn}$. This only uses $|g|\le C B_{jn}/r$. The same proof works for $j=0$ and $|n|$ large with $V\asymp n^2/r$. To bound the derivative use $\rho=c_2 r/N$. For $j>0$, $F\asymp r k^2/A$, $|(Fy')'|\le C B_{jn} j^2 k^2/r$, and $j^2 A\le C N^2$. For $j=0$ use $F\asymp1/r$ and $|(Fy')'|\le C B_{jn}n^2/r$. Thus $r|y'|\le C B_{jn} N$ in both cases by the same local argument. The tangential formulas give $r|c|\le C B_{jn}N$, since $(1+r^2 b k)/A$ and $rbk/A$ stay bounded.

Only finitely many modes remain with $\eta$ fixed. For these modes $k=b(0)$ is excluded by the threshold choice detailed below and shrinking the neighborhood. A crossing in the disk at the base either remains strictly inside it or has $k=1$ and stays exactly at $a$. Modes without a crossing stay without one. All regular homogeneous solutions for the latter modes have nonzero trace response, except for translations, by [original.md §4](original.md) and continuity. We recall the finite-mode estimates to make the regularity assumption precise.

At zero subtracting $c_e$ leaves $g=O(r^{j+1})$ for $j>0$. The leading polar terms of $e$ are $r^{j-1}(A_0,i A_0)$, and differentiating $P_e$ cancels the leading radial term. For $j=0$, $g=O(r)$. These bounds cost finitely many Cartesian derivatives at each fixed mode, by Taylor's formula. Write $y=r^l v$ with $l=j$ if $j>0$, $l=2$ if $j=0$. After division by the leading coefficient and removal of this power, the regular equation has the form
\[
               v''+\frac{d+O(r^2)}r v'+O(1)v=O(B_{jn}),
\]
where $d=2j+1$ for $j>0$ and $d=3$ for $j=0$. Here take $B_{jn}$ to include the just described finite norms and the forcing through one derivative off zero. Multiplication by the integrating factor comparable to $r^d$ and integration from zero bound $v,v'$ on a small interval by $C(|v(0)|+B_{jn})$, and give uniqueness and continuous dependence for prescribed $v(0)$ by the same integral equation. Ordinary continuation reaches the trace or an interior comparison point. For $j=1,n=0$, the normalization at the center sets $v(0)=0$, since only this polar pair contributes to the mean Cartesian translation at zero. For other noncrossing modes the nonzero response gives $|v(0)|\le C B_{jn}$.

If the mode has a crossing, the estimate in §2 in a fixed small neighborhood of that crossing holds by the same stable two-by-two system. Its indicial ratio is strictly negative there. Continue to the interior comparison point and, where needed, to the trace on the outside. Matching the value and derivative at the comparison point bounds $|v(0)|$ since the regular homogeneous vector of value and derivative is nonzero there by uniqueness. The estimates are uniform in a neighborhood for the finite list. This only tests solutions already smooth at their crossings.

Combining these bounds with (63) for $s=5$ and summing the absolutely convergent series proves (60). The proof used no lower arithmetic bound on how close a high mode can be to resonance at the axis. The trace was used at a **fixed rational pitch**. The integer gap for $k<1$ and the quantitative pressure behavior in (59) are relevant hypotheses.

## 4. Why no center-pitch exception is needed

One can choose the large-$j$ threshold of §2 to be $C_0/\sqrt\eta$ rounded upward, for a constant independent of small $\eta$. In (65) the relative error from $r^2|\lambda|$ is at most $1/(j B_0\sqrt\eta)$ and that from $\eta r^4$ is at most $1/B_0^2$. The remaining error from $\lambda^2$ has relative size $O(j^{-2})$. For $k\ge b(0)$ use $|\lambda|\ge c\eta r^2$, and in the crossing case one can take $R=C_1/\sqrt\eta$ with $C_1$ fixed. Thus a sufficiently large $C_0$ works throughout. Constants in the estimates inside $|z|\le R$ may still depend arbitrarily on $\eta$. If $k=b_*(0)=1+\eta a_*^2$, the integer gap forces $j\ge1/(\eta a_*^2)$, exceeding that threshold at sufficiently small $\eta$. No finite remaining mode then has this equality, which justifies the assertion in §3.
