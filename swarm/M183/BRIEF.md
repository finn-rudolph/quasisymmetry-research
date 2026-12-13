# M183: two QS tori in one non-axisymmetric equilibrium (Question 2.b)

## The problem

**Setting** (Question 2 of [OPEN_QUESTIONS.md](../../OPEN_QUESTIONS.md#L31)).

- $(B,p)$ is smooth and real on a Euclidean solid torus $U$, with $B\ne0$, $\operatorname{div}B=0$ and
  $(\operatorname{curl}B)\times B=\nabla p$, up to and on an embedded closed magnetic axis $\Gamma$.
- Compact regular tori $S_s=\{\psi=s\}$, $0<s<s_*$, are the levels of one smooth first integral $\psi$. They fill
  $U\setminus\Gamma$, are nested, shrink to $\Gamma$, and $p$ is constant on each.
- At constant pressure the filling is part of the data. It is not determined by $B$.
- **The field itself** has no axis of continuous rotational symmetry. For a field on a bounded solid
  torus this is the same as having no continuous Euclidean symmetry.

**Angular QS on $S_s$.** In the joint Boozer angles of the given filling, $|B|=b_s(M\vartheta_B-N\varphi_B)$ with
$b_s$ nonconstant and $(M,N)$ coprime. Conventions are those of [5a3f3149]. The resonant case $M\iota=N$ is allowed.
On a closed-line torus at constant pressure the Boozer angles depend on $|\nabla\psi|$ along the torus. They are
therefore taken from the one filling that contains both tori.

**Question.** Can one such equilibrium have two regular levels $0<s_1<s_2<s_*$ with $S_{s_1}$ and $S_{s_2}$ both
angular QS?

- **(I)** Each torus may have its own helicity.
- **(C)** They agree up to simultaneous sign in one marking, for example $(M_1,N_1)=(M_2,N_2)$.

Every statement should say which version it concerns. If a construction gives (I) with equal helicities, it also
gives (C).

**Isolation.** Prefer two isolated tori. Distinct regular tori suffice for the user’s question.
If an example has a shell, report the stronger result for [2.a](../../OPEN_QUESTIONS.md#L37) and
distinguish it from two isolated tori. X167 studies smooth continuation across such a shell.
Its current [collar](../X167/closed.md) is an unreviewed claim without a filling to the axis.
An independent angle for the two-torus problem is especially welcome.

## What is known

Read the [first test](brief/first_test.md), which checks what the earlier results do and do not supply.

- **One torus, three mechanisms, each isolated.**
  - Vacuum resonant QA $(1,0)$, $\iota=0$, closed by a field-reversing reflection: X141, [99f4cd15]. Exactly one QS
    torus, even across labels: [78db043f].
  - Force-free transverse QH $(1,2m)$ and $(4,5m)$, $\iota=m$, all lines closed: X144, [a808ac75] and [987793c5].
    Isolation across foliations is a CLAIM: [c9eb1d1c].
  - Active pressure, QA $(1,0)$ and QH $(1,2m)$ in separate examples, $\iota=m$, one QS pressure torus each after a cut:
    X148, [d4dd018b].
  - All three have zero shear. In each, the QS torus is the boundary of the chart on which the existence problem is
    solved, and the field is continued outward through a collar.
- **X140, vacuum: selection and finiteness.** [3bb84886], [e51972a2] ([review verdict 13](../X140/REVIEW.md#L137)).
  - With finite return, any finite nested family of candidate tori can be selected by one analytic label. With infinite
    return, selection is automatic. So 2.b in vacuum is a question about the field alone.
  - Candidates are analytic and finitely many, except when $T\equiv0$ and some transverse candidate exists. Such a field
    would give (C) with any finite number of tori, but its existence is open [3c2a0e8c].
  - None of this produces candidates, and none of it covers current or pressure.
- **M180, analytic: finiteness but no bound.** [Review verdicts 1–2b′ and the two-torus proposal](../M180/REVIEW.md#L51).
  - In an analytic filling with a nonclosed line or nonconstant pressure, QS leaves are finite in every compact subsolid.
  - This result supplies no bound of one, and the closed-line constant-pressure case is only partly covered.
  - The proposed route through $r\le2$ on an open set needs input beyond analyticity. A proper analytic set can contain
    two tori.
- **X142, near $\nabla\phi$.** [Review items 1, 4, 5, 8](../X142/REVIEW.md).
  - For tuned nested curves there are first-order two-trace solutions.
  - A forced second-order trace obstructs them for all small parameters of the explicit families. Off a countable set
    of parameters this gives full Taylor rigidity.
  - Mixed frequencies and the exceptional parameters are open.
- **Context.** QS on every torus forces a rotation [9bf982ee] (Question 1), and so does a shell in the analytic class.
  2.b asks where rigidity starts, between one torus (examples exist) and a shell (rigid). Graph entry: [9e00924f].
- **Brief writer's first test.** Heuristic except for one exact check.
  - Data and conditions are counted in Fourier support. Two tori are overdetermined by one function of two variables.
    This holds in every regime: irrational or closed lines, with or without pressure, and in both (I) and (C).
  - The free current function on the line space of a closed-line field is used up by closing the lines.
  - A reversing reflection whose fixed set meets every line forces $\lambda\equiv0$ when the pressure is constant.
    The sign of this step was checked exactly.
  - A nonzero reference harmonic at each of two fixed radii may lock their helicities locally.
    Check the marking, continuity and any uniformity before drawing wider conclusions.
  - These points are for you to test, not facts.

## What is wanted

`result.md` with one of the following.

1. **A construction**, by written proof and reproducible checks, of two distinct QS tori in a filling as above. The
   conditions to verify are:
   - field-only asymmetry;
   - nesting down to the axis;
   - the Boozer angles of the one filling on both tori;
   - nonconstant strength on both.
   - Also state the version, the class (vacuum, force-free or pressure; analytic or smooth; closed lines or not) and the shear.
2. **Or a rigidity theorem** for two tori in a class strictly beyond X142's near-$\nabla\phi$ branches, with exact
   hypotheses. Say which version it covers.
3. **Or**, if neither comes out, the precise point where your route stops and the strongest partial theorem.

Distinguish local from global, first order from exact, and a cylinder from a torus. Report failures as plainly as
successes.

**If it works.**

- A construction answers 2.b for the stated version. Separate any remaining questions about
  - the other version;
  - nonzero shear on the QS tori (2.c), since all known examples have zero shear;
  - three or more tori.
- A rigidity theorem in a class $\mathcal K$ leaves counterexamples possible only outside $\mathcal K$. Say where. If
  $\mathcal K$ requires a nonclosed line, all-closed-line fields remain. X148 has active pressure.
  Analyticity alone would leave the smooth flat junction problem.

**If it fails.** We learn the obstruction that a two-torus example must overcome, or the configuration that a proof
must exclude. Either one is a concrete target.

## The angle

The angle is your own. The route is yours. The earlier work on 2.b and its neighbours is listed so that you do not
repeat it unknowingly. If you take one of these routes, say what is new in your use of it.

- **Perturbing a symmetric field.** This stops where a forced trace meets a new mode (X142). Check the hypotheses of any local argument for (C).
- **Repeating a one-torus construction at a second radius.** The second trace becomes an interior condition on data
  that the first trace already uses.
- **Analytic continuation of rank or defect conditions.** Two isolated zeros are allowed.

The count and gluing suggestions in the first test are heuristic. Do not assume the count excludes
special exact solutions, or that a smooth junction automatically allows gluing two examples.

## Setup

- Fable 5.2 max, in the repository, cores 12–15, 2 GB, cluster available, up to 4 h.
- Write only in `swarm/M183/`. Follow `rules/LANE.md`.

## Reading

- [OPEN_QUESTIONS 2–2.b](../../OPEN_QUESTIONS.md#L31) and this brief's [first test](brief/first_test.md).
- [X140 review §13](../X140/REVIEW.md#L137).
- [M180 review](../M180/REVIEW.md): Verdicts and Further checks.
- [X142 review](../X142/REVIEW.md): items 1, 4, 5 and the open questions.
- The QS tori in [X141 proof §8](../X141/proof.md#L391) and [X144 transverse.md §1](../X144/transverse.md#L13), eq. (3).
- Graph: 9e00924f, 3bb84886, e51972a2, 3c2a0e8c, 99f4cd15, 78db043f, d4dd018b, c9eb1d1c, 9bf982ee, ff4c5d30.

Started 2026-12-13 13:59 workstation time. Finish by 2026-12-13 17:59.
