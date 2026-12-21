# M289 result: magnetic shear on a single quasisymmetric torus

Lane M289, 20 Dec 2026, 10:01–14:01 EST. Everything new here is **CLAIM** (internal proofs, not refereed),
**internally checked** or **numerical**, as marked; "proved" refers to graph entries accepted by earlier
referees.

## Answer in short

1. **No sheared example with nested tori, and no general theorem.** I found no exact QS torus with
   $\iota'(s_0)\ne0$ in a collar or filling that is non-symmetric near it, analytic or smooth, and no proof that
   $\iota'(s_0)=0$ for all such fields.
2. **For a torus of revolution the answer is "shear forces rotation", now also for smooth fields (CLAIM).** If
   $S$ is a torus of revolution that is transverse QA or resonant QS, and $\iota'(s_0)\ne0$, then the field
   commutes with the rotation on a neighbourhood of $S$, provided the pressure is constant near $S$, or the
   local shear $\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero on $S$ and $S$ is not in the indicial exception
   of [5b9fce30](../../knowledge/graph/5b9fce30.md). Contrapositive: in these classes a field that is not
   rotational near $S$ has $\iota'(s_0)=0$. The smooth class has no more room than the analytic one there:
   the construction behind [5a842a33](../../knowledge/graph/5a842a33.md) (rotation lost with infinite-order
   contact) cannot be placed at a sheared torus. Proof: [flat.md](flat.md), Theorem F and Corollary F2.
3. **For a torus that is not of revolution the question with nested tori is open in both regularities.** Such a
   torus cannot lie in a field symmetric near it, so the question is whether a sheared equilibrium collar with a
   QS trace exists at all. QS on $S$ is a condition on the pair $(S,\mathbf B|_S)$ only, and $\iota'(s_0)$ is
   then given by an identity ((S1) below) whose right side QS does not constrain.
4. **Without the foliation, shear at a QS torus is available (numerical + CLAIM).** A QA trace with
   golden-mean transform on a torus that is not of revolution was computed at two amplitudes, to residuals
   $2\cdot10^{-10}$ and $2\cdot10^{-9}$. For every constant $\lambda$ such a trace is the trace of a unique
   analytic field with $\operatorname{curl}\mathbf B=\lambda\mathbf B$ near $S$; $S$ is a QA invariant torus of
   it; the twist at $S$ is affine in $\lambda$ and nonzero except at one value; the field has no continuous
   symmetry near $S$; invariant tori of positive measure accumulate at $S$ ([kam.md](kam.md), K1–K4). For
   $\lambda=0$ I computed the field off the torus to tenth normal order and traced field lines: their
   transform varies with the flux label at the predicted rate (N2 below). This is numerical evidence for an
   exact force-free equilibrium with one QS flux surface and shear there, with a Cantor family of tori instead
   of a collar. So nothing on $S$, and nothing on the invariant tori near it, obstructs shear. What is open is
   integrability in the gaps, at the rational slopes that accumulate at $\iota(s_0)$.
5. **Smooth versus analytic.** At a sheared torus I know no mechanism by which a smooth field can do what an
   analytic one cannot, apart from flat changes of profile functions of the label. Theorem F proves this for
   rotation defects in two cases. The one remaining smooth window for a torus of revolution is a side with
   nonconstant pressure on which the local shear has a zero on $S$
   ([ae364b1c](../../knowledge/graph/ae364b1c.md)), plus the indicial exception, which is open for analytic
   fields too.

## New statements

