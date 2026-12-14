# X169 · Two angular QS tori in one real-analytic filling

Read `rules/COMMON.md` and `rules/LANE.md`. Round [R24](../../rounds/R24/aim.md): restrictions imposed by exact
quasisymmetry on finitely many flux surfaces of a real-analytic MHD equilibrium.

## The problem

Use the [notation of the open questions](../../OPEN_QUESTIONS.md#notation). Let $\mathbf B$ be **real analytic in
Cartesian coordinates on the solid torus $U$, including the axis $\Gamma$**. It is nonvanishing and solenoidal, with
$\mathbf J\times\mathbf B=\nabla p$. A smooth first integral $s$ has nested regular tori $S_s$ filling $U\setminus\Gamma$,
and $p$ is constant on each torus. $\mathbf B$ has no continuous Euclidean symmetry: no nonzero Killing field $K$ with
$[K,\mathbf B]=0$ on $U$. Take two distinct interior regular tori $S_1=S_{s_1}$ and $S_2=S_{s_2}$, $s_1<s_2$. On each,
$|\mathbf B|=b_i(M_i\vartheta_B-N_i\varphi_B)$ with $b_i$ nonconstant and $(M_i,N_i)$ primitive. The angles are joint
covariant and contravariant Boozer angles of $S_i$, marked as in [5a3f3149](../../knowledge/graph/5a3f3149.md). Nothing
is required on the other tori. Pressure, current, transforms and shear are free.

**Question** (Question [2.b](../../OPEN_QUESTIONS.md#2b-can-several-nested-surfaces-be-exactly-quasisymmetric), graph
[f0b0d07a](../../knowledge/graph/f0b0d07a.md) in the analytic class). Does such a field exist? Version (I) lets the two
helicities be chosen independently, equal or not. Version (C) requires them to be equal. Construct an example or prove
that two such tori force a rotation symmetry.

## What is known that the problem needs

1. **Isolation under a sufficient condition.** Suppose some field line is not closed, or the pressure is not constant. Then
   infinitely many angular QS tori of any helicities in a compact subsolid force a rotation field commuting with
   $\mathbf B$ ([90812a34](../../knowledge/graph/90812a34.md)). A QS shell does so too
   ([da88e81d](../../knowledge/graph/da88e81d.md)). The only open accumulation cases have constant pressure and all
   lines closed: accumulation at a flat axis ([d26e56f8](../../knowledge/graph/d26e56f8.md)) or at a regular torus
   inside the degenerate set $Z$ of 90812a34. Accumulation at $\partial U$ is excluded only if $\mathbf B$ is analytic
   beyond it. So, outside those cases, the question is whether **two** QS tori can exist at all. Analyticity is essential: X167's smooth sheared QA interval
   ([5a842a33](../../knowledge/graph/5a842a33.md)) already gives two tori of one helicity, without isolation.
2. **Every known isolated QS torus has closed field lines and zero shear.** There is one exactly analytic example:
   X141's resonant QA vacuum leaf ([99f4cd15](../../knowledge/graph/99f4cd15.md), isolated by
   [78db043f](../../knowledge/graph/78db043f.md)). The transverse force-free QH examples of X144
   ([a808ac75](../../knowledge/graph/a808ac75.md), [987793c5](../../knowledge/graph/987793c5.md), isolated by
   [c9eb1d1c](../../knowledge/graph/c9eb1d1c.md)) are smooth and analytic in the angles. So are the pressure QA and QH
   examples of X148 ([d4dd018b](../../knowledge/graph/d4dd018b.md)), which come in families of arbitrary finite rank.
   Their spatial analyticity through the axis is M187's question.
3. **One torus.** Angular QS gives $d_SF\wedge d_SG=0$ with $F=|\mathbf B|^2$, $G=\mathbf B\cdot\nabla F$. A transverse
   torus also has $(\mathbf B\times\nabla s)\cdot\nabla F=CG$ with $C$ constant there
   ([caa0259d](../../knowledge/graph/caa0259d.md)). A resonant torus with $\nabla p\ne0$ is isodynamic
   ([bde114cd](../../knowledge/graph/bde114cd.md)), so a resonant QS torus needs $p'=0$ there. Use the following selection criteria in their stated closed-line settings:
   * In vacuum, candidates are analytic, two distinct candidates meet only in resonance, and finite nested collections satisfying the margin hypotheses can be
     selected at once ([e51972a2](../../knowledge/graph/e51972a2.md),
     [3bb84886](../../knowledge/graph/3bb84886.md)).
   * In force-free one-turn products, a nested finite family of section circles is realizable iff each circle has
     linewise constant or translated line profiles of $|\mathbf B|^2$ and passes a sign test
     ([93bf8dad](../../knowledge/graph/93bf8dad.md)).
4. **Pair exclusions so far.**
   * *Harmonic-morphism vacuum class* (M183). Two QS levels force $\mathbf B=b\nabla\phi$, except possibly a transverse
     pair with $M_1M_2\ne0$, identical infinite spectra and profiles that are not meromorphic in a common strip
     with a pole ([2229f7c4](../../knowledge/graph/2229f7c4.md)). The referee's extension
     [review/fibres.md](../M183/review/fibres.md) removes that remainder ([ce40b8f3](../../knowledge/graph/ce40b8f3.md),
     CLAIM). The brief writer's internal check found no gap ([brief/fibres_check.md](brief/fibres_check.md)). Check it
     yourself before relying on it.
   * *Analytic branches from the toroidal vacuum $\nabla\phi$* (X142). Any helicities, resonance, pressure and current
     are allowed. The first nonaxisymmetric coefficient must lie in a simultaneous kernel: $\mathcal L_nh=0$ with
     $W_n(h)=0$ on both meridional curves ([a182afb1](../../knowledge/graph/a182afb1.md)). For each $n\ge2$ there are
     special pairs with a kernel ([513b380a](../../knowledge/graph/513b380a.md)). The doubled frequency blocks one subfamily
     ([57c85466](../../knowledge/graph/57c85466.md)). Two circles are rigid
     ([2edd558b](../../knowledge/graph/2edd558b.md)). General pairs at second order are open
     ([d975806e](../../knowledge/graph/d975806e.md)).
   * *Rapid-spin chart of X144 and X148* (M183 §4). To first order, two circles need a harmonic disk map with constant
     modulus on both. Rational data force monomials and equal helicities
     ([549111d3](../../knowledge/graph/549111d3.md)). Smooth data are open
     ([d63ddb2c](../../knowledge/graph/d63ddb2c.md)). In the brief writer's float64 search no nonmonomial solution
     appeared, and no change of winding ([brief/first_test.md](brief/first_test.md) §2). A pair there apparently
     needs the symmetric first-order field.
5. **Counting (heuristic).** For one QS torus of a filled equilibrium, the free data are about one function of two
   variables (for example the boundary shape), and so are the QS conditions on the torus. The two balance, consistent
   with the arbitrary-rank families of d4dd018b. A second torus imposes one more function of two variables. Both
   regimes above show this:
   * in X142, one curve leaves two real kernel dimensions per toroidal frequency, while a second curve imposes a whole
     trace per frequency;
   * in the rapid-spin chart, the first order balances only because higher harmonics may vanish.

   A construction therefore needs a mechanism that supplies the missing function. A rigidity proof needs structure
   beyond counting, as the straight fibres gave M183.

## What is wanted

The general pair problem stays central. For a construction establish isolation in the given filling,
including any case outside the automatic finiteness theorem. Distinguish rotational invariance from
more general local Killing fields in each conclusion. Aim for one of:

* **A construction.** An analytic field as above with two distinct QS tori, with a rigorous existence proof. State
  the version, (I) or (C), the helicities, resonance and shear. For an explicit candidate, add a reproducible
  `qslib.acceptance` check on both tori: residuals at round-off, `Bvar` clearly nonzero, `killing_defect`.
* **A rigidity theorem.** Two QS tori in an analytic filling force a rotation preserving $\mathbf B$. Say whether it
  also preserves the given tori, and state the exact hypotheses.

Partial results count if stated precisely, with the class and the location where a counterexample could still live.
Prefer classes that contain every known single-torus mechanism, for example:
* fields whose lines close near both tori;
* constant pressure with the freedom allowed by the return map;
* transverse pressure tori.

A partial result should beat one more perturbative exclusion near one base. Such an exclusion helps only if it is
complete for that base, for example all analytic branches from $\nabla\phi$, which would settle d975806e. If you only
verify the M183 extension, that is a referee task. Do it briefly as a step, not as the result. If neither a
construction nor a theorem comes out, give the precise obstruction or reduction where the attempt stops.

**If it works.** A construction answers 2.b in the analytic class. It would be the first such analytic nonsymmetric field in this project with more than
one QS torus, and it would identify the mechanism behind the missing data. A general rigidity theorem would show that
a nonsymmetric analytic filling carries at most one QS torus: a sharp restriction for the round. A class theorem
confines counterexamples to its complement. Say whether that complement still contains any known single-torus
example.

**If it fails.** A clearly located obstruction tells the round whether pairs are blocked by the same overdetermination
in every regime, or whether one regime has spare freedom worth a construction lane.

## Starting points, not a required route

X142 (two-surface criterion, simultaneous kernels, doubled frequency), X148 (pressure tori in the rapid-spin regime,
one-sheet linear rigidity) and M183 (selection criterion, pair theorems in the harmonic-morphism class, rapid-spin first
order, referee extension). Neighbouring lanes in this round: M188 (one transverse vacuum torus), X170 (shear at one QS
torus), M187 (spatial analyticity of X144 and X148). Do not redo them; use their results if they appear.

## Setup

Astra, persistent, in the repository. Cores 0–3, at most 1 GB locally (`SW_MEM_GB=1 swarm/sw run X169 ...`). The
cluster is available under `rules/LANE.md`. Five hours from launch; the orchestrator adds the start time. Write
`result.md` with precise hypotheses, proofs or reproducible evidence, remaining obstacles and a recommendation.

## Reading

[Question 2.b](../../OPEN_QUESTIONS.md#2b-can-several-nested-surfaces-be-exactly-quasisymmetric); the graph entries
above; [M183 result §§3–5](../M183/result.md) and [review/fibres.md](../M183/review/fibres.md);
[X142 result](../X142/result.md) and the first section of [second.md](../X142/second.md);
[X148 result](../X148/result.md) and [isolation.md](../X148/isolation.md); [brief tests](brief/first_test.md).

Started 2026-12-13 21:14 workstation time. Finish by 2026-12-14 02:14.
