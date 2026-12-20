# Four integer identities for the local route

**Exact, internally checked.** [Generator and checker](certificates.py), [completed run](certificates.txt). This is an optional smaller certificate for the accepted eliminations, including the $4/3$ P5 test. It uses [X312's scalar reconstruction](../X312/curl.py#L181), [regular pivots](../X312/regular.py#L81), [change of variables](../X312/eliminate.py#L14) and the [adjoint](evaluation.md). No $m=5$ solve or fifth curl is invoked here. The alternative [reviewed tests](endings.md) suffice independently of this computation.

## Certificate statement

Let $f_j$ be the primitive necessary polynomials below. For each row the checker constructs integer polynomial multipliers $h_j$ and a positive integer $d$ such that
$$
                  \sum_j h_j f_j=d\,P .
$$
Each $P$ is positive on the stated domain. Thus the original simultaneous zeros are impossible. The coefficient check has no leading-degree or parameter specialization caveat.

| Family | Variables | $P$ | Input lengths | Multiplier lengths | Integer products | Occupied slots before cancellation | Max multiplier or $d$ bits |
|---|---|---|---|---|---:|---:|---:|
| Full, $V=0$ | $R,v,u$ | $1$ | 12,25,11,61 | 80,51,110,22 | 4,787 | 282 | 470 |
| Full, $V=n(1-2AI^2)/4$ | $R,v,u$ | $1$ | 12,25,11,61 | 80,51,110,22 | 4,787 | 282 | 440 |
| Half, both wave choices | $A,r$ | $A^2(A^2-1)^2(36A^2+25)$ | 11,19,21 | 31,16,16 | 981 | 66 | 378 |
| $4/3$, high cubic | $A,r$ | $A^7(A^2-1)^2$ | 11,17,23 | 32,20,16 | 1,060 | 72 | 394 |

These counts, totaling 11,615 products, cover only the last polynomial identities. In Lean check them by sparse integer convolution in a reflected polynomial type with a proved evaluation lemma. Also check the map **from** the disk to each $f_j$. A polynomial certificate with that step omitted would prove only a fact about the displayed inputs.

## Derivation of the inputs

All wave constants below are the $U_0,V_0$ of [19′](statements/ProjectedPressureRows.md). Use $U,V$ for short. Coefficients here are in $K,b$ as in [evaluation.md](evaluation.md), with an omitted second index denoting the even part. Write $b_{ij},c_{ij},e_{ij}$ for degree 2, 3 and 4 strength coefficients. Each lower pivot is a nonzero rational times a Laurent monomial in $A,\omega$. [Regular.pivot](../X312/regular.py#L43) checks this, linearity and the substituted pivot. Use the actual forced earlier shapes.

**Full.** Use the [ten early pivots](../X312/regular.py#L81), which include $Q_3[0,1]$ giving $U=0$. They give $j_2+V=n(1-2AI^2)/4$. Thus $Vj_2=0$ yields the two substitutions above, permitting coincidence. Take $F_*$ the $b/K$ residue of the third vertical coefficient, zero by the P5 pole test. Exclude $I=0$ as in [the size note](evaluation.md#size-and-checks). Use the [six next pivots](../X312/regular.py#L108) on the regular third shape. Keep $D_*=C_{42}[0]$ and $J_*$ the $b/K$ residue at degree four, zero by $H$. Take the regular $L$ after dropping that residue. This explains the different polynomial sizes from the raw X312 resultant proof.

For each of $F_*,D_*,J_*,L$ substitute the chosen $V$. Put $R=A^2,u=AI^2,v=\omega/(AI)$. For a term $A^i\omega^j I^\ell$, record $(2i+j-\ell,j,j+\ell)$, subtract componentwise minima and divide componentwise by $(4,1,2)$ to obtain integral exponents of $R,v,u$. This is multiplication by a common unit, since $A>1,\omega I\ne0$. At conversion and after each remainder strip only numerical content and factors $R,R-1,v,u$. In the stated order take remainders by preceding outputs in graded reverse lexicographic order $R,v,u$. [X312 eliminate](../X312/eliminate.py#L14) checks the remainder identities by multiplication. The resulting multidegrees are $(2,3,2),(2,3,3),(1,3,2),(3,6,4)$.

**Half.** Use the nine and six pivots of [X312](../X312/regular.py#L81), then $C_{43}[1]$ gives $U=0$. Set $r=I/\omega-A$, $S=A(r^2+13)-10r$. Direct contraction gives $B=-2\omega^3(S\omega^2-2)/3$, so $S\ne0$. Put $q=Q_4[-1]$, $c=C_{42}[0]$. Their $V$ slopes are $-8\omega/5,-16A/15$. The inputs are from
$$
 Q_3[0],\qquad 3\omega c-2Aq,\qquad j_2\,q|_{V=0}.
$$
The last product follows from $j_2 V=0$. It covers both activities without dividing by the wave. Use $\omega^2=2/S$. The bidegrees are $(3,5),(4,7),(4,8)$.

**High cubic.** [Third](certificates.py#L86) uses the same metric formulas with $n=4\omega/3$, $j_2=0$. With the other transports switched off, add the wave $(U+iV)Z^2$ to $[S_*\beta_*]_3$ in the cubic harmonic. This is the only altered source entry needed through P5, because $S_0=1$ and the Euler source through $m=4$ sees at most degree two. [X158 C 50–99](../X158/conics.md#L50) supplies the eight plus eight pivots, giving $U=0,V=4\omega^3/243$. The code takes $B_{03}=0$, which suffices in 29. With $r=I/\omega-A/3$ the $Q_2[-1]$ row forces $\omega^2=27/(4S)$, $S=9Ar^2+A-18r\ne0$. Take $Q_3[-1],Q_4[-1],Q_4[0]$ to get bidegrees $(3,5),(4,7),(5,7)$.

In both bivariate cases [bivar](certificates.py#L48) divides out minimum powers of $A,\omega$, verifies even powers of the remaining $\omega$, clears $S$ and removes only $A,A\pm1,S$ and nonzero rational factors. No roots are lost under these substitutions.

## Replay and extraction

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 swarm/sw run X313 -u swarm/X313/certificates.py
~~~

Append `--json` to emit the inputs, multipliers and targets on standard output, with the log on standard error. Each sorted term is a list of exponents in the given variable order followed by the signed integer coefficient. The target includes $d$. The serialized stream has 97,336 bytes and SHA256 `736e4158f3aee1a1e3af0d1e01af3bd4f9d200b5833a2840c60352e07a3d5f9d`.

For reproducibility, take monomial multiples in the degree boxes $(4,9,6),(9,13),(13,10)$ respectively. [Lines 131–194](certificates.py#L131) use one modular echelon calculation solely to pick submatrices of sizes 301, 132, 140 for an exact rational solve. The proof uses **only** the final integer coefficient equalities, checked by ordinary multiplication over all exponents with no truncation. No matrix rank or ideal claim over a finite field is used. There is no need to implement that search, any determinant, or an exact solver in Lean.

[replay.py](replay.py) checks the JSON with only integer arithmetic and the Python standard library. It substitutes each variable by a distinct power of a single indeterminate, with base-32 exponent positions. Every individual exponent in every input and multiplier is below 16, so no sum can carry. It checks the three expanded target forms, including the positive factors, and all coefficients of each identity. [Transcript](replay.txt). This separate reader tests the export. Both checks are internal and use the same derived inputs.

~~~sh
mkdir -p swarm/X313/scratch
PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 swarm/sw run X313 -u swarm/X313/certificates.py --json >swarm/X313/scratch/certificates.json
PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 swarm/sw run X313 -u swarm/X313/replay.py swarm/X313/scratch/certificates.json
~~~
