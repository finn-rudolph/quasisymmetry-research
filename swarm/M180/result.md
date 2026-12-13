# M180 result — an interior angular shell in a filled equilibrium, with current

## Most important

**Theorem A (CLAIM; complete proof in [proof.md](proof.md), not refereed).** Let $B$ be real-analytic on the filled
solid torus $U$ of the brief (smooth nested tori, any pressure, any current, label possibly degenerate at the axis).
If every torus of a shell $s_1<s<s_2$ is angular quasisymmetric with one primitive helicity and nonconstant strength,
then one rotation field $R$ about a fixed line satisfies $[R,B]=0$ on all of $U$, and the generator on the shell is
$\pm R$.

**There is no exceptional configuration.** All three stopping points of the brief are closed. So, if the proof is
accepted, Question 2.a is "no" for every real-analytic filled equilibrium, including all linear force-free fillings
$\operatorname{curl}B=\lambda_0B$ and analytic equilibria with pressure. A counterexample to 2.a must be non-analytic.

**Smooth fields: where the extension step can fail.** Neither the seed nor the extension step is proved for smooth
non-analytic fields. For the extension step I located the first-order mechanism in the periodic cylinder. A smooth
non-symmetric first variation that vanishes outside a flux surface cannot pass any sheared resonance (Proposition
X1, CLAIM), so with shear there is none. It can start at a degenerate resonance: two examples, one with pressure and
one force-free with variable current, were found numerically (result 10). They keep one helical symmetry and are
first order only. In a torus the same count is overdetermined (heuristic): the brief's suggested mechanism at a
shearless rational surface does not carry over as a one-parameter bifurcation.

## Results

