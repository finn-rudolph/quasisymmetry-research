# The quartic homogeneous modes do not change the conclusion

**Proposition R (CLAIM, exact internal checks).** The [smooth
theorem](closed.md) continues to hold if the zero-mean $\beta$
agrees with the particular solution only through **degree three**
and an arbitrary homogeneous solution is allowed at degree four.
The fourth-degree homogeneous part then vanishes as well. This is
a local result under the same flux-average equations as in the
brief. There is no extra shear condition.

Use [X28 H0–H6](../X28/higher_order_reduction.md), arclength and
all other normalizations from [the brief](BRIEF.md). Consider the
first difference from the particular solution, with the angular
mean fixed by the flux gauge. At degree four, E5 gives
$(D+n\partial_\theta)\Delta\beta_4=0$, where $D=d/ds$, $n=\nu$.
All terms involving higher transform coefficients multiply lower
differences. The general solution has the form
$$
 \Delta\beta_4=\varrho^4\sum_{m=2,4}
       (A_m\cos m\theta+B_m\sin m\theta),\qquad
 D(A_m+iB_m)=imn(A_m+iB_m)
$$
with $(u,v)=\varrho(\cos\theta,\sin\theta)$. Both phases are allowed.

This changes none of the first six rows or the reconstruction
through $V_5^*$. In H5 the change to $R_6^*$ is exactly
$\partial_\theta\Delta\beta_4/6$ since $S_0=1$. Write $\delta c_j$
for its coefficients of $u^{4-j}v^j$. The changes to
$C_{52},C_{53},C_{54}$ are respectively $\delta c_2,\delta c_3,
\delta c_4$. H6 gives
$$
 \delta Q_5=4n\delta c_0+D\delta c_1+
            2(-D\log k+n\sigma)\delta c_1 .
$$

## A moving solution

By [Theorem P](level5.md) we are on one of the two explicit
geometries, with $a=n/\omega\in\{1,2\}$, $K=k^2$, $w=Dk$.
The use of X153 is entirely on the **particular** first six rows.
Set
$$
 \xi=K-A,\qquad \eta=-kw/\omega,\qquad
 D(\xi+i\eta)=2i\omega(\xi+i\eta),\qquad
 \xi^2+\eta^2=A^2-1>0.
$$
Thus every phase pair has a unique representation
$$
 A_m+iB_m=(p_m+iq_m)(\xi+i\eta)^{ma/2},\qquad
 p_m,q_m\in\mathbb R.
$$
Apply the fifteen **unchanged** lower pivots of
[Proposition Q](ellipses.md). Coefficients $[j,l]$ there
refer to $k^j w^l$, $l=0,1$, and must vanish separately.

Direct differentiation gives $\delta C_{52}=-4 B_4$.
With $d=2a$, the coefficients $[2d,0]$ and $[2d-1,1]$ of this
change are respectively
$$
 -4\cdot 2^{d-1}q_4,\qquad 4\cdot 2^{d-1}p_4/\omega .
$$
For example these follow by expanding the $d$th power with
$w^2=\omega^2(2A-K-1/K)$. The unforced $C_{52}$ after substitution
has only $j+l<2d$, verified [directly](quartic_cert.py). Thus
$p_4=q_4=0$. With $z=-B_2/3$ the remaining changes are
$$
 \delta C_{52}=0,\qquad \delta C_{53}=Dz/n,\qquad
 \delta C_{54}=z,\qquad
 \delta Q_5=-8nz+2(a-1)(w/k)Dz/n .
$$
Indeed $\delta c_0=-z$, $\delta c_1=\delta c_3=Dz/n$ and
$D^2z=-4n^2 z$.

**Full speed** ($a=1$). Here $z=\alpha(K-A)+\lambda kw$.
The change to $Q_5[-4,0]$ vanishes and the change to the unscaled
left combination in $K_0$ of Proposition Q is
$$
 -\frac{\omega}{4}\frac{2\alpha}{\omega}
 +\frac{-A\alpha}{2A}+\alpha=0.
$$
Here $D(kw)=2\omega^2(A-K)$ has no $kw$ term. Thus all four
equations and the separate $I_2=0$ test used there are unchanged.
The same certificate excludes this family.