Notation as in [OPEN_QUESTIONS](../../OPEN_QUESTIONS.md#notation) and the brief. $R$ is the rotation field of a
torus of revolution, $N=\nabla s/|\nabla s|^2$, $\Omega$ the Euclidean volume form.

**Theorem F** (CLAIM; [flat.md](flat.md)). Smooth MHS collar of compact regular tori $S_s$, $|s|<\delta$, $R$ a
Killing field, $[R,\mathbf B]$ flat on $S_0$ (it and all derivatives vanish there). Then $[R,\mathbf B]=0$ and
$Rs=0$ on a one-sided neighbourhood $0\le s<\delta'$ if (1) $\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero on
$S_0$, with any pressure, or (2) $\iota'(0)\ne0$ and $p$ is constant for $0\le s<\delta$. Likewise for $s\le0$.
Nothing is assumed on the other side. [ff24018c](../../knowledge/graph/ff24018c.md) is the case where the defect
vanishes on one side. Case (1) is X167's Carleman proof with a second cutoff near $S_0$ (I re-read X167
§§1–6 for every use of the known side); case (2) has in addition a self-contained proof with the weight
$s^{-\tau}$.

**Corollary F2** (CLAIM; [flat.md](flat.md)). Smooth filling, $S$ a torus of revolution, $\iota'(s_0)\ne0$, $S$
either transverse QA with finite transform outside the exception [rational $\iota(s_0)$, $dp\ne0$ on $S$,
$\mathcal I=k(k+1)$, integer $k\ge2$], or resonant QS. On each side of $S$ where $p$ is constant near $S$ or
$\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero on $S$, $\mathbf B$ commutes with $R$ near $S$. Uses
[5b9fce30](../../knowledge/graph/5b9fce30.md) and [8115bb9a](../../knowledge/graph/8115bb9a.md) (proved:
the rotation defect is flat on $S$).

**Theorem V** (CLAIM; [flat.md](flat.md)). If $\mathbf J=\lambda\mathbf B$ with constant $\lambda$ (vacuum
included) near $S$, the field near $S$ is determined by the pair $(S,\mathbf B|_S)$, and every Euclidean isometry
preserving the pair preserves the field near $S$. With 8115bb9a: a transverse QA or resonant QS torus of
revolution in such a region has a rotational neighbourhood, with or without shear, at rational or irrational
transform. In a vacuum region that reaches the axis the field is then $c\nabla\phi$.

