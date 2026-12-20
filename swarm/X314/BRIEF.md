# X314 · Two quasisymmetric tori of one helicity in a real-analytic equilibrium

Read `rules/COMMON.md` and `rules/LANE.md`. This lane is outside the aim of round R25; the user asked for it.

## The problem

Use the [notation of the open questions](../../OPEN_QUESTIONS.md#notation). Let $\mathbf B$ be **real analytic in
Cartesian coordinates on the solid torus $U$, including the axis $\Gamma$**, nowhere zero, with $\nabla\cdot\mathbf B=0$
and $\mathbf J\times\mathbf B=\nabla p$. A smooth first integral $s$ has nested regular tori $S_s$ filling
$U\setminus\Gamma$, and $p$ is constant on each torus. $\mathbf B$ has no continuous Euclidean symmetry: no nonzero
Killing field $K$ with $[K,\mathbf B]=0$ on $U$. Take two distinct interior regular tori $S_1=S_{s_1}$, $S_2=S_{s_2}$,
$s_1<s_2$. On each, $|\mathbf B|=b_i(M\vartheta_B-N\varphi_B)$ with $b_i$ nonconstant, in joint covariant and
contravariant Boozer angles of $S_i$, marked as in [5a3f3149](../../knowledge/graph/5a3f3149.md), with **one
primitive pair $(M,N)$ for both tori**. Nothing is required on the other tori. Pressure, current, transform and shear
are free, and either torus may be resonant ($M\iota-N=0$).

**Question** (Question [2.b](../../OPEN_QUESTIONS.md#2b-can-several-nested-surfaces-be-exactly-quasisymmetric) in the
analytic class, version (C) of [43164507](../../knowledge/graph/43164507.md)). Does such an equilibrium exist? Prove
that two quasisymmetric tori of one helicity force a rotation commuting with $\mathbf B$, or construct an example.

Version (I), with the two helicities chosen independently, is the second target. A theorem for (I) contains (C); a
construction in (I) is as welcome as one in (C).

## What is known that the problem needs

1. **Why two, and why analytic.** For smooth fields a sheared QA interval gives arbitrarily many tori of one helicity
   ([5a842a33](../../knowledge/graph/5a842a33.md)). For analytic fields a QS shell forces a rotation
   ([da88e81d](../../knowledge/graph/da88e81d.md), [M180 proof](../M180/proof.md)), and so do infinitely many QS tori in
   a compact subsolid if some line is not closed or the pressure is not constant
   ([90812a34](../../knowledge/graph/90812a34.md)). The accumulation cases left open have constant pressure and all lines
   closed ([d26e56f8](../../knowledge/graph/d26e56f8.md)). Both theorems need an identity on an open set, which two tori
   do not supply.
2. **One torus is possible, and every known example is alike.** X141's resonant QA vacuum torus
   ([99f4cd15](../../knowledge/graph/99f4cd15.md), isolated by [78db043f](../../knowledge/graph/78db043f.md)), the
   transverse force-free QH tori of X144 ([2c218e3f](../../knowledge/graph/2c218e3f.md)) and the transverse QA and QH
   pressure tori of X148 ([7a6b145b](../../knowledge/graph/7a6b145b.md)) are analytic through the axis. All have closed
   lines and zero shear on the selected torus. One analytic QS torus with shear is open
   ([2baabc0b](../../knowledge/graph/2baabc0b.md)). X141's construction rests on a surjective one-trace operator with
   a free direction; a second prescribed torus is outside its estimates ([X141 result](../X141/result.md)).
3. **On one torus.** On a QS torus $F=|\mathbf B|^2$, $G=\mathbf B\cdot\nabla F$ and every further derivative along
   $\mathbf B$ are functions of the phase alone, so $d_SF\wedge d_SG=0$. A transverse torus also satisfies the
   two-term equation with $C$ constant on it ([caa0259d](../../knowledge/graph/caa0259d.md)). A resonant QS torus with
   $\nabla p\neq0$ is isodynamic ([bde114cd](../../knowledge/graph/bde114cd.md)), so resonance needs $p'=0$ there.
   Selection criteria for closed lines: in vacuum [e51972a2](../../knowledge/graph/e51972a2.md) and
   [3bb84886](../../knowledge/graph/3bb84886.md); in force-free one-turn products
   [93bf8dad](../../knowledge/graph/93bf8dad.md). With closed lines and constant pressure the filling is free, and the
   pair problem is a question about $|\mathbf B|^2$ on line space: two curves on which a function on $D\times S^1$
   reduces to one variable ([M183 result §1, §6](../M183/result.md)).
4. **Vacuum fixes the field from either torus.** In a vacuum filling the field on the solid bounded by $S_i$ is the
   harmonic field tangent to $S_i$, unique up to a constant factor since that solid has first Betti number one. By
   analyticity either torus fixes $\mathbf B$ on $U$ up to that factor. In vacuum the second QS torus must therefore be
   found among the invariant tori of a field already determined by the first.
5. **Earlier attempts, and where each stopped.** Three lanes (X142, M183, X169; about 13 hours) gave class and regime
   results, and none decided the general question:
   * *Analytic branches from $\nabla\phi$* (X142). Helicity locks to QA there (M183 review, item 10), so this regime
     belongs to version (C). The first nonaxisymmetric coefficient $h\sin n\phi$ needs $\mathcal L_nh=0$ on the filled
     outer section and $W_n(h)=Rh_R+n^2h=0$ on both curves ([a182afb1](../../knowledge/graph/a182afb1.md)). One curve
     leaves two kernel dimensions per frequency. Two circles are rigid
     ([2edd558b](../../knowledge/graph/2edd558b.md)). Special pairs with a kernel exist for every $n\ge2$
     ([513b380a](../../knowledge/graph/513b380a.md)), and the doubled frequency blocks a subfamily at second order
     ([57c85466](../../knowledge/graph/57c85466.md)). General pairs at second order are open
     ([d975806e](../../knowledge/graph/d975806e.md)).
   * *Harmonic-morphism vacuum class* (M183). A pair forces the azimuthal field except a transverse pair with equal
     infinite spectra and entire profiles ([2229f7c4](../../knowledge/graph/2229f7c4.md)). The referee's extension
     removes that exception ([ce40b8f3](../../knowledge/graph/ce40b8f3.md), CLAIM). There are also first-order tests
     for two circles in the rapid-spin chart ([549111d3](../../knowledge/graph/549111d3.md)).
   * *X169*: planar field lines ([f8a0624e](../../knowledge/graph/f8a0624e.md)), thin multiple cables
     ([336b6a3b](../../knowledge/graph/336b6a3b.md)), force-free rapid spin on analytic branches
     ([175b00be](../../knowledge/graph/175b00be.md)). Near the rotating pressure cylinder a common helicity forces a
     rotation at every size, and independent helicities only under size bounds
     ([6d354fd3](../../knowledge/graph/6d354fd3.md), [0964d8c5](../../knowledge/graph/0964d8c5.md)).

   Each result holds in a chart about one base or in a structural class. Each needs hypotheses that analyticity of one
   field does not supply: a size, analytic dependence on a parameter, waveform bounds, planar lines or harmonic
   morphisms. The obstruction found each time is a forced harmonic with one free regular homogeneous solution and
   conditions on two curves, detected order by order or estimate by estimate
   ([X169 result §6](../X169/result.md)). Not covered by any of them: finite-amplitude fields outside these charts,
   closed nonplanar lines, nontrivial return maps, shear, and the finite-amplitude deformations of X141.
6. **Counting (heuristic).** For one torus the free data and the QS conditions are both about one function of two
   variables. A second torus adds one more function of two variables. The linearized pair problem at $\nabla\phi$ is
   **not** rigid (513b380a). A proof must therefore use nonlinear structure or global geometry; sign and
   maximum-principle arguments on line space fail at first order ([M183 result §7](../M183/result.md)). A construction
   needs a mechanism that supplies the missing function.
7. **First test of this brief** (float64, heuristic; [script](brief/outer_kernel.py), [log](brief/outer_kernel.txt),
   [n = 3 rerun](brief/outer_kernel_n3_K40.txt), [boundary check](brief/boundary_loops.txt)). Ten random noncircular
   outer curves about $R=1$ were tested at $n=2$ and ten at $n=3$. The one-curve kernel is two-dimensional, as
   expected. Where it converged, no element of it has a closed nodal loop of $W_nh$ inside the curve, so the curve has
   no inner partner at first order. The only loops seen were artifacts: tiny loops at the edge of one unconverged
   $n=3$ case. So near $\nabla\phi$ a first-order pair seems to need a special outer curve, like X142's near-resonant
   circles, and not just a special inner one. Details are in [BRIEF_NOTES.md](BRIEF_NOTES.md).

## What is wanted

* **A theorem for (C)** in analytic fillings: two QS tori of one helicity force a rotation $R$ with $[R,\mathbf B]=0$.
  State the exact hypotheses. Say whether $R$ preserves $S_1$, $S_2$ and the given filling, and distinguish a global
  rotation from local Killing fields.
* **Or a construction**, with a rigorous existence proof, stating the version, helicity, resonance and shear. For an
  explicit candidate add a reproducible `qslib.acceptance` check on both tori: residuals at round-off, `Bvar` clearly
  nonzero, `killing_defect`.

Partial results count if they are general in one structural direction. Examples are all analytic fillings whose lines
close near both tori, a class that contains every known single-torus example, or all analytic vacuum fillings. Another
exclusion in a chart about one base, or under size, branch or waveform hypotheses, is not wanted as the result. Such an
exclusion helps only if it is complete for its base, for example all analytic branches from $\nabla\phi$, which would
settle d975806e. Use the earlier lanes' results; do not redo them. If neither a theorem nor a construction comes out,
give the precise reduction or obstruction where the attempt stops, and the class where a counterexample could still
live.

**If it works.** A theorem for (C) shows that a nonsymmetric analytic filling carries at most one QS torus of each
helicity. Same-helicity pairs could then live only in smooth, non-analytic fields: a smooth interval exists, and
isolated smooth pairs are open ([f0b0d07a](../../knowledge/graph/f0b0d07a.md)). Version (I) would stay open. A theorem
for fillings with closed lines near both tori would push any counterexample to tori with nonclosed lines nearby. There
not even one analytic QS torus is known (2baabc0b). A construction answers 2.b in the analytic class, the first
nonsymmetric analytic field here with two QS tori. It would also name the mechanism that supplies the missing data.

**If it fails.** A precise obstruction tells whether pairs are blocked by the same overdetermination in every regime,
or whether some regime has spare freedom worth a construction lane.

## Setup

Astra, persistent, in the repository. Cores 4–7, at most 2 GB locally (`SW_MEM_GB=2 swarm/sw run X314 ...`). The
cluster is available under `rules/LANE.md`. Six hours from launch; the orchestrator adds the start time. Write
`result.md` with precise hypotheses, proofs or reproducible evidence, remaining obstacles and a recommendation.

## Reading

[Questions 2–2.b](../../OPEN_QUESTIONS.md#2-can-a-non-axisymmetric-equilibrium-be-exactly-quasisymmetric-on-one-flux-surface);
the graph entries above (`swarm/sw facts show <id>`); [M183 result §§1, 6–7](../M183/result.md);
[X142 result](../X142/result.md); [X169 result](../X169/result.md), introduction and §6;
[X141 result](../X141/result.md); [M180 proof §§3, 8–9](../M180/proof.md) for how analyticity is used for a shell.
