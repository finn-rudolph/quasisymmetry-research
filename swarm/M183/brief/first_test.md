# M183 brief: first test

Brief writer, 13 Dec 2026. An argument and one exact check. About an hour of reading and calculation on cores 12–15.
Evidence levels are marked in each section. Nothing here has been refereed.

## 1. What the earlier results do and do not supply (checked against the reviews)

**One-torus examples.** Each construction spends its free data on its one trace.

- X141 [99f4cd15]: vacuum, resonant QA $(1,0)$, $\iota=0$. The QS torus is the boundary of the domain of a Neumann
  problem, with $G=0$ as the shape equation. The field is continued outward by harmonic Cauchy extension
  ([proof.md §8](../../X141/proof.md#L391)). Thin examples have exactly one QS torus, even across labels [78db043f].
- X144 [a808ac75, 987793c5]: force-free with all lines closed, $\iota=m$, transverse QH. The circle fibration is
  built into the ansatz $X(y,t)$. The equations are $Q\mu=0$, $Qb=0$ and the trace
  $F|_{r=1}=\tfrac12+\operatorname{Re}(Ae^{it}E(s))$ on the chart boundary ([transverse.md (1)–(4)](../../X144/transverse.md#L13)).
  An analytic collar continues the field outward. Whether the example is isolated across foliations is a CLAIM [c9eb1d1c].
- X148 [d4dd018b]: pressure, $\iota=m$, QA $(1,0)$ and QH $(1,2m)$ in separate examples. After a cut each has exactly
  one QS pressure torus.

In all three, a second QS torus would be an **interior** trace condition on a solution whose free data the first
trace already uses.

**X140 selection** [3bb84886, e51972a2]. This concerns vacuum only and is a selection theorem, not an existence
theorem.

- With finite return, any finite nested family of candidates (invariant section circles carrying a QS profile in some
  angle) can be selected by one analytic label. With infinite return every invariant circle is already a leaf.
- So in vacuum, 2.b is a **field-only** question: does a non-azimuthal vacuum field have two nested candidates? The
  foliation is no obstruction. Caveat: arbitrary original angles are not prescribed in resonance or for $M=0$.
- Candidates are analytic and finite in number, except when $T\equiv0$ and some transverse candidate exists. Then an
  analytic annulus of candidates with one helicity exists. Any finite number of them can be selected, which would
  answer **2.b(C) in vacuum** with arbitrarily many tori.
- Whether such a field exists is open [3c2a0e8c]. It is a weak-QS field. Counting as in §2, $T\equiv0$ costs a function
  of three variables, so this is a far stronger requirement than 2.b.
- Nothing here covers force-free or pressure fields. With pressure the foliation is fixed. For force-free fields with
  closed lines the graph has no selection theorem, and X144's spacing argument concerns one torus.

**M180** (REVIEW verdict table, rows 1–2b′, "Further checks").

- Analytic filling with a nonclosed line or nonconstant pressure: QS leaves are **finite** in every compact subsolid
  (A′). The theorem gives no bound of one, and the number of leaves need not be bounded uniformly.
- Constant pressure with all lines closed: the theorem is covered only for infinitely many resonant leaves, or for
  accumulation at a regular torus outside $Z$. Accumulation only at the axis is not covered.
- The referee's "two-torus proposal" needs $r\le2$ on an open set. The analytic set $\{r\le2\}$ is $B$-invariant and
  contains both tori, but a proper analytic set can contain two disjoint tori. Getting the rank bound from two tori
  therefore needs input beyond analyticity, and that input is essentially the whole problem. The same holds for any
  real-analytic "QS defect" of the leaves: two isolated zeros are allowed. **A rigidity proof for two tori has to use
  the equations in the shell or the core, not analytic continuation alone.**

**X142** (near $\nabla\phi$, vacuum).

- For each $n\ge2$, tuned nested analytic curves admit first-order two-trace solutions (item 4).
- The forced trace at $(2k,2n)$ obstructs them for all small geometric parameters $t$, with full Taylor rigidity off a
  countable set (item 5). Generic inner curves are rigid (item 8).
- Open: mixed first frequencies, the exceptional parameters, and whether $T$ ever lies in the joint trace range.

## 2. Count of data against conditions (heuristic)

Label the size of a set of conditions or data by Fourier support. A function of two variables is $\mathbb Z^2$, a
function of one variable is $\mathbb Z$.

- **Data.** A filled equilibrium is fixed by one function of two variables plus finitely many of one variable. The
  function of two variables is the outer shape, or equivalently Cauchy data on any one torus. The functions of one
  variable are profiles. At constant pressure with closed lines there is also the spacing $|\nabla\psi|$ along each
  chosen torus. That spacing is constant on lines, so it too is a function of one variable.
- **Closed lines at constant pressure.** $\lambda$ is free on the line space, but it does not add a function of two
  variables. Closing all lines costs the same: for identity return the return map is fixed, and for order $q$ the
  resonant $1/q$ of the modes is fixed, which matches the $1/q$-size of the line space. X144's ansatz shows the
  balance: after closure and gauge, its only data is the boundary trace (3).
- **Cost of one torus.** QS with helicity $(M,N)$ on one torus kills all Fourier modes of $|B|$ off the line
  $\mathbb Z(M,-N)$. That is $\mathbb Z^2$ minus one lattice line, minus the functions of one variable that the
  profile and spacing absorb.
- **Balance.** One torus is balanced. This is consistent with X141, X144 and X148, each of which has a small kernel
  and spends the whole trace. Two tori are **overdetermined by one function of two variables**. This holds for
  irrational lines, for closed lines, with or without pressure, and for both versions (I) and (C).
- **Comparison with known results.** The count has the same type as the Garren–Boozer overdetermination. Where it
  predicted overdetermination (whole volume, Question 1; shells, analytic 2.a) rigidity was later proved. Where it
  predicted balance (one torus) examples exist.

**Consequences, heuristic:**

- A positive answer needs a **structural** mechanism that makes most of the second torus's conditions automatic.
  Tuning finitely many parameters, or functions of one variable, is not enough.
- A perturbation of a symmetric field with finitely many tuned parameters meets new modes at each order. X142's
  second-order obstruction is the instance near $\nabla\phi$.
- The expected answer is rigidity. Its proof must be global, in the sense of §1.

## 3. Reflection lemma (exact check of the sign; proof below)

**Lemma.** Let $\sigma$ be a reflection with $\sigma_*B=-B$. This is the mechanism that closes all lines in X141 and
X72 §5. Suppose every field line meets $\operatorname{Fix}\sigma$, so it is mapped to itself. If the field is
force-free, $\operatorname{curl}B=\lambda B$, then $\lambda\equiv0$.

**Proof.** $\sigma$ reverses orientation, so $\sigma_*\operatorname{curl}B=-\operatorname{curl}\sigma_*B=\operatorname{curl}B$.
Hence $\lambda\circ\sigma=-\lambda$, and $\lambda=0$ on $\operatorname{Fix}\sigma$. Since $B(\lambda)=0$, $\lambda$
then vanishes on every line. With pressure, nothing forces $p=0$: $p\circ\sigma=p$ and $J_\parallel$ is odd.

[reflection_check.py](reflection_check.py) and its output [reflection_check.txt](reflection_check.txt) check the
parity bookkeeping. The first case is a general field with the required parities. The second is the X141-type
potentials $\phi+\epsilon h(R,z)\sin n\phi$ for $n=2,3,4$. The check is exact (sympy) and all cases pass.

**Consequence.** The only free closure of lines that we know of is this reflection. It adds nothing beyond vacuum
plus pressure profiles, so it does not change the count in §2.

## 4. Independent helicities need a nonsymmetric regime (easy argument, for the lane to verify)

Let $B_\epsilon\to B_0$ with $B_0$ axisymmetric. Let QS tori $S_\epsilon\to S_0$ in the Hausdorff sense, with
$|B_\epsilon|\to|B_0|$ uniformly. Suppose $S_0$ is invariant under the rotation and $|B_0|$ is nonconstant on it.

$|B_\epsilon|$ is exactly constant on each QS level curve. Each such curve stays near one level set of $|B_0|$, and
those level sets are rotation circles. Every level curve therefore has the homology class of a rotation circle. In
the zero-linking marking this means $N=0$ and $M=\pm1$, in any Boozer gauge.

Consequences:

- Near an axisymmetric equilibrium with non-isodynamic reference tori, only version (C) with the reference helicity
  can occur. This is why X142 sees only $(1,0)$.
- **Distinct helicities require at least one torus far from such a reference.** The X144/X148 regime ($\iota=m$,
  where $(1,0)$ and $(1,2m)$ both occur) is one such regime.

## 5. Why there is no numerical first test

Any finite-parameter search against infinitely many conditions returns approximate tori. That is excluded by
PROBLEM_STATEMENT.md and says nothing decisive. A decisive computation exists only inside a chosen route, for
example a forced trace or an index computation. The route is left to the lane.

## 6. Smooth fields and the 2.a junction

A smooth flat junction across a flux torus would let one glue a one-torus example to another, through an
axisymmetric layer if necessary. That would answer 2.b, probably both versions, by a shell-type mechanism. This is
the junction question X167 is studying for 2.a (smooth symmetry breaking). The M180 cylinder results allow flat
branches only at degenerate resonances with sign conditions.

**Consequence.** The substantive content of 2.b lies in the analytic class, or in any class without flat junctions.
M183 should not duplicate X167.
