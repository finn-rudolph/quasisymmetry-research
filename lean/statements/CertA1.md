# Theorem A's identity A1, by certificate

**Exact source.** M163, Theorem A, first identity, and its $\tau_1$.
[M163, Theorem A](../../swarm/M163/lane/result.md#theorem-a-the-eight-rows-are-four)

> In $\mathcal O\otimes\mathbb Q[\text{constants}]$ the following four identities hold:
> $R_4=\tfrac4t R_3+tc\,R_1-\tau_1R_0$, […] with $\tau_1=-2cd+cu-\tfrac16\delta\omega_G$, […]

The rows ([M146 rows](../../swarm/M146/attach/rows/README.md)): $R_0,\dots,R_7$ are the polynomials `R0_Xi`,
`R1_W12`, `R2_W21`, `R3_H04`, `R4_H13`, … of `swarm/M146/attach/rows/rows_chart.txt`, on the chart
$(t,c,d,a,u,v,\eta)$ with $t,c,d$ inverted (`ti`, `ci`, `di`) and the fourteen constants as symbols.

## The statement

For every choice $k$ of the fourteen constants in $\mathbb C$, in X91's chart ring `ChartRing`
($\mathbb C[t,c,d,a,u,v,\eta,\xi_0,\xi_1,\xi_2]$ modulo $t\xi_0=c\xi_1=d\xi_2=1$):
$$R_4=4\,\xi_0\,R_3+tc\,R_1-\big(-2cd+cu-\tfrac16\delta\omega_G\big)R_0 ,$$
where $\xi_0=1/t$; $R_0,R_1,R_3$ are X91's rows `row k 0`, `row k 1`, `row k 3` (its frozen tables `R0_Xi`,
`R1_W12`, `R3_H04`, specialized at $k$ and mapped to `ChartRing`); $R_4$ is the table `R4_H13` (the row `R4_H13` of
`rows_chart.txt` in X91's table format, `QS/Data/CertA1Table.lean`), specialized and mapped the same way; and
$\delta\omega_G$ is the constant $k_\delta k_{\omega_G}$ (the image of the complex number in `ChartRing`).

This is the source identity at every complex value of the constants: the source's ring is polynomial in the
constants, so the identity there gives this one at each value; the chart ring inverts $c$ and $d$ too, which the
identity does not need.

## Witnesses

None needed beyond the statement: it has no hypothesis but the choice of constants. That `R4_H13` is the row of
`rows_chart.txt` is the generator's check (`lean/gen/cert_a1.py`, input sha256 checked), and the row's table is
compared with that file in the register row of `QS/Data/CertA1Table.lean` (a file of its own, apart from the
check data, so that it can be frozen with the statement: review A4).