**Half speed** ($a=2$). Now use only $C_{52}$ at level six.
Put $r=I_2/\omega-A$ and $S=A(r^2+13)-10r$. Then
$$
 C_{52}[4,0]=-\tfrac23\omega^3(S\omega^2-2).
$$
So $S\ne0$ and $\omega^2=2/S$. In the three residuals
$$
 Q_3[0,0],\qquad C_{42}[0,0],\qquad Q_4[-2,0]
$$
substitute $I_2=\omega(A+r)$ and clear denominators in $A,\omega$.
Divide respectively by $\omega^2,\omega,\omega^2$, leaving even
powers, and substitute $2/S$ for $\omega^2$. Remove only nonzero
rational factors and factors of $A,A-1,A+1,S$ in the numerators.
The resulting three polynomials $f,g,h$ have bidegrees
$(3,5),(4,7),(3,6)$ in $A,r$ and are printed in
[the transcript](quartic_half.txt).

The two Sylvester determinants $\mathrm{Res}_r(g,f)$ and
$\mathrm{Res}_r(h,f)$, after removing factors of $A,A-1,A+1$,
have degrees $34,26$ in $A$. A Bézout combination gives
$36A^2+25$, impossible over the reals. The two determinant
identities are checked at respectively $42,34$ integer points
against degree bounds $41,33$ using the fixed sizes $12,11$.
Both checks include any leading coefficient drops. The Bézout
identity is checked by multiplication. This gives a second route
even to the unforced half-speed exclusion.

## Constant data and higher degrees

By [X85](../X85/constant_curvature.md) constant curvature gives
constant torsion and tilt at level five. Then all particular
coefficients and all reconstructed lower shapes in the Frenet
frame are constant. In particular the **unforced** $C_{54}$ is
constant. Its change is the value of $\partial_\theta\Delta\beta_4/6$
at $(u,v)=(0,1)$. Each nonzero phase pair contributes
a sinusoid of nonzero amplitude and distinct frequency $|mn|$.
No such sum is constant on an interval. This proves the last
assertion on degree four.

More generally, on constant data a first homogeneous difference
at any degree $j\ge2$ would change the coefficient of $v^j$ in
$R_{j+2}^*$ by
$\partial_\theta\Delta\beta_j(0,1)/(j+2)$. This coefficient is
required to vanish by H6. H3–H6 recursively give constant
particular shapes at every lower order in the Frenet frame. The
same frequency argument excludes the first difference. Hence in
an all-orders hierarchy under Proposition R the entire $\beta$
series is particular in the chosen gauge. This uses the
constant-data argument of [S6](../../rounds/R22/strategy/strategy.tex#L839),
[reviewed by Q5](../../rounds/R22/strategy/REVIEW.md#L93).

## Periodic implication and scope

For periodic data of length $\mathcal L$, put
$\theta_0=n\mathcal L/(2\pi)$. If $\theta_0$ is irrational or has
reduced denominator at least four, the first three degrees are
automatically particular by E5. In fact [the period
restriction](periodic.md) already forces constant curvature
through level five in this case. The above argument then kills
higher homogeneous terms as they enter. For smaller denominators,
any exception to the circle conclusion must have a first active
nonzero mode at degree at most three. This argument leaves those
early modes open. Compare [X152](../X152/axis.md) for a different
result allowing earlier modes on a prescribed class of geometries
with constant rational phase speed. Nothing here treats a flat
defect invisible to the Taylor series.

## Reproduction

From repository root run
~~~sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/quartic_cert.py
~~~
[Driver](quartic_cert.py) · [half-speed elimination](quartic_half.py)
· [transcript](quartic_cert.txt). The driver inserts both phases of
both harmonics into the sources before running the original
recurrence. It checks the unchanged lower rows, compares all 300
coefficients at zero amplitudes to the unforced rows, computes the
four changes, and reruns both exclusions. The elimination alone can
be replayed with [quartic_half.py](quartic_half.py).

[ellipse_audit.py](ellipse_audit.py) also reconstructs the
particular shapes with the M23/X31 recurrence. It checks the
four forced equations by E1 and E2, solving for a free binormal
coefficient, and checks E5 on the new modes.
[Transcript](ellipse_audit.txt).

