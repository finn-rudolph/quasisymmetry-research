# 19′ and 19π · Pressure rows and conditional tests

Draft replacements for [19](../../../lean-pressure/statements/PressureRows.md). All references to homogeneous terms, rows, means and gauges below use its mathematical definitions. Take disk derivatives before extracting homogeneous parts. The letter $\omega$ below is a signed *conic frequency*, distinct from 19's flux profile $\omega_*$.

## Common interval data

Use [29, lines 18–48](../../../lean-pressure/statements/PressureP6Rigidity.md#L18) on a nonempty connected open interval $J$ in normalized arclength, allowing $\mathbb R$. In particular use smooth real $k>0,\tau,\sigma$, $D=d/dl$, constant real profile jets, $g>0,n\ne0,B_{03}=0$, and both real phases in slots $(1,1),(2,2),(3,1),(3,3),(4,2),(4,4)$. Each satisfies $D(a_{jm}+i b_{jm})=imn(a_{jm}+i b_{jm})$. Either all vanish with free transform jets, or $j_2=j_4=0$, $gn=p_*/h$ in lowest terms with $h>0$, and nonzero pairs require $h\mid m$. Pressure coefficients may all vanish.

P5 means 19's Riccati and $Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=0$, with actual earlier waves added to the radial source before each solve. Write $K=k^2,I=I_2,x=-n\sigma,p_d=D\log k+x,Y=\tau-I+n/K,G_c=p_d^2+Y^2$. No assumption about which pairs are absent is included in P5.

## A conic of type a

For $a\in\{1,2,4/3\}$ put $\omega=n/a$. On a nonempty open subinterval $U\subseteq J$, require constants $A>1,l_0\in\mathbb R$ and
$$
 K=A+\sqrt{A^2-1}\cos(2\omega(l-l_0)),\quad
 \sigma=\frac{D\log k}{\omega},\quad
 \tau=I+(1-a)A\omega-\frac{\omega}{K}.
$$
Set $w=Dk,\ b=kw/\omega,\ Z=K-A-i b$. In this definition $b$ is a metric entry. The allowed wave *through degree three* in each type is

| $a$ | slot | complex amplitude $a_{jm}+i b_{jm}$ |
|---|---|---|
| 1 | $(2,2)$ | $(U_0+iV_0)Z$ |
| 2 | $(3,1)$ | $(U_0+iV_0)Z$ |
| $4/3$ | $(3,3)$ | $(U_0+iV_0)Z^2$ |

All other lower pairs vanish. Both constants are real, possibly both zero. Quartics retain the common interval rule. For $a=1,2$ their general form is $(a_m^*+i b_m^*)Z^{am/2}$ with $m=2,4$. Indeed $DZ=2i\omega Z$ and $Z\bar Z=A^2-1$. The $4/3$ type is tested only at P5, so imposes no such representation on the quartics.

## Test predicate Π

For every $U$ and every such representation of type $1$ or $2$, use $[j,e]$ for $[k^jw^e]$, $e=0,1$, in the reconstructed expressions reduced by $w^2=\omega^2(2A-k^2-k^{-2})$. Suppress $e=0$. Require just
$$
\begin{array}{ll}
a=1:& H=Q_5[-4]=0,\\
&L=Q_5[0]-2\omega C_{52}[0]+\tfrac43 A\omega C_{52}[2]
-4A\omega^2 C_{53}[1,1]+\tfrac83(3A^2+1)\omega C_{52}[4]=0,\\
a=2:& B=C_{52}[4]-(5A^2+1)C_{52}[8]=0 .
\end{array}
$$
This specifies the normalization by 19. Equivalently **define** the three numbers using [the direct test on lower shapes](../evaluation.md), with no solved fifth row in the interface. In $K,b$ notation use $[K^{(j-e)/2} b^e]$ divided by $\omega^e$ for each of the slots above.

## 19′ · Producer

For every normalized [17 disk](../../../lean-pressure/statements/DefiniteBoozerDisk.md) in [18's gauges](../../../lean-pressure/statements/RadialTransport.md), there exist the **same** centered transport pairs and common profiles given by 18 with the interval data above on $\mathbb R$, P5 throughout and Π. Curvature, torsion and tilt are the $2\pi g$-periodic functions of 19. The reconstructed displacements through degree four agree with the physical Taylor terms. Retain the two rate identities of 19 lines 32–34. Only $h_2,h_4$ are needed in the tests. Keeping the original jet fields and the higher mean identity is harmless.

Separately retain [19's increment identities](../../../lean-pressure/statements/PressureRows.md#L145) for $j=1,2,3$ on **any** open arclength set for regular abstract data without assuming the rows vanish. The $j=4$ variation may be restricted to the conic calculation in 19π. Neither this utility nor a change of row definitions should require a physical disk.

## 19π · Identification and necessity

On any conic subinterval of type 1 or 2 with these oscillators and the lower reconstruction through degree four, the linear tests in [evaluation.md](../evaluation.md) equal the three numbers of Π, without assuming the tested rows vanish. They are unchanged by erasing the fifth strength, $I_6,j_4$ and both quartic oscillators in the evaluation. The identities of the physical disk on that interval imply the relevant numbers vanish. The latter implication also holds for abstract data with all ten rows.

For the direct physical proof it suffices to have the degree-five Euler and longitudinal equations, degree-four determinant and degree-four undivided disk curl on the given conic, and equality of the earlier shapes. No Taylor or Laurent assertion about the free fifth coefficient is needed. See [derivation](../evaluation.md#why-a-physical-disk-passes). For an initial adapter use 19 intact.

## Witnesses

Retain 19's physical witness and the increment control with either sign of $n$ by the stated oscillator rule (the given $n=-1$ suffices). The moving P5 controls of [29](../../../lean-pressure/statements/PressureP6Rigidity.md#L71) and [26](../../../lean-pressure/statements/CubicFirstExclusion.md#L45) test the antecedents of Π in nonphysical row data. They need not pass the projections.
