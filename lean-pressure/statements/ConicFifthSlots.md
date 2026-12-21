# 19π. Identifying the fifth-row tests on a conic

**Exact source.** [X324, NL1a §§1–3](../../swarm/X324/NL1a.md),
[the ending plan, §2 NL1a](../../rounds/R25/X313_ending/plan.md#2-natural-language-lanes),
[X313, 19π and Π](../../swarm/X313/statements/ProjectedPressureRows.md),
[evaluation](../../swarm/X313/evaluation.md),
[review](../../swarm/X313/REVIEW.md#independent-check-of-19π-and-the-integer-inputs)
and [19](PressureRows.md), [b29712d1](../../knowledge/graph/b29712d1.md).

> On a type 1 or 2 conic subarc with its wave, under P5 and `CompatibleOn`, representations exist whose H, L and B equal explicit polynomials generated into `QS/Data`.

## Representation and tests (D3)

Use [29's smooth real data](PressureP6Rigidity.md#theorem) on a nonempty
connected open interval $J$, possibly the real line. Take any
[conic of type 1 or 2 with its allowed lower wave](ThirdSpeedExclusion.md#conics-and-lower-waves-d1-and-d2).
In particular $K=k^2$, $b=kDk/\omega$, $n=a\omega$ and $Z=K-A-i b$.
Write $Q_5,C_{52},C_{53}$ for the three functions of $l$ defined by
[19's full reconstruction](PressureRows.md#reconstruction-and-equations).
The curl at this degree is divided by six and $Q_5=4n C_{50}$.

For each of those three functions $F$, a representation gives two real polynomials
$p_F,q_F$ such that throughout $J$
$$
 K^{10}F=p_F(K)-b q_F(K).
$$
Thus the coefficients $F[j]$ of $K^j$ and $F[j,1]$ of $K^j b$ are the
coefficients of degree $10+j$ in $p_F$ and $-q_F$, respectively, taken as zero
for $j<-10$.
Here $b^2=2AK-K^2-1$. The representation is unique when it exists.
Indeed $K$ takes infinitely many values on the interval. Squaring a nontrivial
linear relation would make $2AK-K^2-1$ a rational square, impossible at its
two simple roots.

Use the following numbers on the indicated types,
$$
\begin{aligned}
 a=1:\qquad H&=Q_5[-2],\\
 L&=Q_5[0]-2\omega C_{52}[0]+\tfrac43 A\omega C_{52}[1]
     -4A\omega C_{53}[0,1]+\tfrac83(3A^2+1)\omega C_{52}[2],\\
 a=2:\qquad B&=C_{52}[2]-(5A^2+1)C_{52}[4].
\end{aligned}
$$
[29′](PressureP5Rigidity.md) defines Π by requiring their vanishing
on every such subinterval and representation.

## Theorem

Assume [P5](ParticularAlgebraicity.md#arclength-data-for-2023) and
the full [selection rule of 29](PressureP6Rigidity.md#theorem), including
$B_{03}=0$. This permits either sign of $n$, zero pressure slope and a zero
lower wave. Then the three rows admit a representation on $J$ in which the
numbers for that type are equal to the following fixed polynomials evaluated
at the data of the conic.

Use the **raw** polynomials of [X313's evaluation](../../swarm/X313/evaluation.md#a-finite-adjoint),
before any lower equations are used to eliminate coefficients.
In its notation take $V_1=(u,v,0)$ in the frame
$(N_f/k+k\sigma L_f,kL_f,T_f)$. Use [19](PressureRows.md) through
degree four in that frame, with the given lower pair $(U+iV)Z$ in the
radial source. Compute the four forcing polynomials $T,X,d,f$ of
[the evaluation](../../swarm/X313/evaluation.md#why-a-physical-disk-passes).
Apply the stated finite linear functionals, including the factor $1/6$.
Equivalently use [the coefficient algorithm](../../swarm/X313/projection.py)
with the uneliminated parameters. The resulting polynomials have rational
coefficients in $A,\omega,\omega^{-1},U,V,I_2,I_4,j_2,\mathrm{pp},\mathrm{pp2}$
and the strength coefficients of degrees two through four other than $B_{03}$.
Fifth strength, $I_6,j_4,\mathrm{pp4}$ and both quartic pairs are absent from
these polynomials. They remain allowed in the rows under the selection rule.
Indeed, for $m=2,4$ the quartic oscillator divided by $Z^{am/2}$ has zero
derivative, so each quartic is a constant multiple of this power on $J$.

## Witnesses

The [full-speed examples](FullSpeedTest.md#witnesses) and
[half-speed examples](HalfSpeedTest.md#witnesses) satisfy the hypotheses
with zero and nonzero lower wave at each speed. In particular both cases
arise on the whole line, with turns. See [29′](PressureP5Rigidity.md#witnesses)
for the distinct question of satisfying Π.
