# M311 · Theorem Q without closed lines: one torus, its strength and the transform profile

Read `rules/COMMON.md` and `rules/LANE.md`. This lane is outside the aim of round R25; the user agreed to it
(20 Dec) as the X314 referee's recommended next lane 1.

## The problem

Let $\mathbf B,\tilde{\mathbf B}$ be nowhere-zero real-analytic force-free fields ($\mathbf J=\lambda\mathbf B$),
each with its own collar of nested regular magnetic tori, sharing one regular magnetic torus $S$. Where the
transform varies, irrational tori are dense, so $\lambda$ is a function of the label. Assume:

- $|\mathbf B|=|\tilde{\mathbf B}|$ on $S$, as functions of the point;
- the same transform at $S$, with the same orientation of the lines;
- the same transform profile $\iota(\psi)$, with $\psi$ the toroidal flux measured from $S$ (the problem is about
  a collar, so no axis flux is used).

**Question.** Do the fields coincide on the common connected domain? Treat separately:

1. $\iota(S)$ irrational;
2. $\iota(S)$ rational and $\iota'(S)\ne0$ (this is the case the referee asked for first; resonant QS tori are
   rational);
3. $\iota(S)$ rational, with $\iota-\iota(S)$ of finite order $j\ge2$ in $\psi$.

Then say what survives in smooth regularity. Also, if there is time, take the MHS case with nonconstant pressure,
with the pressure profile given as well. Say which class each result covers. A counterexample (two distinct fields
with the same data) is as welcome as a theorem.

## What is known that this problem needs

- **Theorem Q** ([X314 REVIEW](../X314/REVIEW.md), Q1–Q2, ACCEPTED; proof in [trace.md](../X314/trace.md) §§1–3,
  with [finite.md](../X314/finite.md) §1). In an analytic filling where all lines close, the strength on one regular
  torus and the oriented primitive orbit class fix a constant-pressure field; in smooth regularity the difference
  is flat at $S$.
  - §1 recovers the tangent field.
  - §2 gives the first-differing-jet identities: the leading coefficient $C$ is tangent, and
    $\eta=C^\flat|_{TS}$ is closed with $\mathcal L_{\mathbf B}\eta=0$ (and $\eta(\mathbf B)=-p'$-type terms with
    pressure).
  - §3 closes the argument with the return over a closed orbit. Only §3 needs closed lines on the collar.
- **The referee's lemma** ([X314 REVIEW](../X314/REVIEW.md), "Bearing on M281 and M289", CLAIM with proof). On any
  magnetic torus, equal strength and positively proportional asymptotic cycles give equal tangent fields. So on an
  irrational torus $|\mathbf B|_S$ and $\iota$ fix the trace. The referee's open question 1 (same file, "Open
  questions") notes that at constant pressure the leading difference is $a(d\theta-\iota\,d\varphi)$ with one
  constant per order, to be fixed by the profile.
- **Constant $\lambda$** ([M289 result](../M289/result.md), Theorem V and K1–K2, CLAIM; files
  [flat.md](../M289/flat.md), [kam.md](../M289/kam.md)). The trace and $\lambda$ determine the field (Cauchy–Kovalevskaya
  and Holmgren). The twist at a QS trace is $(G+\iota I)(\lambda a_1-2a_2)$ with $a_1>0$, so $\iota'(S)$ fixes
  $\lambda$.
- **Nonconstant $\lambda(\psi)$** ([M289 NOTES](../M289/NOTES.md), "What failed" item 3). With the same trace and
  the same $\lambda$ profile, formal uniqueness "by a div–curl induction is easy" (not written). The smooth
  (Carleman) step failed, because the difference carries a nonlocal term through $\lambda(\psi)-\lambda(\tilde\psi)$.
- **Pressure, rational tori.** The indicial exception $\mathcal I=k(k+1)$ of
  [5b9fce30](../../knowledge/graph/5b9fce30.md) (transverse QA on a torus of revolution, rational, $dp\ne0$) shows
  that at rational tori with pressure the normal expansion can have extra solutions at integer orders.
- **First test** ([brief/slab_kernel.py](brief/slab_kernel.py), [output](brief/slab_kernel.txt), exact over
  $\mathbb Q$). This is the linearised force-free slab at a resonant surface, with the same $\lambda$ profile, a
  single helical harmonic, and power series to order 9.
  - With shear, no nonzero solution vanishes on $S$, and no nonzero solution has $b=O(x)$.
  - Without shear ($\lambda(0)=0$, so $k\cdot\mathbf B\sim x^2$), there is a one-parameter solution with
    $b=O(x)$ and $b\ne O(x^2)$. It has the same trace and the same profile.

  So the slab suggests that case 2 is rigid and that case 3 is not, at the linear level. It is a symmetric model:
  the lane must establish case 3 in 3D, including at the nonlinear level, and not take the slab's word for it.

## What is wanted

- A theorem for each of cases 1–3 with exact hypotheses, or an explicit non-uniqueness. In case 3, determine
  whether the linear mode of the first test persists to all orders in a nonsymmetric field. If it does, two
  distinct analytic fields share the trace and the profile.
- Smooth regularity: at least flatness of the difference at $S$. Say whether more holds, or give a smooth
  non-uniqueness that is not a flat change of the profile.
- Grades and evidence as in `rules/COMMON.md`. Write each proof out; the referee will read it line by line.

**If it works.** In the covered classes, a force-free field at a sheared torus is determined by
$(S,|\mathbf B|_S,\iota(\psi))$, and the QS trace of M289 then admits at most one continuation per profile.
Any isometry preserving $S$, $|\mathbf B|_S$ and the orientation preserves the field near $S$, for any torus and
nonconstant $\lambda$. This extends Theorem V and 5b9fce30. A sheared QS torus
([2baabc0b](../../knowledge/graph/2baabc0b.md), M289) is then not excluded: the question becomes one of existence,
namely whether the unique continuation keeps nested tori across the rationals that accumulate at $S$. A
counterexample can still live there, and at tori where uniqueness fails (case 3, and pressure at indicial
exceptions).

**If it fails.** The non-uniqueness modes are hidden freedom at fixed trace and profile. That freedom is a free
parameter for constructions at one QS torus (M289, M295, M302), and it marks the class where Q-type rigidity
cannot be used.

## Setup

Repository lane in the main checkout. Opus xhigh, cores 4–5, 3 GB, 4 h. The lane has the cluster
(`rules/CLUSTER.md`).

## Reading

- [swarm/X314/REVIEW.md](../X314/REVIEW.md): Q1–Q2, "Bearing on M281 and M289", open question 1;
  [swarm/X314/trace.md](../X314/trace.md) §§1–3.
- [swarm/M289/result.md](../M289/result.md) (Theorem V, K1–K2, (S1)); [kam.md](../M289/kam.md) K1–K2;
  [NOTES.md](../M289/NOTES.md), "What failed" item 3.
- [BRIEF_NOTES.md](BRIEF_NOTES.md): the brief writer's unchecked sketch of case 1.
