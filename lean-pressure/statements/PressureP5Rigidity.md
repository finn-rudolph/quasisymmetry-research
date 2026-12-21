# 29′. Interval rigidity from P5 and three local tests

**Exact source.** [X324, NL1a §§2,4](../../swarm/X324/NL1a.md),
[X313, 29′](../../swarm/X313/statements/DefiniteReduction.md#29--local-rigidity),
[test predicate](../../swarm/X313/statements/ProjectedPressureRows.md#test-predicate-π),
[review](../../swarm/X313/REVIEW.md#verdicts-and-scope) and
[X312 review](../../swarm/X312/REVIEW.md#L39). The arclength system and its
case references are those of [29](PressureP6Rigidity.md).

> Given common interval data on $J$, assume P5 and Π. Then $k,\tau,\sigma$ are constant on all of $J$.

## Theorem

Take the smooth real data of [29](PressureP6Rigidity.md#theorem) on a nonempty
connected open interval $J\subseteq\mathbb R$, possibly the real line. Use its
common real profiles, $g>0$, signed $n\ne0$, $B_{03}=0$, and its full selection
rule on the six pairs through degree four. Allow arbitrary pressure jets, including
all zero. Require Riccati and
$$
 Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=0
$$
on all of $J$. This is P5 with all earlier pairs included in
[19's reconstruction](PressureRows.md#reconstruction-and-equations).

Assume also **Π**. On every nonempty connected open subinterval $S\subseteq J$,
including $J$ itself, for every
[conic with its allowed lower wave](ThirdSpeedExclusion.md#conics-and-lower-waves-d1-and-d2)
of type 1 or 2 there, and for every [fifth-row representation](ConicFifthSlots.md)
there, require
[the two numbers $H,L$](FullSpeedTest.md) to vanish in type 1 and
[the number $B$](HalfSpeedTest.md) to vanish in type 2.
This includes zero lower waves. There is no test on type $4/3$.

Then there are three real constants $k_*,\tau_*,\sigma_*$ such that
$(k,\tau,\sigma)=(k_*,\tau_*,\sigma_*)$ throughout $J$.
No closure or spatial realization is assumed.

## Witnesses

Use [both controls of 29](PressureP6Rigidity.md#witnesses) on $\mathbb R$.
Both have the stated smoothness, profile and transport conditions, including
the selection rule.

* The particular [X87 helix](../../swarm/X87/helix.txt) with
  $g=n=k=\tau=\mathrm{pp}=1$, $I_2=2$, $\sigma=0$ and $j_2j_4\ne0$
  satisfies P6, hence P5 and Π. Its constant curvature precludes a
  tested subinterval.
* The [matched X164 example](../../swarm/X164/controls.md#the-two-tests-on-one-conic)
  satisfies P5 with $n>0$, $gn=1/2$, $\mathrm{pp}=0$ and $\mathrm{pp2}\ne0$.
  Everywhere the quadratic pair has positive squared amplitude and both
  quartic pairs have squared amplitude one. On the whole line it is a
  type 1 conic with its allowed lower wave. It admits a fifth-row
  representation there by [19π](ConicFifthSlots.md) and fails Π by
  [23F](FullSpeedTest.md). Its curvature varies, so the constancy
  conclusion fails when Π is dropped.
