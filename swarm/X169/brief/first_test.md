# X169 brief: first tests

Two cheap tests. Each takes under 15 minutes on one core and well under 200 MB.

## 1. M183's referee extension (argument)

See [fibres_check.md](fibres_check.md). I found no gap in the infinite-spectrum step. It is an internal check, so the
extension stays CLAIM. Its scope is M183's harmonic-morphism vacuum class only.

## 2. The first-order gate for pairs in the rapid-spin regime (numerical, float64)

**Why this test.** The pressure examples with one isolated QS torus (X148) and the force-free ones (X144) live in
X144's rapid-spin chart. There M183 §4 (graph [549111d3](../../../knowledge/graph/549111d3.md), ACCEPTED in its formal
scope) reduces two transverse QS circles at first order to the following problem: a complex harmonic
$\mathfrak F=P+\bar N$ on the closed disk with constant modulus on $|z|=1$ and $|z|=r$ and $P'(0)\ne0$. Rational data
force monomials; smooth data are open ([d63ddb2c](../../../knowledge/graph/d63ddb2c.md)). The monomial with
$P'(0)\ne0$ is $cz$, the helically symmetric first-order field. Nonmonomial solutions would be the first sign that this
regime can carry a nonsymmetric pair. Windings that differ on the two circles would mean different helicities.

**Reformulation used.** Write $A=e^{i\Theta}$ on the unit circle, with Fourier coefficients $a_j$. Unimodularity on
$|z|=1$ removes the weights on $-l\le j\le0$. Constant modulus on $|z|=r$ is then equivalent to, for all $l\ge1$,
$$E_l=\sum_{j\ge1}(1-r^{2j})\bigl[a_{j+l}\bar a_j+a_{-j}\bar a_{-j-l}\bigr]=0 .$$
Here $E_l$ is $r^{-l}$ times the $l$-th Fourier coefficient of $|\mathfrak F|^2$ on $|z|=r$. All weights are at most
one, so the rescaled system is not exponentially ill-conditioned. At a monomial $a_w=1$ the linearization in $\Theta$
is diagonal, with multiplier proportional to $r^{|w+l|}-r^{|w-l|}\ne0$. So monomials are isolated, as M183 found
(item 14).

**Run.** [disk_two_circles.py](disk_two_circles.py): $\Theta=w\theta+$ trigonometric polynomial of degree $K$, random
starts, Levenberg–Marquardt on $E_1,\dots,E_L$. Transcript: [disk_two_circles.txt](disk_two_circles.txt) (8 runs,
all exit 0; `SW_MEM_GB=1 SW_THREADS=1`).

| $r$ | $w$ | $K$ | $L$ | starts | outcome |
|---|---|---|---|---|---|
| 0.5 | 1 | 12 | 6 | 6 | **positive control**: all 6 reach nonmonomial zeros, residual $10^{-12}$–$10^{-15}$ |
| 0.5 | 1 | 12 | 12 | 8 | best $1.7\cdot10^{-7}$, all with $\lvert a_1\rvert\le 6\cdot10^{-2}$ and inner modulus far from constant |
| 0.5 | 1 | 12 | 24 | 10 | no zero; nonmonomial floor $\ge6\cdot10^{-2}$ |
| 0.3 | 1 | 12 | 24 | 10 | no zero; floor $\ge6\cdot10^{-2}$ |
| 0.8 | 1 | 12 | 24 | 10 | no zero; floor $\ge4.8\cdot10^{-3}$ |
| 0.5 | −1 | 12 | 24 | 10 | no zero; floor $\ge3.2\cdot10^{-2}$ |
| 0.5 | 2 | 12 | 24 | 10 | no zero; floor $\ge5.7\cdot10^{-2}$ |
| 0.5 | 1 | 20 | 40 | 5 | no zero; floor $\ge1.9\cdot10^{-2}$ |

**What it shows.** The optimizer does find nonmonomial zeros when the truncation has fewer equations than unknowns.
Near-zeros exist at $L=K$, but with $P'(0)\approx0$ and an inner modulus that is not constant, so they come from the
truncation. They disappear as soon as more modes are imposed. No starting point produced a nonmonomial solution,
or a change of winding between the circles, that persists. This agrees with M183's rational result and its float
searches.

**Evidence level: numerical exploration, heuristic.** It samples a region of $\Theta$ space. It excludes nothing,
in particular not solutions with slowly decaying $\Theta$ or large amplitude. The $w=0$ case is not in the transcript:
an earlier exploratory sweep stopped at its time limit before that case printed.

**Consequence for the lane.** In the only regime that has pressure examples, a pair apparently needs the symmetric
first-order field $cz$. The selection of two circles would then happen at second or higher order, and there the
inner circle adds a full trace condition at every time frequency. Do not plan a construction that relies on a
nonmonomial first-order disk map without first settling d63ddb2c.
