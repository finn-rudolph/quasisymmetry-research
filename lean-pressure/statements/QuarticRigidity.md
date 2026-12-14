# 23. Rigidity through level six with quartic transport

**Exact source.** [Companion 23](../../rounds/R24/formalization/companions.md#the-definite-disk),
[b2332274](../../knowledge/graph/b2332274.md),
[121e6f10](../../knowledge/graph/121e6f10.md),
[X85, constant curvature, lines 1–84](../../swarm/X85/constant_curvature.md#L1)
and [review, verdict 1](../../swarm/X85/REVIEW.md#verdicts),
X151 [Q](../../swarm/X151/ellipses.md),
[R, lines 1–151](../../swarm/X151/quartic.md#L1),
[closed, lines 31–96](../../swarm/X151/closed.md#L31)
and [review §§1, 5–6](../../swarm/X151/REVIEW.md#L47).

> On every connected smooth arc P6 forces k,tau,sigma constant and any
> transported degree-four terms to vanish, allowing both phases of harmonics 2 and 4.

## Theorem

Use the smooth real [arclength data and conventions of 20](ParticularAlgebraicity.md)
on a nonempty connected open interval $U$. Suppose the first three
degrees are particular. In degree four allow the centered addition
$$
 H_4=\rho^4\sum_{m=2,4}
   (a_{4m}(l)\cos(m\theta)+b_{4m}(l)\sin(m\theta)),\qquad
 D(a_{4m}+i b_{4m})=imn(a_{4m}+i b_{4m}),
$$
where $(u,v)=\rho(\cos\theta,\sin\theta)$. Retain both real phases
and arbitrary transform coefficients $j_2,j_4$, including when
both modes are present. Use [19's full reconstruction and mean
equations](PressureRows.md) with this addition. Assume P6 on $U$,
that is, Riccati and
$$
 Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=C_{52}=C_{53}=C_{54}=Q_5=0 .
$$

Then $k,\tau,\sigma$ are constant on $U$ and
$a_{42}=b_{42}=a_{44}=b_{44}=0$ there. This covers constant curvature
from the outset as well as the possible moving geometries of
[22](ParticularConics.md). No pressure sign, rational plateau,
period or spatial closure is assumed. In particular the conclusion
allows constant nonzero torsion on an open arc.

## Witnesses

* There are particular P6 data on the real line with
  $k=\tau=n=\mathrm{pp}=1$, $\sigma=0$, $I_2=2$ and
  $j_2j_4\ne0$. See [X87's helical test](../../swarm/X87/helix.txt)
  and [its derivation](../../swarm/X87/controls.py).
* At P5 there are moving data on the real line with degrees one
  through three particular, $j_2j_4\ne0$ and **both** quartic
  pairs of squared amplitude one. For example use
  [22's first witness](ParticularConics.md#witnesses) with the
  [M23 shear](../../swarm/M23/theorem.md#L174)
  $j_2=n(1-2AI_2^2)/4\ne0$, choose $j_4=1$ and take
  $a_{4m}+i b_{4m}=e^{imnl}$. These additions first affect P6.
  This is a test of the local equations before the last four rows.
