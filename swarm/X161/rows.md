# Five differential consequences used in the proof

The [theorem](theorem.md) uses the longitudinal reconstruction of
[X152 A §1](../X152/axis.md#1-necessary-rows-directly-from-the-embedding).
Use [transfer.raw](../X152/transfer.py) through disk degree four.
This solves for the shape again after including the moving part in
each degree, in both phases. The [complex disk](audit.md#complex-disk)
gives a second implementation. In particular $Q_4$ and $C_{42}$ are
distinct coefficients extracted **after** the same shape solve.
The five inputs here are
$$
      Q_2,\quad C_{32},\quad Q_3,\quad C_{43},\quad Q_4 .
$$
No identity at $C_{42}$ or above level five is assumed for this
calculation. One may thus use all the equations of the brief, but
only these five are needed under the field hypotheses.

The differential ring has $k^{\pm1},n^{\pm1},x$, the free jets
$P_i=D^ip,\ T_i=D^iY$, all profiles through the required degree,
and the cosine and sine of each transported pair as generators.
Here $P_0=p$ is the **shifted** variable, whereas the logarithmic
speed is $P=p-x$. The derivation uses Riccati, $Dk=(p-x)k$,
the next free jet, and $(Da,Db)=mn(-b,a)$ at angular index $m$.
These prescriptions and $D$ of the profiles equal to zero determine
all derivatives used.

[rows.py](rows.py) forms five rows by direct multiplication. The
coefficients in the following formulas are the explicit polynomials
from [X151's lift table](../X151/row_lifts.txt).
$$
 \begin{aligned}
 Q &=Q_2,\\
 C &= C_{32}+\sum_{l=0}^2 \mathrm{CQ}_l D^l Q,\\
 M &= Q_3+\sum_{l=0}^2 \mathrm{MQ}_l D^l Q
                  +\sum_{l=0}^1 \mathrm{MC}_l D^l C_{32}.
 \end{aligned}
$$
For example $C=C_{32}-k^2(D^2+xD-5(x^2+n^2))Q/(8n)$.
For $N$ start with $C_{43}$ and subtract the combinations in
[drop43](../X151/drop43.txt). For $\mathcal B$ start with $Q_4$
and subtract those in [dropQ4](../X151/dropQ4.txt).
In each file, a line starting with "jet $l$" specifies the multiplier
of $D^lQ$. A line starting with one of $Q,C,M$ followed by $l$
ones specifies the multiplier of the $l$th derivative of that row.
Use every such line, including repetitions, skipping other lines.
In the tables $\mathrm{ki}=1/k$, $\nu=n$, $\mathrm{ni}=1/n$.
The code labels $\mathcal B$ by B.

This is a definition by polynomial differential operations. The rows
are necessary regardless of the source of the multipliers. There is
no rank assumption or division by any component that could vanish.
The [comparison](rows.txt) with the reduction by successive
elimination in X152 checks equality including all moving terms.

## Separate disk and derivative check

[compare_disk.py](compare_disk.py) computes both disk recurrences
in [complex_disk.py](complex_disk.py) and in X152. In the complex
engine the two jet lists correspond to $D\log k$ and $\tau-I_2$.
It changes variables by
$$
 P_l=D^l(D\log k+x),\qquad
 T_l=D^l(\tau-I_2+n/k^2).
$$
The check compares the derivations on each active generator, the
six raw polynomials with each choice of axial equation, and the
five longitudinal combinations computed with their respective
derivations. See [the transcript](compare_disk.txt). This is an
internal check of the polynomials, separate from interpreting
their asymptotics.

Run separately from the root.

    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/rows.py
    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/compare_disk.py
