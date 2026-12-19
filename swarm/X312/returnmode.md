# Common magnetic return and a first variation at the circle

**CLAIM, exact arithmetic internally checked.** A possible attack on 24–28 is to use the whole interval of rational transform and force the first sinusoid of [46338eb0](../../knowledge/graph/46338eb0.md) to have a double zero. The following test keeps spatial closure, a common magnetic return and nonzero pressure slope. At one circle the linearized P5 equations admit a nonconstant deformation with a nonzero first pair. It fails **both** the linearized next level and the second harmonic of P5. This is a control for an argument with these data. It gives no actual moving P5 disk.

## One frequency

Use the scaling of [19](../../lean-pressure/statements/PressureRows.md), $l$ arclength of period $2\pi$, $K=k^2$, $n=2$ on the whole disk, $I_2=2$. Then the magnetic curves of $\partial_l+nR$ all close together, with identity return on the transverse disk. The actual field has a scalar time change. Nothing here assumes equal times for distinct radii.

Work at $K=1,\sigma=\tau=0$ and zero homogeneous waves. Keep the strength even in the second coordinate $v$ through the degree tested. Let $t$ denote the positive-frequency amplitude, $D_l t=2it$, retaining terms to first order. Set
$$
 K=1+t,\qquad \sigma=0,\qquad
 H_1=Ct(iu+v),\qquad H_3=Dt(u^2+v^2)(iu+v)
$$
with all other waves zero. Here $D$ is a scalar and the $H_j$ are the homogeneous additions to radial transport. Define torsion by Riccati,
$$
 \tau=2-\tfrac K2\{D_l\sigma+2(1+\sigma^2+K^{-2})\}.
$$
Its variation is zero. Taking real parts gives $\delta K=\cos 2l$, $\delta H_1=C(-u\sin 2l+v\cos 2l)$ and $\delta\chi=-2C\sin 2l$. The spatial first variation closes even as a variation of embedded curves. For example take planar curvature proportional to $\sqrt{1+\epsilon\cos 2l}$ with mean one. The normalizing factor changes only in second order. The tangent reverses after $\pi$ by periodicity of curvature and its integral, so position and frame return and small curves remain embedded. This realizes the **axis** to first order, with no assertion about Riccati at the next order.

The base and first-variation equations through P5 have the following triangular solution. The letter $r$ in [the output](returnmode.txt) denotes the real component of a frequency and $i$ there denotes its imaginary component.

| Equations in order | Solved constants | Pivots |
|---|---|---|
| $Q_2,Q_3,C_{32}$, base | $b_{02}, I_4,c_{12}$ | $-8/3,-4,2$ |
| Same, first frequency | $b_{20},c_{30},p'$ | $-16,-48,-(2C+255)/48$ |
| $Q_4,C_{42}$ at base and first frequency, $C_{43}$ at first | $D,p'_2,e_{04},e_{22},e_{40}$ | determinant $110592/625$ |

At $2C+255=0$ the residual is $-18591/16$. Otherwise
$$
 p'=-2(4C^2+289C-291)/(2C+255).
$$
All equations vanish identically after the solves. The output gives every constant at $C=1$, where $p'=-4/257$. Thus an identity linear on these variations cannot force $\delta\chi$ to have a double zero.

## Two obstructions within this family

* Extend the same test to P6. The four constant/frequency equations $Q_5,C_{52},C_{53},C_{54}$ leave seven nonzero components before solving, linear in $g_{50},g_{32},g_{14},I_6,p'_4$. The constant coefficient matrix has rank four, with the last column zero. Left-kernel consistency gives three numerators in $C$ of degrees $7,8,8$ with gcd one. This test assumes even strength also at degree five.
* Stay at P5, now at frequency four through second order in amplitude. Allow
  $K=1+t+Ut^2,\ \sigma=-iSt^2,\ H_2=Et^2(i(u^2-v^2)+2uv)$
  and use the exact Riccati substitution to this order. The normalization uses $t$ as the coefficient of the positive Fourier mode, so for a real cosine one takes $t=(\epsilon/2)e^{2il}$ and adds the conjugate. No product involving a negative frequency contributes here. At this order profile changes and corrections to the two index-one waves contribute only to other frequencies. There is no further index-two wave through degree three. The six equations after removing the fixed scalar phases are linear in $U,S,E$. These may be complex. Three augmented minors using $Q_2,Q_3,C_{32}$ and each remaining row have numerators of degree eleven and gcd one. Thus there is no second-order lift of this infinitesimal deformation, even before imposing second-order spatial return.

The only parameter denominator in the two consistency checks is a power of $2C+255$ besides constants. [returnmode.py](returnmode.py) checks this and all gcds twice, once from [Meridian](../X152/meridian.py) and once from [metric flatness](metric.md) and [X87's profile sources](../X87/boozer.py). They use the same test and elimination. This is an internal cross-check. Run `SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 swarm/X312/returnmode.py`.

The test fixes the circular background, parity, the frequency, the ratio of the first variations of $K$ and $\sigma$ and the absence of other first-order modes. A coercive second-variation identity or an identity using more of the actual filling could succeed here. There is no inference of nonlinear rigidity for general amplitudes or other backgrounds.