| # | Result | Evidence | File |
|---|---|---|---|
| 1 | **Theorem A** as above. Uses [5a3f3149], [b018fce0], [9bf982ee] as black boxes. | CLAIM (written proof, internally checked) | [proof.md §§0–6](proof.md) |
| 2 | **Theorem A′ (accumulation).** Real-analytic filled equilibrium, not all lines closed: infinitely many angular quasisymmetric tori in a compact sub-solid, with any helicities, force the rotation. So a non-axisymmetric one has finitely many such tori in each $\bar V_{s'}$. | CLAIM | [proof.md §9](proof.md#9-corollary-accumulating-quasisymmetric-tori-towards-2b) |
| 2b | **Theorem A‴ (no interior foliation).** With a nonconstant pressure the nested-torus hypothesis inside the shell can be dropped: real-analytic nonvanishing $B$ on the compact solid bounded by a shell torus, tangent to it, with an angular collar, is rotational. The elliptic line is a closed field line on which $p$ has a strict extremum, found among the regular pressure tori. | CLAIM, in outline (one pass) | [proof.md §11](proof.md#11-with-a-pressure-gradient-no-interior-foliation-is-needed) |
| 2b′ | Same without interior tori at constant pressure, when all field lines in the enclosed solid are closed (Seifert fibration by Epstein's theorem, then §5.3). | CLAIM, in outline | [proof.md §11, end](proof.md#11-with-a-pressure-gradient-no-interior-foliation-is-needed) |
| 2c | **Smooth outer part.** Analyticity is needed only on $V_{s_c}$ for some $s_c>s_1$ (the core and a thin inner part of the shell); the rest of the shell follows by [22ddbfcd]. | CLAIM | [proof.md §10](proof.md#10-remarks) |
| 3 | **No transverse irrational torus** (smooth). In a smooth filled equilibrium with rank of $\{dF_k\}$ at most two on a core solid $V_{s_0}$, every irrational torus of rank two in it is tangent to the kernel line $N$. | CLAIM | [proof.md, Lemma 2.4](proof.md#2-waveforms-on-a-smooth-equilibrium) |
| 4 | **Smooth core criterion** (Proposition 2.5). Smooth filled tube, all triple products $\det(\nabla F_i,\nabla F_j,\nabla F_k)=0$, irrational tori dense, no torus in $Z_1\cup Z_\parallel$: the tube is rotationally symmetric. No pressure gradient needed. | CLAIM | [proof.md §2](proof.md#2-waveforms-on-a-smooth-equilibrium) |
| 5 | **Identity (E)**: $a\,d\beta-da\wedge\beta=0$ with $X=\nabla\tilde F_i\times\nabla\tilde F_j$, $a=B\cdot X$, $\beta=(B\times X)^\flat$. It is the analytic form of "$A=B\cdot K$ is a flux function" and continues the Boozer (not only the weak) condition. It is independent of the rank condition. | CLAIM (proof); exact at sample points (independence) | [proof.md, Lemma 3.1](proof.md#3-what-analyticity-adds); [checks/check_E.txt](checks/check_E.txt) |
| 6 | **A rank-one shell is impossible in an analytic filling** ($|B|^2=\phi(\theta)$, strength independent of the label). At constant pressure: the form $\gamma=B^\flat-d\theta$ has no zero (a zero gives a straight field line), and its restriction to a section disk has constant pairing with the boundary, against the index theorem. This replaces Hopf's lemma and works with current. | CLAIM | [proof.md §4](proof.md#4-rank-one-cannot-occur) |
| 7 | Vacuum check: the filled case of [ff4c5d30] follows from Theorem A and the Neumann argument of X164. | CLAIM | [proof.md §7](proof.md#7-checks) |
| 8 | Smooth case: statements of the open seed problem S and extension problem X; table of where analyticity is used; exact bundle description of a transverse rational band, where nothing forces $h=0$. | statements; CLAIM for the description | [smooth.md](smooth.md) |
| 9 | **Extension step at first order (periodic cylinder), Proposition X1.** A $C^\infty$ first variation of a cylindrical equilibrium that vanishes outside $r_1$ vanishes in every mode through every simple resonance; with shear there is no flat one-sided non-symmetric first variation at all. At a resonance of order $n\ge2$ with $p_0'\ne0$ a flat one-sided solution exists iff $p_0'>0$ there. For a force-free base nothing starts at a double zero; at a zero of order $n\ge3$ a flat solution exists on the side where $k(m\mu+k)>0$. | reduction to Newcomb's equation: exact; proposition: CLAIM | [smooth.md §4.1](smooth.md#41-first-order-in-the-periodic-cylinder-where-a-flat-one-sided-variation-can-start); [checks/newcomb.txt](checks/newcomb.txt) |
| 10 | **Flat one-sided first variations exist, with pressure and force-free.** Analytic cylindrical bases with a degenerate resonance at $r_s=1$: (a) pressure, mode $(1,-1)$, double zero, $p_0'(r_s)>0$, $P^*=-1.8637487$; (b) force-free with variable $\lambda$, mode $(1,-\tfrac12)$, triple zero, $P^*=-14.8281808$. At $P^*$ the solution regular at the axis coincides with the flat branch computed independently from $r_s$: log-derivatives agree to $10^{-13}$ and $7\times10^{-11}$ at $r_s-r=0.1$. First order only; one helical symmetry remains; not an example for 2.a. | numerical | [checks/flat_match.txt](checks/flat_match.txt) |
| 11 | **Proposition X2 (exact equilibria, one helicity).** A smooth equilibrium of the periodic cylinder with one helical or translation symmetry that is cylindrical outside $r_1$ is cylindrical down to the first resonance of that helicity (unique continuation for the helical Grad–Shafranov equation, whose profiles are smooth in $\psi$ off resonances). | CLAIM; the equation: exact | [smooth.md §4.1](smooth.md#41-first-order-in-the-periodic-cylinder-where-a-flat-one-sided-variation-can-start); [checks/helical_gs.txt](checks/helical_gs.txt) |

The brief's three hand checks hold: rank invariance (Lemma 2.1), tangency all-or-nothing on irrational tori
(Lemma 2.2), constant Boozer components of $N/\omega(N,B)$ (Lemma 2.3 on irrational tori; on closed-line tori this
needs (E), Lemma 3.4).

## How the proof goes

$\tilde B=B/|B|^2$, $\tilde F_0=|B|^2$, $\tilde F_{k+1}=\tilde B(\tilde F_k)$; the waveform of $x$ is $|B|^2$ along the line
through $x$ in Boozer time; $\mathcal D=\operatorname{span}\{d\tilde F_k\}$, $N=\ker\mathcal D$.

1. On the shell $K\in\ker\mathcal D$, and $A$, $\Psi$ are flux functions. By the identity theorem $r\le2$ and (E) hold on
   $U$.
2. By analyticity of return maps either irrational tori are dense, or every field line in $U$ is closed.
3. Rank one is impossible (item 6; with a pressure gradient by the period relation $dT=-P'\oint dt\,ds$ or the
   filling theorem).
4. Rank two, irrational tori dense: Lemma 2.4 and Lemma 2.3 make every irrational torus Boozer; finitely many tori lie
   in a proper analytic set; the filling theorem [9bf982ee] applies near the axis.
5. Rank two, pressure gradient: the tori near the axis are pressure levels, analytic and tangent to $N$; (E) gives
   the Boozer form; filling theorem.
6. Rank two, constant pressure, closed lines: $\tilde B$ generates a circle action with one period. Shift-invariant
   polynomials in the Fourier coefficients of the waveform are analytic first integrals, constant on the shell tori,
   and one is nonconstant. A descent through nested Jordan curves in the orbit disk finds a strict extremum: a closed
   line $\Gamma'$ with nested analytic tori, Boozer by (E). The filling theorem applies around $\Gamma'$, which need
   not be the given axis.
7. $[R,B]=0$ on an open set, hence on $U$.

## What this says about the structure (heuristic)

- An angular shell is equivalent to closed pointwise conditions on $B$ alone: MHS, $r\le2$, (E), and compact leaves.
  The normalized generator $u=K/A=X_{ij}/a_{ij}$ and $\eta=d\Psi/A=\beta_{ij}/a_{ij}$ are functions of $B$.
- The only rigidity input is the axis theorem [9bf982ee]. The shell supplies conditions that analyticity transports;
  an elliptic closed line always exists inside (the given axis, or an extremum of a waveform invariant). This places
  X161/X162's theorem as the single local obstruction, in line with the R23 aim.
- For smooth fields the two missing steps are exactly the two crossings of flux surfaces (seed, extension). Inside the
  core, smoothness is enough (results 3 and 4).
- Extension is a one-sided unique-continuation question for the linearized equilibrium operator at $B$ itself: the
  defect $[R,B]$ solves it exactly. Flux surfaces are characteristic, and the operator degenerates on resonant
  surfaces. At first order in the cylinder, uniqueness holds at simple resonances (regular singular points) and fails
  at degenerate ones (irregular singular points with a flat branch). With a second symmetry the exact problem is
  elliptic off resonances and uniqueness holds there (Proposition X2).

## What failed or is not covered, with scope

- **Smooth non-analytic fields.** Neither the seed nor the extension step is proved. Lemma 3.1 and §6 fail for flat
  transitions. See [smooth.md](smooth.md) for the two self-contained open problems. For variable-current force-free
  fields I found no proof or counterexample beyond the analytic case (an analytic variable-$\lambda$ force-free
  filling is covered by Theorem A); for the extension step there is the first-order mechanism of results 9 and 10,
  which includes a force-free example.
- **Transverse rational bands, smooth, constant pressure.** The bundle description shows that the quasisymmetry and
  transport conditions do not force $h=0$; a rotational subinterval is forced by analyticity of the enclosed solid or
  by one torus of revolution, and I found nothing else. With a pressure gradient I did not work out the analogue.
- **Theorem A′ with all lines closed** is only outlined ([proof.md §9](proof.md#9-corollary-accumulating-quasisymmetric-tori-towards-2b)):
  resonant tori, a pressure gradient, and accumulation at a regular torus outside $Z$ go through. Not covered:
  constant pressure, closed lines, non-resonant tori accumulating only at the axis or at a torus inside $Z$. There
  the notion of quasisymmetry on a single closed-line torus depends on $|\nabla s|$ along it, and the first integral
  of §5.3 cannot replace the given label.
- **No interior foliation at constant pressure.** Covered only when every field line in the enclosed solid is closed
  (outline at the end of [proof.md §11](proof.md#11-with-a-pressure-gradient-no-interior-foliation-is-needed), via
  Epstein's theorem). Open: constant pressure with a non-closed line and no given interior tori. There the collar
  still gives an analytic integrable plane field $\operatorname{span}(B,N)$ off an analytic set; whether its toral
  leaves continue to an elliptic closed line is a question about singular analytic foliations.
- **Standalone shells** (no filling) are not touched by the method: it needs an elliptic closed line.
- **Problem X itself** (exact, in $\mathbb R^3$) is open. Results 9 and 10 are first order and in the periodic
  cylinder. No order beyond the first was computed, and the exact helically symmetric continuation of result 10 is
  only argued heuristically. The toroidal analogue was not computed; a count of conditions (heuristic,
  [smooth.md §4.1](smooth.md#41-first-order-in-the-periodic-cylinder-where-a-flat-one-sided-variation-can-start))
  says it is overdetermined: the non-resonant poloidal sidebands are slaved by zero Cauchy data on the surface and
  each must still be regular inside. So the brief's heuristic "flat one-sided solutions at a shearless rational
  surface" holds in the cylinder but should not be carried over to a torus as a one-parameter mechanism.
- The first symbolic version of the check script did not finish in ten minutes and was replaced by exact jet
  arithmetic at sample points. The check is exact at those points only, not a symbolic identity.
- **Verdict rules that failed** (all kept in `checks/`). `flat_mode.py`: the first rule (deviation from the
  first-order Liouville–Green form below 3 % on a fixed window) was not met at the outermost point (3.47 %); I
  replaced it by a convergence test after seeing the output; both are printed. `flat_mode_ff.py`, first family
  ($k=-1$, $P\ge-60$): no marginal value (FAIL; negative for that family only). `flat_mode_ff.py`, second family
  ($k=-\tfrac12$): marginal value found, but the pre-set rule "below 2 % at $r_s-r=0.01$" was not met (9.9 %,
  decreasing monotonically). The decisive test is `flat_match.py`, whose rule was fixed before its first run and met.
  `newcomb.py`: its first run printed MISMATCH on the radial row because my comparison had the wrong overall sign
  (the row is $+\tfrac1r[(f\xi')'-g\xi]$); the rerun compares coefficients and passes.

## Unfinished runs, cluster

None. No cluster request was made.

## Reproduction

- `swarm/sw run M180 swarm/M180/checks/check_E.py` (seconds; exact rational jets): [checks/check_E.txt](checks/check_E.txt).
- `swarm/sw run M180 swarm/M180/checks/newcomb.py` (seconds; exact, sympy rational functions): [checks/newcomb.txt](checks/newcomb.txt).
- `swarm/sw run M180 swarm/M180/checks/helical_gs.py` (seconds; exact): [checks/helical_gs.txt](checks/helical_gs.txt).
- `swarm/sw run M180 swarm/M180/checks/flat_match.py` (under a minute; scipy DOP853, rtol 1e-12): [checks/flat_match.txt](checks/flat_match.txt). This is the test behind result 10.
- `swarm/sw run M180 swarm/M180/checks/harmonic2.py` (seconds): the second harmonic is not marginal at $P^*$ in both examples (numerical; supports the heuristic for a helical continuation, nothing more): [checks/harmonic2.txt](checks/harmonic2.txt).
- `flat_mode.py`, `flat_mode_ff.py`, `explore_ff.py` (same command form; under a minute each): earlier comparisons and the exploration, with outputs next to them. `flat_mode_ff.py` exits 1 by its pre-set rule.

## Recommended next lanes

1. **Referee Theorem A and A′** (2–3 h, one referee). The points to re-derive independently: Lemma 2.4 (transverse
   bands), identity (E) and Lemma 3.4, the index argument of §4.2, the descent of §5.3, and that [9bf982ee] is applied
   within its hypotheses around $\Gamma'$ (closed-line tori, constant pressure). If accepted: `OPEN_QUESTIONS.md` 2.a
   becomes "No for real-analytic fillings, any pressure and current. Open for smooth non-analytic fields", and 2.b
   gets "at most finitely many tori for a real-analytic filling with a non-closed line".
2. **Problem X, toroidal first order** (4 h, cluster not needed). Results 9 and 10 give the first-order mechanism in
   the cylinder: a degenerate resonance (shearless with the stable sign of $p'$, or, force-free, twist stationary to
   second order). In a torus the count of conditions is overdetermined (one per coupled poloidal harmonic). Test this
   at leading order in the inverse aspect ratio: resonant harmonic $m_0$ with its flat branch, sidebands $m_0\pm1$
   with zero Cauchy data on the surface; can the two axis conditions be met by shaping (shift, elongation) and
   profiles? A "no" for circular large-aspect-ratio bases, with the count made rigorous, would be a first-order
   theorem for the extension step in $\mathbb R^3$. Separately (lower priority): orders two and three of the helical
   continuation in the cylinder, and the complementary theorem suggested by Proposition X1, no flat symmetry
   breaking across a sheared surface.
3. **2.b for analytic fields with two tori** (4 h). One quasisymmetric torus gives $r\le2$ and a Boozer generator on
   that torus only. Ask whether two tori, with the analytic structure between them, force $r\le2$ on $U$; Theorem A′
   then finishes when a line is not closed.
4. **Theorem A′ with closed lines**, and the quasi-analytic extension of Theorem A (o-minimal Denjoy–Carleman
   classes), as short follow-ups.