**Trace principle and shear identity** (internally checked; [shear.md](shear.md)). On an irrational torus, QS,
its helicity and profile depend only on $(S,\mathbf B|_S)$; the QS trace equations are two equations (T) for an
embedding of $T^2$. In Boozer coordinates, with $\tau_g$ the geodesic torsion of the field lines on $S$,
$$\frac{\iota'(\psi_0)}{G+\iota I}=\Big\langle\frac{\mathbf J\cdot\mathbf B/|\mathbf B|^2-2\tau_g}{|\nabla\psi|^2}\Big\rangle .\tag{S1}$$
On a QS torus $\mathbf J\cdot\mathbf B/|\mathbf B|^2$ is explicit in $I',p'$ and $b$ ((S2) in shear.md).
Consequences: in vacuum $\iota'=-2G\langle\tau_g/|\nabla\psi|^2\rangle$ is a functional of the trace; with
$\mathbf J=\lambda\mathbf B$ it is affine in $\lambda(s_0)$ with nonzero slope, so every real value is compatible
with a given trace at first normal order; with pressure it is affine in $(I',p')$. No sign and no vanishing is
forced on $S$. (S1) is the classical relation between transform shear and local shear; what is used here is
its form on one torus. Checks: symbolic on a screw pinch with arbitrary profiles ([shear_check.py](shear_check.py),
both residuals identically zero); numerical on a Solov'ev equilibrium with pressure
([s1_torus.py](s1_torus.py), [s1_torus.txt](s1_torus.txt)): on four surfaces the two sides agree to
$2\cdot10^{-13}$ while the current and torsion terms are 6 to 60 in size and cancel to 0.47.

**Propositions K1–K4** (CLAIM; [kam.md](kam.md)). Let $(S,X)$ be an analytic torus with an analytic tangent
field whose one-form $X^\flat|_S$ is closed. K1: for each real $\lambda$ there is a unique analytic
$\mathbf B_\lambda$ near $S$ with $\operatorname{curl}\mathbf B_\lambda=\lambda\mathbf B_\lambda$,
$\mathbf B_\lambda|_S=X$ (Cauchy–Kovalevskaya and Holmgren). K2: if $(S,X)$ is a QS trace with Diophantine
$\iota$, $S$ is a QS invariant torus of $\mathbf B_\lambda$ with twist
$T(\lambda)=(G+\iota I)(\lambda a_1-2a_2)$, $a_1=\langle|\nabla\psi|^{-2}\rangle>0$,
$a_2=\langle\tau_g|\nabla\psi|^{-2}\rangle$. K3: if $T(\lambda)\ne0$, invariant tori of positive measure
accumulate at $S$ (twist theorem). K4: if $S$ is not a torus of revolution and $\iota$ is irrational, no
Killing field commutes with $\mathbf B_\lambda$ near $S$.

**N1** (numerical; [trace.py](trace.py)). Torus $r=r_0(1+\epsilon\cos(2t-p))$ about the circle of radius
$R_0=1$, $r_0=0.3$; QA trace with $\iota=(\sqrt5-1)/2$, $G=1$.

| $\epsilon$ | modes (pol., tor.) | residual of (T), solve grid / finer grid | $\varphi$-variation of $\lvert\mathbf B\rvert$ | $a_1$ | $a_2$ | $\lambda_*$ | file |
|---|---|---|---|---|---|---|---|
| 0.002 | 32, 4 | 4.5e-7 / 4.9e-7 | 1.2e-8 | 11.80448936 | −6.61111315 | −1.12010151 | (screen, in NOTES) |
| 0.002 | 48, 6 | 1.25e-9 / 1.25e-9 | 3.0e-11 | 11.8044893565 | −6.6111131503 | −1.1201015056 | trace_eps002.txt |
| 0.002 | 64, 6 | 1.85e-10 / 1.85e-10 | 1.8e-12 | 11.8044893565 | −6.6111131503 | −1.1201015056 | trace_eps002.txt |
| 0.005 | 32, 8 | 1.04e-5 / 1.04e-5 | 1.9e-7 | 11.9530975498 | −6.6417658778 | −1.1113045552 | trace_eps005.txt |
| 0.005 | 48, 8 | 1.21e-7 / 1.21e-7 | 2.2e-9 | 11.9530981131 | −6.6417659776 | −1.1113045195 | trace_eps005.txt |
| 0.005 | 64, 8 | 2.08e-9 / 2.25e-9 | 2.9e-11 | 11.9530981132 | −6.6417659777 | −1.1113045195 | trace_eps005_M64.txt |

Residuals are in units of $r_0^2$. $\lvert\mathbf B\rvert$ on $S$ ranges over $[0.777,1.481]$;
$I/G=0.0646187$ and $0.0646732$: the field near $S$ encloses a net toroidal current. Fourier coefficients of the
angle map decay geometrically: by about 55 per toroidal order at $\epsilon=0.002$, by 30 falling to 10 at
$\epsilon=0.005$, and to $10^{-14}$ at poloidal order 64. Twist at $\lambda=0$: $T(0)=13.7503$ and $13.8145$
with the label increasing inward, that is $|\iota|$ decreases outward, $\psi\,\iota'/\iota\approx-1.02$.
A second evaluation from positions only, with FFT derivatives ([trace_verify.py](trace_verify.py),
[trace_verify.txt](trace_verify.txt)), gives residuals $1.3\cdot10^{-9}$ and $2.4\cdot10^{-9}$ for the saved
traces (48, 6) and (64, 8), $X^\flat$ with constant components to $10^{-10}$, and the points on the surface to
$4\cdot10^{-16}$. Pipeline check on tori of revolution
([trace_base.py](trace_base.py), [trace_base.txt](trace_base.txt)): $T(0)\psi/\iota-1=2.4\cdot10^{-2},
1.0\cdot10^{-2},2.5\cdot10^{-3},6.3\cdot10^{-4}$ for $r_0=0.3,0.2,0.1,0.05$, the expected $(r_0/2R_0)^2$
approach to the line-current law $\iota\propto1/\psi$.

Limits of N1: the amplitudes are small (0.2% and 0.5% of the minor radius). At $\epsilon=0.05$ the iteration did
not converge at the resolutions tried (poloidal and toroidal order up to 14): the angle map approached a fold.
The linearised trace problem has a large, poloidally broad response (kam.md). The trace is a numerical
solution, not a proved one, and its analyticity is inferred from the geometric decay of the coefficients.

N2PARAGRAPH

## Table

"Rev": the set $S$ is invariant under the rotations about a line. "Gen": it is not. Shear $\iota'(s_0)\ne0$ is
assumed in every row. "Rotational near $S$" means $[R,\mathbf B]=0$ on a neighbourhood of $S$, so neither (A)
nor either version of (S) has an example in that cell. For Gen the field is non-symmetric on every neighbourhood
of $S$ automatically (kam.md K4 at irrational transform; in general a commuting Killing field is tangent to the
tori by shear and zero flux, and a compact invariant torus is one of revolution), so (A) and strict (S) ask for
existence only.

| $S$ | QS type | pressure near $S$ | (A) analytic through the axis | (S) smooth, strict | evidence |
|---|---|---|---|---|---|
| Rev | resonant, any helicity (then $\mathbf B=G\rho^{-2}\partial_\phi$ on $S$, $\iota(s_0)=0$, $p'(s_0)=0$) | any | no example: $\mathbf B$ rotational on $U$ | rotational near $S$ on each side where $p$ is constant near $S$ or $\Omega(N,\mathbf B,[N,\mathbf B])\ne0$ on $S$; **open** on a side with nonconstant $p$ and a zero of $\Omega$ | (A) proved, 8115bb9a. (S) CLAIM, F2 |
| Rev | resonant | constant $\lambda$ (vacuum included) | same | rotational near $S$; no shear hypothesis needed | CLAIM, Theorem V |
| Rev | transverse QA, irrational $\iota(s_0)$ | vacuum, or force-free with any smooth $\lambda(s)$ | no example: rotational on $U$ (no shear hypothesis) | rotational near $S$ | (A) proved, 5b9fce30. (S) CLAIM, F2a |
| Rev | transverse QA, irrational $\iota(s_0)$ | $p$ not constant near $S$ | no example | rotational near $S$ if $\Omega\ne0$ on $S$; **open** otherwise | (A) proved, 5b9fce30. (S) CLAIM, F2b |
| Rev | transverse QA, rational $\iota(s_0)$, outside the exception | as the two rows above | no example | as the two rows above | same |
| Rev | transverse QA, rational $\iota(s_0)$, $dp\ne0$, $\mathcal I=k(k+1)$, $k\ge2$ | $dp\ne0$ on $S$ | **open**; the defect has finite order $k$ on $S$ | **open** | 5b9fce30 (necessary condition only) |
| Rev | transverse, $N\ne0$ | any | **open**; the trace is not rotation-invariant, treat as Gen | **open** | not covered by 8115bb9a |
| Gen | resonant, any helicity | $p'(s_0)=0$ forced | **open**. Constraints: $\mathbf B\cdot\nabla\lvert\mathbf B\rvert^2$ has normal order one somewhere on $S$; spectral growth conditions of X170; excluded for separated total pressure | **open**; first constraint also holds | bde114cd, 8b534d33, 63f3e5d1, 9fb472d0 (proved) |
| Gen | transverse, irrational $\iota(s_0)$, any helicity | vacuum | **open** with nested tori. $\iota'$ is a trace functional; the field near $S$ is the unique harmonic extension of the trace. Exact sheared vacuum families tested so far have no QS torus. Without nested tori: K1–K4 with N1 | same as (A) on the collar: the field is analytic there | (S1) internally checked; Theorem V, K1–K4 CLAIM; N1 numerical; b640a3af, 0d9f7da2 proved |
| Gen | transverse, irrational | constant $\lambda\ne0$ | **open** with nested tori. Field determined by trace and $\lambda$; $\iota'$ affine in $\lambda$. Without nested tori: K1–K4 with N1, any twist | same as (A) on the collar | same |
| Gen | transverse, irrational | force-free, $\lambda(s)$ not constant | **open**. All-order approximate sheared QH trace exists (force residual flat on $S$) | **open** | 0abde6c6 |
| Gen | transverse, irrational | $dp\ne0$ | **open**. Excluded for separated total pressure (irrational QS forces locally constant $\iota$). Formal all-order sheared deformations of the X148 QA and QH examples, convergence unknown. Landreman's sheared family has no QS torus | **open** | 9fb472d0, a8cbc327 proved; 7b714b57 |
| Gen | transverse, rational | any | **open**. Line-mean form of (S1) on each closed line; at integer $\iota$ the identity of 07660800; separated total pressure leaves only this row, with the restrictions of 9fb472d0 | **open** | 07660800, 9fb472d0 |

**One-sided version of (S)** ($\mathbf B$ commutes with a rotation on one side of $S$ only). Then $S$ is a torus
of revolution and QA automatically, and the question is continuation of the rotation. Excluded when
$\Omega(N,\mathbf B,[N,\mathbf B])\ne0$ on $S$ or the far side has constant pressure (proved, ff24018c). Open
exactly when the far side has nonconstant pressure and $\Omega$ has a zero on $S$ (ae364b1c). This lane adds
nothing to that case; two attempts failed (below).

**Reading of (S).** The brief's wording, "no Killing field commuting with $\mathbf B$ on any open set meeting
$S$", also forbids symmetry on small patches. None of the statements above uses that part; they concern
symmetry on one-sided or full neighbourhoods of $S$.

**Boundary cases outside the table.** Zero shear: non-symmetric single QS tori exist, also analytic (99f4cd15,
2c218e3f, d4dd018b, 7a6b145b); all have closed lines. I know no exact QS trace with irrational transform on a
torus that is not of revolution; N1 is numerical. Symmetric fields: every torus of a rotational field is QA with
any shear; 5a842a33 has a sheared QA interval inside a rotational region. Constant $|\mathbf B|$ on $S$ (not QS
in the brief's sense): for axisymmetric fields M280's referee reports that transverse order at least 3 forces
nonzero shear and order 2 allows zero shear (ORCH message of 10:12, not checked here).

## Where a sheared QS torus could still live

- **(A)**: on a torus of revolution only in the indicial exception; otherwise on a torus that is not of
  revolution, or with $N\ne0$. Analytic sheared non-symmetric fillings with nested tori exist (Landreman's
  family, the vacuum family of Sengupta et al.), but none of their tori is QS (a8cbc327, b640a3af, 0d9f7da2).
  2baabc0b stays open.
- **(S), strict**: the same places, and in addition a torus of revolution with a side of nonconstant pressure
  where the local shear has a zero on $S$. On a collar of constant $\lambda$ the smooth and analytic questions
  coincide.
- The step that is missing in every open cell is the same: exactness of the normal continuation of a QS trace
  across the rational tori that accumulate at $S$. On $S$, to all formal orders, and on the invariant tori of
  K3, nothing obstructs shear. For constant $\lambda$ the open question is concrete: is there an analytic QS
  trace whose extension $\mathbf B_\lambda$ is integrable near $S$.

## What failed

1. **No example with nested tori.** Soft constructions do not give one: a flat non-symmetric change at a
   sheared torus of revolution is excluded by Theorem F in its two cases; X167's loss of rotation needs a band
   of constant rational transform, whose edge has $\iota'=0$; two rotations about different axes on the two
   sides of $S$ would both preserve $S$.
2. **ae364b1c in flat form** (pressure and a zero of the local shear). Shifting $N$ by a multiple of the tangent
   $T$ to change the local shear by a coboundary, and replacing $\mathbf J$ by $\mathbf J+\kappa(s)\mathbf B$,
   both leave one extra tangential derivative in the div–curl bound. The weight $s^{-\tau}$ of proof (b) was not
   carried through X167's pressure estimates. Scope of the failure: these two devices only.
3. **Uniqueness for two fields** with the same trace and the same profile $\lambda(\psi)$ on a sheared
   constant-pressure collar (the analogue of Theorem F without a Killing field): not proved. The difference
   satisfies the same identities up to a term $w\cdot\nabla u$ that is quadratic and flat, but enters with the
   large parameter $\tau$; I could not absorb it. This would make precise that the smooth class adds only
   profile functions, and that the gaps of K3 cannot be repaired by a smooth field.
4. **The trace solve at amplitude 0.05** (above). Scope: one deformation, isotropic truncation up to order 14.
5. **General tori with nested surfaces**: no theorem and no reduction beyond the trace principle, (S1) and K1.

## Runs and requests

All local, cores 10–11, through `swarm/sw run M289 swarm/M289/<script>`:

| script | what | output | outcome |
|---|---|---|---|
| shear_check.py | (S1) and equation (1), screw pinch, symbolic | shear_check.txt | PASS |
| s1_torus.py | (S1), Solov'ev equilibrium, numerical | s1_torus.txt | PASS, $2\cdot10^{-13}$ |
| trace.py 0.002 6 48 64 | N1 | trace_eps002.txt | PASS |
| trace.py 0.005 8 32 48 | N1 at larger amplitude | trace_eps005.txt | FAIL by the script's threshold $10^{-8}$: residual $1.2\cdot10^{-7}$ at order 48 |
| trace.py 0.005 8 48 64 | the same, order 64 | trace_eps005_M64.txt | PASS, $2.1\cdot10^{-9}$ |
| trace_base.py | twist evaluation on tori of revolution | trace_base.txt | PASS |
| trace_verify.py (two saved traces) | second evaluation of (T) | trace_verify.txt | PASS |
| extend.py (three saved traces) | N2 | extend_eps0.txt, extend_eps002.txt, extend_eps005.txt | N2OUTCOME |
| trace_probe.py 0.005 10 | which modes carry the residual | (screen, in NOTES) | diagnostic |

Saved traces are in `out/*.npz`. Earlier calls of trace.py with isotropic truncation (amplitudes 0, 0.05, 0.005)
and the first two calls of extend.py are described in NOTES.md; their output was not saved or was overwritten
by the later run of the same case. No run is unfinished. No cluster request was made.

## Ideas not pursued

- Prove existence of analytic QS traces with Diophantine transform near a QA torus of revolution (a KAM scheme
  for (T); the linearisation is a Jordan block along $v$, solvable mode by mode in the toroidal number).
- With extend.py, look for the resonant gaps of $\mathbf B_0$ near $S$ (Poincaré sections at the low-order
  rationals near the golden mean), then vary the surface to close the lowest ones: a numerical approach to the
  integrability question for constant $\lambda$. The same for $\lambda\ne0$ needs the vector version of the
  normal series.
- Larger amplitudes by continuation in $\epsilon$, other deformations, and a trace without net current
  ($I=0$), which is not near a torus of revolution.
- The indicial exception: whether $\mathcal I=k(k+1)$ can hold on $S$ in a field that is not rotational. The
  helical screw pinch realises the same indicial mechanism, but symmetric.
- Theorem F for pressure without the local shear condition, with the singular weight.

## Suggested edit (for the orchestrator, not made here)

OPEN_QUESTIONS 2.c could say that for a torus of revolution the smooth answer "no" cannot be improved to a
field non-symmetric near $S$ in the classes of Corollary F2 (CLAIM), that for other tori the question with
nested surfaces is open in both regularities, and that without nested surfaces a sheared QA torus in a
force-free field is supported numerically (kam.md).
