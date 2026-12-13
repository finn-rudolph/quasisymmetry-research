# The smooth case: what survives, and the two open problems

Setting and notation as in [proof.md §0](proof.md#0-statement), with $B$ only smooth. Evidence levels are given per
item. "Shell" always means the angular shell $s_1<s<s_2$ of the brief.

## 1. What survives without analyticity (CLAIM, proofs in proof.md §2)

Magnetic-time analyticity [6102a54e] is enough for everything in [proof.md §2](proof.md#2-waveforms-on-a-smooth-equilibrium):

- the codistribution $\mathcal D=\operatorname{span}\{dF_k\}$, $F_k=B^k(|B|^2)$, its rank and its kernel are invariant
  under the field-line flow (Lemma 2.1);
- on an irrational torus the rank is constant and the kernel line $N$ is tangent everywhere or nowhere (Lemma 2.2);
- tangent implies the Boozer form (Lemma 2.3), with no pressure gradient needed;
- if the rank is at most two on a core solid $V_{s_0}$, **an irrational torus of rank two in it is never transverse
  to $N$** (Lemma 2.4). The proof only uses that the given tori shrink to a closed line;
- **Proposition 2.5.** If on a core tube $V_{s_0}$ all triple products $\det(\nabla F_i,\nabla F_j,\nabla F_k)$
  vanish, irrational tori are dense, and no torus lies in $Z_1\cup Z_\parallel$, then $B$ is rotationally symmetric on
  $V_{s_0}$. This is a pressure-free form of "triple product implies axisymmetry" for a filled smooth tube.

So for smooth fields the weak, pointwise condition $r\le2$ near the axis already gives the rotation when irrational
tori are dense. What a smooth field lacks is any link between the shell and the core.

## 2. Where the analytic proof uses analyticity in space

| Step of [proof.md](proof.md) | Use | Smooth status |
|---|---|---|
| Lemma 3.1 | The identity theorem carries $r\le2$, $dp(X_{ij})=0$ and (E) from the shell across the flux surfaces to the core. | **Fails.** Each identity is a closed differential condition on $B$ that can hold on $s>s_1$ and fail on $s<s_1$ with a flat transition. This is the seed step. |
| Lemma 3.2 | A rational plateau spreads to all of $U$. | Fails; a smooth $\iota$ can have plateaus and irrational bands. Not needed if irrational tori are dense near the axis. |
| Lemma 3.3, §5.3 descent | Finitely many exceptional tori; finitely many critical components; even number of half-branches. | Fails; isodynamic or rank-one tori may accumulate. Could be replaced by hypotheses as in Proposition 2.5. |
| Lemma 4.1, §4.2 | The phase $\theta$ and the form $\gamma$ extend from a rank-one shell to the whole enclosed disk, where the index argument runs. | Fails. On the shell alone the section is an annulus and the index argument gives nothing. |
| §6 | The identity theorem carries $[R,B]=0$ from a core tube to $U$. | **Fails.** This is the extension step. |

## 3. The open seed problem

**Problem S (standalone smooth shell).** Let $(B,p)$ be a smooth equilibrium, $B\neq0$, on a neighbourhood of a
compact shell of nested regular tori $S_s$, $s_1\le s\le s_2$, with $p$ constant on each, and let every $S_s$ be
angular quasisymmetric with one primitive helicity and nonconstant strength. Is the generator $K$ the restriction of
a rotation field on some open sub-shell?

By [22ddbfcd] a rotation on an open sub-shell gives it on the whole shell. Known positive cases:

- an open resonant sub-band [b018fce0];
- the shell bounds a vacuum solid [ff4c5d30];
- one torus of the shell is a torus of revolution with rotational strength [adc439ff];
- $K(|K|^2)=0$ on a full-profile shell [6628b8e7];
- **new: the shell lies in a real-analytic filled equilibrium** (Theorem A), with any pressure or current;
- **new: the smooth equilibrium is filled and the three identities of Lemma 3.1 hold on a core tube** with dense
  irrational tori and no torus in $Z_1\cup Z_\parallel$ (Proposition 2.5 uses only $r\le2$).

What stays open is exactly the case where nothing connects the shell to an elliptic closed line: a shell with no
filling, or a filling that is non-analytic between the shell and every elliptic closed line. A local theorem
(analytic $B$ on the shell only) would close it for analytic fields; this is the standalone question
[5c4e1065], [2f603818]. The new objects of the analytic proof exist on any smooth shell and may help there:

- the normalized generator $u=K/A$ and the closed form $\eta=d\Psi/A$ are determined by $B$ alone where $r=2$ and
  $A\ne0$: $u=X_{ij}/a_{ij}$, $\eta=\beta_{ij}/a_{ij}$. So the shell hypothesis is equivalent to three closed
  pointwise identities on $B$ (Lemma 3.1) plus periodicity. A standalone analytic shell is therefore the same as a
  solution of the overdetermined system "MHS, $r\le2$, (E)" on an open set with compact leaves.

### Transverse rational bands

Let the shell have $\iota\equiv p_0/q_0$ with $Mp_0\neq Nq_0$ on a band. I treat constant pressure on the band; with a
pressure gradient the period below varies with $s$ and $\tilde B$ no longer preserves $B^\flat$, and I did not work
out the analogue. The band then has this exact description (CLAIM; derivation in
[proof.md §5.3](proof.md#5-rank-two) and the lines below):

- $\tilde B=B/|B|^2$ generates a free circle action of constant period $T=\oint B\cdot dl$. The band is a principal
  circle bundle over an annulus $\mathcal A$ with area form $\bar\omega$ ($\pi^*\bar\omega=\iota_B\Omega$), and
  $\alpha=B^\flat$ is a connection form with curvature $\lambda\bar\omega$; $\lambda=J\cdot B/|B|^2$ is a function on
  $\mathcal A$.
- The shell tori are the preimages of the closed level curves of a function $\Psi$ on $\mathcal A$, and
  $K=\operatorname{hor}_\alpha(X_\Psi)+A(\Psi)\tilde B$ with $X_\Psi$ the Hamiltonian field of $\Psi$ for $\bar\omega$.
  Any such $K$ commutes with $\tilde B$ and preserves $|B|^2\Omega=\alpha\wedge\pi^*\bar\omega$.
- $\mathcal L_K\alpha=(\lambda+A'(\Psi))\,d\Psi$, so the defect is $h=-(\lambda+A')$: it is nonzero exactly when
  $\lambda$ varies along the level curves of $\Psi$. Transport ($Bh=0$) is automatic and gives nothing more.
- The only remaining conditions are $K(|B|^2)=0$ and flatness of the metric.

Hence on a transverse rational band **nothing in the bundle structure forces $h=0$**, and a rotation needs $h=0$
first (a rotation preserves $B^\flat$). What does force a rotational subinterval, without quasisymmetry at the core:

1. real-analyticity of $B$ on the solid enclosed by the band (Theorem A, case 5.3). The mechanism is: all lines
   close on the solid; the shift-invariant functionals of the waveform are analytic first integrals constant on the
   band tori; one of them has an elliptic closed line $\Gamma'$ in the solid (not necessarily the given axis);
   identity (E) makes the tori around $\Gamma'$ Boozer; the filling theorem applies around $\Gamma'$;
2. one torus of revolution with rotational strength [adc439ff].

For a smooth non-analytic constant-pressure band I found no further mechanism. This is the sharpest form of the open
seed problem: **a smooth force-free band of closed lines, quasisymmetric with $\lambda$ varying along the tori.**

## 4. The open extension problem

**Problem X (flat symmetry breaking across a flux surface).** Does there exist a smooth equilibrium $(B,p)$ on a
solid torus $U$, with $B\ne0$ and nested tori filling $U\setminus\Gamma$, and a rotation field $R$ with $[R,B]=0$ on
$\{s>s_1\}$ but not on $\{s<s_1\}$?

- A positive example answers 2.a and both versions of 2.b positively (take any non-resonant axisymmetric shell).
- By Theorem A no such $B$ is real-analytic on $U$. More precisely $[R,B]$ vanishes to infinite order on $S_{s_1}$.
- By [88a3983a] an example cannot be assembled from pure-type shells without $B=0$ between them.
- First order, in the periodic cylinder ([brief tests](brief/)): no flat one-sided variation at a band of closed
  lines with either a pressure gradient or $\lambda_0'\neq0$; a regular ODE off resonance. Not tested: toroidal
  coupling, and a shearless rational surface with a Suydam-stable pressure gradient, where Newcomb's equation has an
  irregular singular point with flat one-sided solutions (heuristic, classical).
- The waveform machinery gives no obstruction here: every identity of Lemma 3.1 holds trivially on the symmetric
  side and is not required on the other.

I did not find a proof or a construction. The statement is a unique-continuation question for the linearized and
nonlinear equilibrium equations across a characteristic surface, and the natural place for a counterexample is the
irregular singular point above.

## 5. Ideas not pursued

- **Quasi-analytic classes.** Lemmas 3.1, 3.2 and §6 only need the identity theorem, and Lemma 3.3 and the descent
  need tame geometry. Both hold in o-minimal structures generated by quasi-analytic Denjoy–Carleman classes
  (Rolin–Speissegger–Wilkie). Theorem A plausibly extends to equilibria definable in such a structure. Not checked.
- **Analytic shell with a smooth core.** If $B$ is analytic on a neighbourhood of the closed outer solid
  $\{s\ge s_1'\}$ only, the proof gives nothing, because no elliptic closed line is reached.
