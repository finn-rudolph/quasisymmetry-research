# M290 result: sums of quasisymmetric fields (Question 4)

Lane M290, 2026-12-20, 10:12–14:12 EST. Brief: [BRIEF.md](BRIEF.md). Evidence levels as in `rules/COMMON.md`.
**Proof** means a complete argument written here, internally checked, not refereed. **Exact** means python-flint
ball arithmetic at 212 bits ([code/jets.py](code/jets.py), [code/cjets.py](code/cjets.py)), internally checked. A ball that
excludes 0 certifies $T\ne0$ at the point. Notation: $h_{\mathbf u}=L_{\mathbf u}g$, $F=|\mathbf B|^2$, $G=\mathbf B(F)$,
$H=\mathbf B(G)$, $T=\det(\nabla F,\nabla G,\nabla H)$. $\Sigma$ is a flux surface, so $T\Sigma=\mathrm{span}(\mathbf B,\mathbf u)$.

## 0. Main findings, most important first

1. **(B) is false as posed. The exceptions are Euclidean translates of a single symmetric Beltrami field (§5.6).**
   They use the two families of $\gamma=0$ modes ($w=x+iy$, all times $e^{i\lambda z}$): $N_j=w^j(1,i,0)$, mode
   $(j+1,\lambda)$, and $M_n$ with $B_z=\bar w^n$, mode $(-n,\lambda)$.
   - **E1:** $B_0=0$, $\mathbf B_1=\mathrm{Re}[c_0N_0]$, $\mathbf B_2=\mathrm{Re}[c_1N_1]$. The sum is $N_1$ about the parallel axis
     $w=-c_0/c_1$.
   - **E2:** $B_0=0$, $\mathbf B_1=\mathrm{Re}[c_0M_0]$ ($\partial_\theta$-invariant), $\mathbf B_2=\mathrm{Re}[c_1N_0]$. The sum is the
     axisymmetric field $M_0$ about a parallel axis. Found during the write-up; checked exactly: $T$ is $\le3\cdot10^{-60}$
     and the ball contains 0 at 9 point–amplitude pairs, and the near misses are certified nonzero.
   - **E3:** $B_0=bL$ (Lundquist), $\mathbf B_1=b\,(L(\cdot-a)-L)$, which is $z$-invariant, and $\mathbf B_2=\mathrm{Re}[cN_0]$. The sum is
     invariant under the screw about the axis through $a$.

   If "screw" is read strictly ($m_ik_i\ne0$), E1 alone remains: its summands are the genuine screws $(1,\lambda)$ and
   $(2,\lambda)$. E2 uses a rotation and E3 a translation.
   All three are Killing-QS, so none is a non-Killing example. Among Euclidean images of symmetric fields these are
   the only ones whose decomposition about the axis has exactly two symmetry classes (Prop. B5). Vacuum has none. Every
   other sum tested is not weakly QS (exact certificates, §5.4–5.5). These certificates cover all amplitudes, except
   for a few $\gamma=0$ pairs that are certified only at sample amplitudes (§8). A random census of 354 further pairs,
   with $m\le8$, rational $k$ and all $N_j,M_n$ for $j,n\le5$, found no other exception. The small-amplitude exception of
   the proved theorem B1, the infinitesimal translation mode, is exactly the first-order shadow of E3.
2. **(A1) holds (proof, §2).** If $\mathbf u$ is shared and the sum is weakly QS with the same $\mathbf u$, then
   $h_{\mathbf u}=0$ wherever $\mathbf B_1,\mathbf B_2,\mathbf u$ are independent. A three-dimensional isotropic span is
   impossible. Without the condition $\mathbf B_i\cdot\mathbf u=C_i(\psi_i)$ the statement fails pointwise.
3. **(A2) classification (proof, §3).**
   - Under the sum hypothesis: $\mathbf B'=a\mathbf B+\beta\,\mathbf u/|\mathbf u|^2$, with $a$ and $\beta$ first integrals and
     $\beta\,\mathbf u(|\mathbf u|^2)=0$.
   - Without the sum hypothesis the same holds on the stratum $\mathbf u(|\mathbf u|^2)=0$, $h_{\mathbf u}(\mathbf u,\nabla\psi)\ne0$. The
     brief's control pairs $\mathbf u=p'(\psi)\mathbf K$ with $p''\ne0$ lie on this stratum, so all their partners are
     $\mathbf K$-symmetric with the same flux surfaces.
   - $\mathbf u(|\mathbf u|^2)=0$ iff $\mathbf u$ is an isometry of every flux surface.
   - Force identity for $a\mathbf B+\beta\mathbf w$ (exact check).
   - Grad–Shafranov form, generic case: the toroidal-field shift $I^2\mapsto a^2I^2+c$ exists for rotations and
     translations and **not for screws**. **A sum of two equilibria sharing $\mathbf u$ is an equilibrium only if
     $\mathbf B'=a\mathbf B$, or if a vacuum field $c\nabla\phi$ is added to an equilibrium with $I'=0$.**
4. **(B) positive results.**
   - **Theorem B1 (proof).** Beltrami fields on the Lundquist background, at small amplitude, for all screw-invariant
     summands: $T\not\equiv0$ unless a summand is an infinitesimal translation of $B_0$.
   - **Theorem B2 (vacuum, small amplitude; proof, closed forms checked exactly).** On $B_0=b\hat z$, for all
     non-parallel single-mode pairs, $T\not\equiv0$ along every ray of small amplitudes. The closed forms are:
     - order 3: $c_{21}\propto k_1^3k_2(k_1^2-k_2^2)(m_1k_2-m_2k_1)$;
     - order 4 when $k_1=0$: an explicit $c_{13}$;
     - order 4 when $|k_1|=|k_2|$: $T_4=-4b^5k^2\,d\varphi_z\wedge d\varphi\wedge d(4|\nabla\varphi_z|^2-5k^2|\nabla\varphi|^2)$.
   - **Edge principle (proof).** For finite mode sums the top Fourier coefficients of $T$ do not involve $B_0$ or the
     amplitudes. Certified nonzero for 385 Beltrami pairs, 378 vacuum pairs, 86 of 91 pairs with a $\gamma=0$ mode
     $M_n$, and 338 of the 354 census pairs. So for each of them $T\not\equiv0$ for every amplitude pair and every
     $(\partial_z,\partial_\theta)$-invariant background. The pairs not covered are the structural $\gamma=0$ pairs
     $(N_0,N_j)$, $(N_0,M_n)$ and $(N_j,M_0)$.
5. **Different axes.**
   - Fields about the same circle or helix share their symmetry, so in a linear class their sums are QS (proof, §5.8).
   - For summands about different axes, the first-order obstruction is $\mathbf K_1(\Phi)\ne0$ (Lemma B7, proof).
   - Exact certificates give $T\ne0$ for: helical summands about parallel same-pitch axes and about tilted axes, the
     vacuum analogue, and circle-axis (axisymmetric) summands about parallel and intersecting axes. Same-axis controls
     give $T=0$.
6. **(C) and Question 4 (§6).** The answer is negative.
   - Superposition with a shared non-Killing $\mathbf u$ only moves within $\mathrm{span}(\mathbf B,\mathbf u)$.
   - Different symmetries do not combine. The only exceptions are sums that are, as a whole, a Euclidean image of one
     symmetric field.
   - The symmetry fields of a non-isodynamic $\mathbf B$ with dense lines are $\{f(\psi)\mathbf u\}$, which is abelian.

## 1. Identities for a QS pair

$(\mathbf B,\mathbf u)$ is a QS pair as in the brief. Since $\operatorname{curl}(\mathbf B\times\mathbf u)=[\mathbf u,\mathbf B]+\mathbf B\operatorname{div}\mathbf u-\mathbf u\operatorname{div}\mathbf B$,
$[\mathbf u,\mathbf B]=0$. Write $C=\mathbf B\cdot\mathbf u$ and $\mathbf J=\operatorname{curl}\mathbf B$.

- **(I1)** $L_{\mathbf u}\mathbf B^\flat=h_{\mathbf u}(\mathbf B,\cdot)$. So $\mathbf u(|\mathbf B|^2)=h_{\mathbf u}(\mathbf B,\mathbf B)$,
  $\mathbf u(C)=h_{\mathbf u}(\mathbf B,\mathbf u)$, $\mathbf u(|\mathbf u|^2)=h_{\mathbf u}(\mathbf u,\mathbf u)$, and $\operatorname{tr}h_{\mathbf u}=2\operatorname{div}\mathbf u=0$.
- **(I2)** $\nabla C=h_{\mathbf u}\mathbf B+\mathbf u\times\mathbf J$. This is Cartan's formula: $L_{\mathbf u}\mathbf B^\flat=dC+i_{\mathbf u}i_{\mathbf J}\mathrm{vol}$.
- **(I3)** $\mathbf B(C)=h_{\mathbf u}(\mathbf B,\mathbf B)+\mathbf J\cdot\nabla\psi$. So for a QS pair $\mathbf J\cdot\nabla\psi=0$ and
  $\mathbf J=\lambda\mathbf B+\mu\mathbf u$. Then $\mathbf J\times\mathbf B=-\mu\nabla\psi$.
  - **Force balance holds iff $\mu=-p'(\psi)$.**
  - $\operatorname{div}\mathbf J=0$ reads $\mathbf B(\lambda)+\mathbf u(\mu)=0$.
  - Equivalently, the QS-pair conditions for fixed $\mathbf u$ are: $\operatorname{div}\mathbf B=0$, $[\mathbf u,\mathbf B]=0$,
    $h_{\mathbf u}(\mathbf B,\mathbf B)=h_{\mathbf u}(\mathbf B,\mathbf u)=0$, $\mathbf J\cdot(\mathbf B\times\mathbf u)=0$.
- **(I4)** In the basis $(\mathbf B,\mathbf u)$ of $T\Sigma$, $h_{\mathbf u}|_{T\Sigma}$ has the single entry
  $h_{\mathbf u}(\mathbf u,\mathbf u)=\mathbf u(|\mathbf u|^2)$.
  - **Hence $\mathbf u(|\mathbf u|^2)=0$ iff the flow of $\mathbf u$ is an isometry of the induced metric of every flux surface.**
  - Then, by the trace, $h_{\mathbf u}=\hat\nu\otimes\zeta+\zeta\otimes\hat\nu$, with $\hat\nu=d\psi/|\nabla\psi|$ and $\zeta(\nabla\psi)=0$.
  - Also $\eta:=h_{\mathbf u}(\mathbf u,\cdot)=L_{\mathbf u}\mathbf u^\flat=e\,d\psi$ for a function $e$, because $\eta(\mathbf B)=\eta(\mathbf u)=0$.
  - So $\mathbf u$ is Killing iff $\zeta=0$, and $\zeta(\mathbf u)=e|\nabla\psi|$.
  - With respect to the induced metric, $\operatorname{tr}(h_{\mathbf u}|_{T\Sigma})=|\mathbf B|^2\mathbf u(|\mathbf u|^2)/(|\mathbf B|^2|\mathbf u|^2-C^2)$.
    **So for a QS pair the area condition of `statements/area_condition_vacuum.md` ($\mathbf u$ preserves the area of
    every flux torus) is equivalent to $\mathbf u(|\mathbf u|^2)=0$, i.e. to $\mathbf u$ being an isometry of every flux
    torus.**
- **Normalisation.** $\mathbf u\mapsto f(\psi)\mathbf u$ maps QS pairs to QS pairs with the same $\mathbf B$. "Killing" is not
  invariant under this map. For $\mathbf u=f(\psi)\mathbf K$ with $\mathbf K$ Killing,
  $h_{\mathbf u}=f'(d\psi\otimes\mathbf K^\flat+\mathbf K^\flat\otimes d\psi)$, $\mathbf u(|\mathbf u|^2)=0$ and $e=f'|\mathbf K|^2$
  (with $\psi$ the flux of $(\mathbf B,\mathbf K)$ and $e$ taken with respect to the pair's own flux $\Psi$, $d\Psi=f\,d\psi$).

## 2. (A1): a shared symmetry field, sum QS — proof

**Theorem A1.** Let $(\mathbf B_1,\mathbf u)$ and $(\mathbf B_2,\mathbf u)$ be QS pairs on $W$ with $\mathbf u(|\mathbf B_1+\mathbf B_2|^2)=0$. This
holds in particular if $(\mathbf B_1+\mathbf B_2,\mathbf u)$ is a QS pair, or if the sum is only weakly QS with the same
$\mathbf u$. Then $h_{\mathbf u}=0$ at every point where $\mathbf B_1,\mathbf B_2,\mathbf u$ are linearly independent.

*Proof.* By (I1), $h(\mathbf B_i,\mathbf B_i)=\mathbf u|\mathbf B_i|^2=0$ and $h(\mathbf B_i,\mathbf u)=\mathbf u(C_i(\psi_i))=0$, since
$\mathbf u(\psi_i)=0$. Also $0=\mathbf u|\mathbf B_1+\mathbf B_2|^2=2h(\mathbf B_1,\mathbf B_2)$. In the basis $(\mathbf B_1,\mathbf B_2,\mathbf u)$
only $h(\mathbf u,\mathbf u)$ survives, so $h=h(\mathbf u,\mathbf u)\,\nu\otimes\nu$, where $\nu(\mathbf B_1)=\nu(\mathbf B_2)=0$ and
$\nu(\mathbf u)=1$. The trace gives $0=h(\mathbf u,\mathbf u)|\nu|^2$. $\square$

*Remarks.*
- The hypothesis $\mathbf B_i\cdot\mathbf u=C_i(\psi_i)$ on the summands is essential. With weak QS of the summands only,
  $h(\mathbf B_i,\mathbf u)$ is free and a two-dimensional space of trace-free forms remains.
- Corollary: if $h_{\mathbf u}\ne0$ on a dense set, then $\mathbf B_2\in\mathrm{span}(\mathbf B_1,\mathbf u)$ everywhere, by
  continuity.

## 3. (A2): classification of partners of a non-Killing $\mathbf u$ — proofs

**Theorem A2 (sum hypothesis).** Let $(\mathbf B,\mathbf u)$, $(\mathbf B',\mathbf u)$ and $(\mathbf B+\mathbf B',\mathbf u)$ be QS pairs on a
connected $W$, with $h_{\mathbf u}\ne0$ on a dense open set. Then:
- $\mathbf B'=a\mathbf B+b\mathbf u$;
- $a$ and $\beta:=b|\mathbf u|^2$ are first integrals (locally functions of $\psi$), with $a\ne0,-1$;
- $b\,\mathbf u(|\mathbf u|^2)=0$.

Conversely, every such $\mathbf B'$ (with $\nabla\psi'=a\nabla\psi\ne0$) gives QS pairs $(\mathbf B',\mathbf u)$ and
$(\mathbf B+\mathbf B',\mathbf u)$, the latter with $1+a\ne0$.

*Proof.*
1. By A1 and continuity, $\mathbf B'=a\mathbf B+b\mathbf u$ with smooth $a,b$.
2. $\mathbf B'\times\mathbf u=a\nabla\psi=\nabla\psi'$ gives $da\wedge d\psi=0$, so $\mathbf B(a)=\mathbf u(a)=0$.
3. $\operatorname{div}\mathbf B'=\mathbf u(b)=0$.
4. $\mathbf u|\mathbf B'|^2=h(\mathbf B',\mathbf B')=b^2\mathbf u(|\mathbf u|^2)$, by (I1).
5. $\mathbf B'\cdot\mathbf u=aC+b|\mathbf u|^2$ must be a first integral. Its $\mathbf u$-derivative is $b\,\mathbf u(|\mathbf u|^2)$ and its
   $\mathbf B$-derivative is $\mathbf B(\beta)$.
6. The converse reverses each step. For the sum, apply the same to $(1+a)\mathbf B+b\mathbf u$. $\square$

**Theorem A2' (no sum hypothesis).** Let $(\mathbf B,\mathbf u)$ be a QS pair on $W$ with $\mathbf u(|\mathbf u|^2)\equiv0$, and $e\ne0$
on a dense open set (stratum $\mathcal S_0$). Then every QS pair $(\mathbf B',\mathbf u)$ on $W$ is
$\mathbf B'=a\mathbf B+\beta\,\mathbf u/|\mathbf u|^2$ with $a,\beta$ first integrals. It has the same flux surfaces, and every sum is QS.

*Proof.* $h(\mathbf B',\mathbf u)=\mathbf u(C'(\psi'))=0$ and $h(\cdot,\mathbf u)=e\,d\psi$, so $d\psi(\mathbf B')=0$ where $e\ne0$, and by
continuity everywhere. Hence $\mathbf B'\in T\Sigma=\mathrm{span}(\mathbf B,\mathbf u)$, and the proof of A2 applies. Since
$\mathbf u(|\mathbf u|^2)=0$, the condition $b\,\mathbf u(|\mathbf u|^2)=0$ is void. $\square$

**Control.** For the brief's control $\mathbf u=p'(\psi)\mathbf K$ with $p''\ne0$, $e=p''|\mathbf K|^2\ne0$ (§1,
normalisation), so the pair lies on $\mathcal S_0$. So every QS pair sharing this $\mathbf u$ is $\mathbf K$-symmetric with the
same surfaces. With $\mathbf K$ instead of $p'\mathbf K$
(Killing) one has $e=0$, and different surfaces are allowed, e.g. any two $z$-independent fields with $B_z=C(\psi)$.

**Other strata (open).** These are pointwise analyses only.
- (S1) $\mathbf u(|\mathbf u|^2)\ne0$: $h(\mathbf B',\mathbf u)=0$ confines $\mathbf B'$ to a plane through $\mathbf B$ that is
  transverse to $T\Sigma$. In that plane $h(\mathbf B',\mathbf B')=0$ allows, besides $\mathbf B'\parallel\mathbf B$, generically
  one transverse line.
- (S2) $\mathbf u(|\mathbf u|^2)=0$, $e=0$, $\zeta\ne0$: transverse $\mathbf B'\in\mathrm{span}(\mathbf u,\nabla\psi)$ is allowed pointwise.
  Normalised vacuum pairs ($C=1$) never lie on S2: $h_{\mathbf u}\mathbf B=\nabla C=0$ gives $\zeta(\mathbf B)=0$, so $e=0$
  forces $h_{\mathbf u}=0$.
- Whether the PDE admits transverse partners on S1 or S2 is open. No non-Killing QS pair is known on which to test it.

**Proposition A3 (force identity; proof, exact check).** On a set where $\mathbf u(|\mathbf u|^2)=0$, let
$\mathbf w=\mathbf u/|\mathbf u|^2$. Then:
- $[\mathbf u,\mathbf w]=0$, $\operatorname{div}\mathbf w=0$, and $(\operatorname{curl}\mathbf w)\times\mathbf u=\eta/|\mathbf u|^2$, so
  $\operatorname{curl}\mathbf w=\epsilon\mathbf B+\kappa\mathbf u$ with $\epsilon=e/|\mathbf u|^2$;
- for $\mathbf B'=a\mathbf B+\beta\mathbf w$ (with $'$ meaning $d/d\psi$ on $a,\beta$), $\mathbf J'$ is tangent to the flux surfaces, and
  $\mathbf J'\times\mathbf B'=\Pi\,\nabla\psi$ with

$$\Pi=-a^2\mu-aa'|\mathbf B|^2-a\beta\kappa+\frac{a\lambda\beta-a'\beta C+\epsilon\beta^2-\beta'(aC+\beta)}{|\mathbf u|^2}.$$

So $\mathbf B'$ is an equilibrium iff $\Pi$ is a first integral. *Proof:* expand $\operatorname{curl}(a\mathbf B+\beta\mathbf w)$ using
$\nabla\psi\times\mathbf B=|\mathbf B|^2\mathbf u-C\mathbf B$ and $\nabla\psi\times\mathbf w=C\mathbf w-\mathbf B$, then use (I3).

*Check:* [code/a2_check_jets.py](code/a2_check_jets.py), output [out/a2_check_jets.txt](out/a2_check_jets.txt). The test field is
helical with $\mathbf u=f(\psi)\mathbf K$, $f'\ne0$, at three points. All of the following hold to $\le10^{-60}$: the
decompositions of $\mathbf J$ and $\operatorname{curl}\mathbf w$, $\eta\parallel d\psi$, the formula for $\Pi$, and the
generalized Grad–Shafranov operator of A4.

*Corollary ($\beta=0$).* If $\mathbf B$ is an equilibrium and $|\mathbf B|$ is not constant on flux surfaces, then $a\mathbf B$
is an equilibrium iff $a$ is constant. This holds for any $\mathbf u$.

**Theorem A4 (Grad–Shafranov form; proof).** Let $\mathbf K$ be a rotation, translation or screw, $k=|\mathbf K|^2$, and
let $\mathbf B=(\mathbf K\times\nabla\psi+I(\psi)\mathbf K)/k$ be an equilibrium with pressure $p(\psi)$.
- $\operatorname{curl}(\mathbf K/k)=\tau\mathbf K$, with $\tau=0$ for rotations and translations and $\tau=2q/k^2$ for
  $\mathbf K=\partial_z+q\partial_\theta$.
- $\mathbf J=-I'\mathbf B+\mu_K\mathbf K$, with $\mu_K=\operatorname{div}(\nabla\psi/k)+\tau I+II'/k$. Force balance is
  $k\operatorname{div}(\nabla\psi/k)+II'+k\tau I+kp'=0$; for axisymmetry this is $\Delta^*\psi+II'+R^2p'=0$.
- For $\mathbf u=f(\psi)\mathbf K$ with $f'\ne0$, by A2' the QS pairs sharing $\mathbf u$ are
  $\mathbf B'=a(\psi)\mathbf K\times\nabla\psi/k+I_2\mathbf K/k$, with flux $\chi=\int a\,d\psi$. $\mathbf B'$ is an equilibrium
  (pressure $p_2$) iff

$$k\,(\dot p_2/a-ap')+k\tau\,(I_2-aI)+a'|\nabla\psi|^2+(I_2\dot I_2/a-aII')=0,\qquad \dot{}=d/d\psi .$$

*Generic case:* on each flux surface, the functions among $1,k,k\tau,|\nabla\psi|^2$ that are not identically zero
are linearly independent ($k\tau\equiv0$ for $\tau=0$). Then $a$ is constant and $p_2=a^2p+$const. Moreover:
- **$\tau=0$:** $I_2^2=a^2I^2+c$. This is the toroidal-field shift of Grad–Shafranov.
- **$\tau\ne0$ (screws):** $I_2=aI$, i.e. $\mathbf B'=a\mathbf B$. Helical symmetry has no toroidal-field shift.
- **Sums ($\tau=0$).** $\mathbf B+\mathbf B'$ is an equilibrium iff $I(I_2-aI)$ is constant. With $I_2^2=a^2I^2+c$ this
  means either $\mathbf B'=a\mathbf B$, or $I$ and $I_2$ are both constant, so that $\mathbf B'-a\mathbf B=c\,\mathbf K/k=c\nabla\phi$
  (or $c\nabla z$) is a vacuum field added to an equilibrium with $I'=0$. Directly: $\mathbf J\times\nabla\phi=-I'\,\mathbf B\times\nabla\phi$.
- **By class.**
  - Pressure: the above.
  - Vacuum: $I$ is constant, and all sums are vacuum.
  - Force-free with $I'\ne0$: the sum is force-free only for $\mathbf B'=a\mathbf B$.
  - Linear force-free with the same eigenvalue: $I_2$ is affine and $I_2^2=a^2I^2+c$ force $I_2=aI$.
- **Non-generic branch.** If $|\nabla\psi|^2=c_0+c_1k+c_2k\tau$ on the surfaces, with flux functions $c_i$, non-constant $a$ is possible
  with $\dot p_2$ and $I_2\dot I_2$ adjusted. Not classified. Circular tori $\psi=(R-R_0)^2+Z^2$ satisfy the condition,
  but do not solve Grad–Shafranov.

*Linear GS profiles* ($p''=0$, $II'$ affine). Then $\mathbf u=p'\mathbf K$ is Killing. This is the case of A1 where
different surfaces are allowed: $\psi$ superposes affinely. When $I$ is affine the fields superpose too, the added
field being an axisymmetric Beltrami field. This is consistent with A1 and with the brief's control.

## 4. (A3): tori, Boozer form, closed field lines

- **Reduction.** QS on every torus of a filling forces a rotation $\mathbf K$ (`fc0f10e6`). Any QS pair $(\mathbf B,\mathbf u)$
  with the same tori has $\mathbf u=\alpha(\psi)\mathbf K+\beta\mathbf B$, with $\mathbf B(\beta)=0$ and
  $\beta\,\mathbf B(|\mathbf B|)=0$ (§6, bracket). This also holds where all lines close. So $\mathbf u=f(\psi)\mathbf K$
  wherever $\mathbf B(|\mathbf B|)\ne0$ on a dense subset of each torus, and A4 with $\tau=0$ is the complete answer on
  fillings.
- **Boozer form.** Axisymmetric equilibria are Boozer-QS with helicity $(1,0)$ on every torus. The construction of the
  angles uses only the symmetry, so it also works when all lines close (standard; not written out here). So the Boozer
  form adds nothing on fillings.
- **Closed lines.** The shift $I^2\mapsto a^2I^2+c$ changes $q(\psi)$, so it does not preserve closed-line tori.
  Sharing $\mathbf u$ shares the helicity class, since $\mathbf u$ has the same orbits.
- **General (non-axisymmetric) weak pairs.** On a torus where all lines of $\mathbf B$ close, the weak pair need not be
  Boozer. Adding $\beta\mathbf w$ changes the transform, and on a torus where the new field's lines do not all close,
  weak QS with force balance gives the Boozer form (`PROBLEM_STATEMENT.md`, "Which definition"; knowledge K12). This
  is only relevant to non-Killing pairs on $\mathcal S_0$, of which none is known (heuristic remark).
- **A single torus (Question 2).** Not treated. A1 and A2 need an open set.

## 5. (B): different symmetry fields in the linear classes

**Setting.** Straight axis $r=0$. $B_0$ is invariant under $\partial_z$ and $\partial_\theta$. Each $\mathbf B_i$ is invariant
under $\mathbf K_i=m_i\partial_z-k_i\partial_\theta$ (helical angle $\chi_i=m_i\theta+k_iz$), with
$m_1k_2-m_2k_1\ne0$, so $(r,\chi_1,\chi_2)$ are coordinates. $T_{\rm cyl}=\det\partial_{(r,\theta,z)}(F,G,H)=r\,T$.

**5.1 Reduction to $T$ (proof).** The fields are real-analytic. If $\mathbf B$ is weakly QS on an open $U$ with
$\mathbf u\ne0$, then $\mathbf u$ annihilates $dF,dG,dH$, so $T=0$ on $U$ (L4 Lemma 1(b)), hence $T\equiv0$ on the
connected domain. So $T\not\equiv0$ excludes weak QS on every open subset.

**5.2 Theorem B1 (Beltrami, small amplitude; proof).**
- *Hypotheses.*
  - $\lambda\ne0$, and $B_0=b(0,J_1(\lambda r),J_0(\lambda r))$ with $b\ne0$. Every regular
    $(\partial_z,\partial_\theta)$-invariant Beltrami field has this form.
  - $\mathbf B_1,\mathbf B_2$ are Beltrami fields with eigenvalue $\lambda$ on a solid cylinder about the axis, invariant
    under $\mathbf K_1\nparallel\mathbf K_2$.
  - Each $\mathbf B_i$ is periodic in $\chi_i$. This is automatic unless $\mathbf K_i\parallel\partial_\theta$; in that case
    assume $z$-periodicity.
  - Each $\mathbf B_i$ has no $(0,0)$ harmonic; such a harmonic is absorbed into $B_0$.
- *Statement.* $T(\epsilon_1,\epsilon_2)=\epsilon_1\epsilon_2\,\tilde T$, with
  $\tilde T(0,0)=T_{11}=F_0'\,[dr\wedge(dG_1\wedge dH_2+dG_2\wedge dH_1)]/\mathrm{vol}$. Here
  $G_i=2B_0(B_0\cdot\mathbf B_i)+\mathbf B_i(F_0)$ and $H_i=B_0(G_i)$ are the first-order responses.
  - **$T_{11}\equiv0$ iff $\mathbf B_1$ or $\mathbf B_2$ is an infinitesimal translation $\alpha\partial_xB_0+\beta\partial_yB_0$**
    (the CK modes $(\pm1,0)$).
  - Otherwise there is $\epsilon_*>0$ such that $T\not\equiv0$ for $0<|\epsilon_1|,|\epsilon_2|<\epsilon_*$.

*Proof.*
1. $T$ is a polynomial in $(\epsilon_1,\epsilon_2)$. It vanishes on both axes, because $B_0+\epsilon_i\mathbf B_i$ is
   $\mathbf K_i$-symmetric, so $\epsilon_1\epsilon_2$ divides it.
2. Order 2: $F=F_0+O(\epsilon)$, $G=\epsilon_1G_1+\epsilon_2G_2+O(\epsilon^2)$ and $H=\epsilon_1H_1+\epsilon_2H_2+O(\epsilon^2)$, since
   $B_0(F_0)=0$. The term $dr\wedge dG_i\wedge dH_i$ vanishes, because $G_i,H_i$ depend only on $(r,\chi_i)$.
3. Helical form: $H_i=\nu_i\partial_{\chi_i}G_i$, with $\nu_i=b(m_iJ_1/r+k_iJ_0)$. Then
   $T_{11,\rm cyl}=(m_1k_2-m_2k_1)F_0'\,[\nu_2X_1\partial_{\chi_2}X_2-\nu_1X_2\partial_{\chi_1}X_1]$, with $X_i=\partial_{\chi_i}G_i$.
4. Fix $r$. Suppose $X_1,X_2\not\equiv0$, and pick $\chi_2^*$ with $X_2(\chi_2^*)\ne0$. Then $\nu_1X_1'=cX_1$, with $c$ real.
   Since $X_1$ is periodic with zero mean, either $\nu_1=0$, or ($c=0$ and $X_1$ is constant, hence $0$).
   Symmetrically for $X_2$. So $T_{11}=0$ at that $r$ iff $F_0'=0$, or $X_1\equiv0$, or $X_2\equiv0$, or
   $\nu_1=\nu_2=0$.
5. By analyticity in $r$:
   - $F_0'=-2b^2J_1(\lambda r)^2/r\not\equiv0$;
   - $\nu_i\not\equiv0$ for $(m_i,k_i)\ne0$;
   - $X_i\equiv0$ iff $G_i\equiv0$, since $G_i$ has zero mean.
6. $G_i\equiv0$. Harmonics separate, so $G_i\equiv0$ iff $G\equiv0$ for every harmonic present. Each harmonic is a
   regular complex Beltrami mode, unique up to a factor: a CK mode if $\gamma\ne0$, and $N_j$ or $M_n$ (§5.5, up to
   conjugation) if $\gamma=0$. For a CK mode $G=g_{m,k}(r)\sin\chi$. In units $\lambda=1$, with $c=(\gamma/2)^m/m!$ and
   $\gamma^2=1-k^2$:
   $$g_{m,k}=c\,r^m(1+k)\,[2k^2+2(m-1)k+m(m-1)/2]+O(r^{m+2}).$$
   - The bracket has discriminant $4(1-m)<0$ for $m\ge2$. It equals $2k(k-1)$ for $m=0$ and $2k^2$ for $m=1$.
   - So among CK modes ($\gamma\ne0$, $(m,k)\ne(0,0)$) the leading coefficient vanishes only for $(1,0)$. There
     $g\equiv0$ exactly, by $J_1'=J_0-J_1/r$.
   - $\gamma=0$ ($b=\lambda=1$): $G[N_j]=-2J_1r^j[(j+2)J_1/r+J_0]e^{i\chi}\approx-\tfrac{j+4}{2}r^{j+1}e^{i\chi}$, and
     $G[M_0]=i\,[rJ_0J_1+2J_0^2+J_1^2]\,e^{iz}$, which tends to $2i\,e^{iz}$ at $r=0$.
   - $M_n$ is the normalised limit of CK$(n,k)$ as $k\to-1$, up to reflection, so the leading coefficient of $G[M_n]$ is
     proportional to the bracket at $k=-1$, which is $(n^2-5n+8)/2>0$.
   - Negative $m$ reduces to positive $m$ via $(m,k)\to(-m,-k)$.
7. Continuity of $\tilde T$ at a point where $T_{11}\ne0$ gives the last claim. $\square$

*Checks:*
- [out/g_leading.txt](out/g_leading.txt) ([code/g_leading.py](code/g_leading.py)): the leading coefficient, symbolically for
  $m=0,\dots,5$.
- [code/b_modes.py](code/b_modes.py), [out/b_modes.txt](out/b_modes.txt): measured $c_{11}$ equals the formula to
  $5\cdot10^{-61}$, and $c_{a0}$, $c_{0b}$ are $\le4\cdot10^{-61}$.
- [out/b_table.txt](out/b_table.txt): $c_{11}$ is certified nonzero in all 385 Beltrami pairs except the 50 that contain
  $(\pm1,0)$.
- [out/b_bz.txt](out/b_bz.txt): $c_{11}$ is certified for $M_0$ and $M_1$ paired with 5 CK modes each, and is 0 for the
  partner $(1,0)$, as predicted.

**5.3 Vacuum, small amplitude (proof of the closed form, exact check).** Here $B_0=b\hat z$, so $F_0'=0$ and $T_{11}\equiv0$.
For single modes $\varphi_i=\rho_i(r)\cos\chi_i$, with $\rho_i=I_{m_i}(|k_i|r)$ or $r^{|m_i|}$:

$$T_{\rm cyl}=8b^6(m_1k_2-m_2k_1)k_1k_2(k_1^2-k_2^2)\,\rho_1\rho_2\,[\epsilon_1^2\epsilon_2\,k_1^2\rho_1'\cos\chi_2+\epsilon_1\epsilon_2^2\,k_2^2\rho_2'\cos\chi_1]+O(\epsilon^4).$$

Here $\mathbf B=b\hat z+\nabla\varphi$ with $\varphi=\epsilon_1\varphi_1+\epsilon_2\varphi_2$. The linear parts of $F,G,H$ are $2b\varphi_z$,
$2b^2\varphi_{zz}$ and $2b^3\varphi_{zzz}$, so the cubic part of $T$ is $8b^6\,d\varphi_z\wedge d\varphi_{zz}\wedge d\varphi_{zzz}$. Expanding
it with $d\rho\wedge$ terms gives the formula: the $\epsilon_1^2\epsilon_2$ part is $(k_1^5k_2-k_1^3k_2^3)\rho_1\rho_1'\rho_2\cos\chi_2\,dr\wedge d\chi_1\wedge d\chi_2$.
- *Checks:* [out/vac_order3.txt](out/vac_order3.txt), residual $\le3\cdot10^{-55}$. In [out/b_table.txt](out/b_table.txt),
  order 3 is certified iff $k_1k_2(k_1^2-k_2^2)\ne0$, in 378 of 378 pairs.
- *When order 3 vanishes* ($k_i=0$ or $|k_1|=|k_2|$, as in the example of Question 4), there are closed forms at order 4
  (proof, by the same bookkeeping). The quadratic parts are $F_2=|\nabla\varphi|^2$, $G_2=4b\nabla\varphi\cdot\nabla\varphi_z$ and
  $H_2=4b^2|\nabla\varphi_z|^2+6b^2\nabla\varphi\cdot\nabla\varphi_{zz}$.
  - **(A) $k_1=0$.** The linear parts involve only $\varphi_2$, and $d\varphi_{2z}\wedge d\varphi_{2zzz}=0$. So $c_{31}=c_{22}=0$ and
    $$c_{13}=16b^5m_1k_2^6\rho_2\rho_2'\,r^{|m_1|-1}\big[|m_1|\rho_2'\sin\chi_1\cos\chi_2-(m_1m_2\rho_2/r)\cos\chi_1\sin\chi_2\big]\not\equiv0 .$$
  - **(B) $|k_1|=|k_2|=k$.** Here $\varphi_{zz}=-k^2\varphi$, so $H_1=-b^2k^2F_1$ and
    $$T_4=-4b^5k^2\,d\varphi_z\wedge d\varphi\wedge d\Psi,\qquad \Psi=4|\nabla\varphi_z|^2-5k^2|\nabla\varphi|^2 .$$
    The $(3,\pm1)$ Fourier coefficient of $c_{31}$ comes only from three factors $\beta_1=\rho_1e^{i\chi_1}$ (the edge
    argument at order 4). It is proportional to $(m_1k_2-m_2k_1)\,\rho_2\,(2\rho_1'g-\rho_1g')$, with
    $g=\rho_1'^2-(m_1^2/r^2+k^2)\rho_1^2$. Use the $+$ edge if $k_2=-k_1$, and the $-$ edge if $k_2=k_1$. This vanishes
    identically only if $g/\rho_1^2=(\rho_1'/\rho_1)^2-m_1^2/r^2-k^2$ is constant. But for $\rho_1=I_{m_1}(kr)$ it tends to
    $-k^2/(|m_1|+1)$ as $r\to0$ and to $0$ as $r\to\infty$. So $c_{31}\not\equiv0$.
  - Check: [code/vac_order4.py](code/vac_order4.py), [out/vac_order4.txt](out/vac_order4.txt). (A) matches $c_{13}$ for 6
    pairs × 2 points, including $b=1.5$, with $c_{31},c_{22}$ in balls containing 0. (B) matches $c_{31},c_{22},c_{13}$
    for 7 pairs × 2 points. All differences are $\le10^{-52}$ (relative $\le10^{-56}$).
- **Theorem B2 (vacuum, small amplitude; proof).** Take $B_0=b\hat z$ with $b\ne0$, and two non-parallel single vacuum
  modes. Then along every ray $(\epsilon_1,\epsilon_2)=t(e_1,e_2)$ with $e_1e_2\ne0$, $T\not\equiv0$ for $0<t<t_*(e)$. The
  lowest order is 3 if $k_1k_2(k_1^2-k_2^2)\ne0$, and 4 otherwise.
  - *Proof:* the lowest-order part $P(e)$ is $\not\equiv0$ for every such $e$. At order 3, $c_{21}\propto\cos\chi_2$ and
    $c_{12}\propto\cos\chi_1$ are independent. At order 4, in case (A) only $c_{13}$ is present, and in case (B) the
    $(3,\pm1)$ mode occurs only in $c_{31}$.
  - Unlike B1, this is a statement per ray. Zero curves of $T$ tangent to an axis are not excluded at this order.
    For the table pairs, the edge certificates exclude them.
- *Exact amplitudes:* the vacuum mean field of Question 4 has certified $T\ne0$ ([code/test_jets.py](code/test_jets.py),
  [out/test_jets.txt](out/test_jets.txt)).

**5.4 Edge principle (proof) and certificates (exact).**

*Proposition B3.* Let $\mathbf B_i=\mathrm{Re}\,\beta_i$ with complex single modes $\beta_i\propto e^{i\chi_i}$, and $B_0$ any
$(\partial_z,\partial_\theta)$-invariant field. Then $T$ is a trigonometric polynomial in $(\chi_1,\chi_2)$ with
coefficients analytic in $r$. Its coefficient at $(n,9-n)$ is $(\epsilon_1/2)^n(\epsilon_2/2)^{9-n}c_n$, where $c_n$ is the
$s^n$-coefficient of $T[s\beta_1+\beta_2]$ ($F=\beta\cdot\beta$ bilinear, no conjugation). The same holds for the edge
$(n,-(9-n))$ with $\bar\beta_2$.
- So a certified $c_n\ne0$ with $1\le n\le8$ gives $T\not\equiv0$ for **every** $\epsilon_1\epsilon_2\ne0$ and **every**
  such $B_0$, including $B_0=0$.
- For finite harmonic sums, use the top harmonics.

*Proof.* Each factor of the degree-9 polynomial $T$ contributes $+1$ to $n_1+n_2$ only through $\beta_1$ or $\beta_2$.
Derivatives preserve modes. $\square$

*Certificates* ([code/b_table.py](code/b_table.py), [out/b_table.txt](out/b_table.txt)):
- **Beltrami**, $\lambda=1$, Lundquist background, 385 pairs from $m\in\{0,1,2,3,-1\}$ and
  $k\in\{0,\pm\tfrac12,\tfrac13,\pm2\}$: every pair has 8 of 8 certified edge coefficients on both edges.
- **Vacuum**, 378 pairs from $m\in\{0,\pm1,\pm2,3\}$ and $k\in\{0,\pm1,\tfrac12,2\}$: 8 of 8 on both edges.
- **Null + CK** ([out/b_null.txt](out/b_null.txt)): 6 of 8 on both edges.
- **$M_n$ + CK, $N_j$, $M_{n'}$** ($n\le2$, the 29 CK modes above, $j\le2$; [code/b_bz.py](code/b_bz.py),
  [out/b_bz.txt](out/b_bz.txt)), 91 pairs:
  - CK partners: 7 of 8 on both edges.
  - $(M_n,M_{n'})$: 6 of 8 on the $-$ edge. The $+$ edge is $\equiv0$, since all $M$-components are functions of
    $(\bar w,z)$ and $\mathbf B(\bar w)=Q$.
  - $(M_n,N_{j\ge1})$ with $n\ge1$: 2 or 4 of 8 on the $+$ edge.
  - The 5 pairs $(M_n,N_0)$ and $(M_0,N_j)$ have both edges $\equiv0$. As for $(N_0,N_j)$, $F,G,H$ then depend only
    on $(\bar w,z)$.
- **Census** ([code/b_census.py](code/b_census.py), [out/b_census.txt](out/b_census.txt), seed 290). The modes are
  40 random CK modes with $m\in[-3,8]$ and rational $k$ ($|k|\le3$, denominator $\le6$), plus $N_j,M_n$ for
  $j,n\le5$. 354 non-parallel pairs:
  - Every pair containing a CK mode has at least 5 of 8 certified coefficients on both edges.
  - The 16 pairs without any certified edge coefficient are all of the structural types $(N_0,N_j)$, $(N_0,M_n)$ and
    $(N_j,M_0)$.
  - These 16 were evaluated at the amplitude pair $(1,0.7+0.4i)$ at two points, with $B_0=0$ and $B_0=L$. Only
    E1 $=(N_0,N_1)$ and E2 $=(N_0,M_0)$ with $B_0=0$ give $T$ in a ball containing 0 ($\le10^{-59}$). The other 60
    evaluations are certified nonzero.

**5.5 The $\gamma=0$ modes (exact).** For $k=+\lambda$, curl $\mathbf B=\lambda\mathbf B$ forces $\partial_wB_z=0$ and
$P=\partial_yB_z/\lambda$ (with $P=B_x+iB_y$, $Q=B_x-iB_y$), and div fixes $Q$ up to a holomorphic function. So the
regular modes are:
- $N_j$: $P=0$, $Q=2w^j$, $B_z=0$; mode $(j+1,\lambda)$, the limit of CK$(j+1,k\to\lambda)$;
- $M_n$: $B_z=\bar w^n$, $P=-in\bar w^{n-1}/\lambda$, $Q=-i\lambda\bar w^{n+1}/(n+1)$; mode $(-n,\lambda)$, the normalised
  limit of CK$(-n,k\to\lambda)$;

all times $e^{i\lambda z}$. Curl and div residuals are $\le3\cdot10^{-62}$ ([out/b_null.txt](out/b_null.txt),
[out/b_bz.txt](out/b_bz.txt)).
- The $N_j$ are null and mutually orthogonal. So the $+$ edge of two null modes vanishes identically ($F\equiv0$).
- The $-$ edge of $(N_0,N_j)$ vanishes because $F,G,H$ are functions of $(\bar w,z)$ alone.
- Sub-edge: the $(n,8-n)$ Fourier coefficient is $\epsilon_0(\epsilon_1/2)^n(\epsilon_2/2)^{8-n}d_n$, linear in $B_0$
  ([code/b_subedge.py](code/b_subedge.py), [out/b_subedge.txt](out/b_subedge.txt)). On a Lundquist background it is
  certified nonzero for all null pairs $j_1<j_2\le3$, so $T\not\equiv0$ whenever $\epsilon_0\epsilon_1\epsilon_2\ne0$.
- $B_0=0$, pairs $(0,j\ge2)$ and $(1,2)$, $(1,3)$, $(2,3)$: $T\ne0$ is certified at unit amplitudes. On the
  $N$-family the push-forward $\Phi_*$ under a horizontal dilation $\Phi(w,z)=(\mu w,z)$, $\mu\in\mathbb C^*$, maps
  $\sum c_jN_j$ to $\sum c_j\bar\mu\mu^{-j}N_j$. That is again Beltrami, and since $B_z=0$,
  $T_{\Phi_*\mathbf B}=|\mu|^4\,T_{\mathbf B}\circ\Phi^{-1}$. So one amplitude ratio covers all ratios. This argument
  fails for $M_n$, which has $B_z\ne0$.
- **$B_0=0$, pair $(N_0,N_1)$:** $T=0$ (ball contains 0) at three points and three ratios. This is exception E1.
- **$B_0=0$, pair $(M_0,N_0)$:** $T$ is $\le3\cdot10^{-60}$ (ball contains 0) at three points and three complex amplitude
  pairs. This is exception E2.
- Near misses $M_0+N_1$, $M_1+N_0$ and $M_0+M_1$ (with $B_0=0$), and $L+M_0+N_0$: certified $T\ne0$ at three points,
  at one amplitude pair each ([out/b_bz.txt](out/b_bz.txt)).

**5.6 The exceptions (proof).**
- **E1.** $\mathrm{Re}[(c_0+c_1w)(1,i,0)e^{i\lambda z}]=\mathrm{Re}[c_1N_1(\cdot-w_0)]$ with $w_0=-c_0/c_1$. This is invariant
  under the $(2,\lambda)$ screw about $w=w_0$. The summands are invariant under the $(1,\lambda)$ and $(2,\lambda)$ screws
  about $w=0$. The field vanishes on the line $w=w_0$.
- **E2.** The shift $w\mapsto w-a$ changes $Q=-i\lambda\bar w$ by the constant $i\lambda\bar a$, so
  $M_0(\cdot-a)=M_0+\tfrac{i\lambda\bar a}{2}N_0$. Hence for $c_0\ne0$, $\mathrm{Re}[c_0M_0+c_1N_0]=\mathrm{Re}[c_0M_0(\cdot-a)]$
  with $\bar a=2c_1/(i\lambda c_0)$. This field is axisymmetric about the axis through $a$, and as a Beltrami field
  invariant under a Killing field it is a QS pair. In the real picture $\mathrm{Re}\,M_0$ is
  $(B_r,B_\theta,B_z)=(\tfrac{\lambda r}{2}\sin\lambda z,\tfrac{\lambda r}{2}\cos\lambda z,\cos\lambda z)$, the $\gamma\to0$
  limit of the axisymmetric $J_0(\gamma r)\cos kz$ field. The summands are invariant under $\partial_\theta$ and under
  $\partial_z-\lambda\partial_\theta$ about $0$.
- **E3.** $L(\cdot-a)$ is invariant under $\partial_z$ and under rotations about $a$. $N_0$ is invariant under all horizontal
  translations and under the screw $\partial_z-\lambda\partial_\theta$ about every vertical axis. So
  $bL(\cdot-a)+\mathrm{Re}[cN_0]$ is invariant under that screw about $a$.
  - Its decomposition about $0$ is $B_0=bL$, $\mathbf B_1=b(L(\cdot-a)-L)$ ($\mathbf K_1=\partial_z$; it contains all
    $(j,0)$ harmonics) and $\mathbf B_2=\mathrm{Re}[cN_0]$.
  - $T$ is $\le3\cdot10^{-59}$ (ball contains 0) at three points ([out/b_axes.txt](out/b_axes.txt)); $T\equiv0$ follows
    from the symmetry. The near miss $L(\cdot-a)+\mathrm{Re}N_1$ has certified $T\ne0$.
- **Proposition B5.** Let $\mathbf B$ be a regular field in a linear class that is invariant under a screw, rotation or
  translation about a vertical axis through $a\ne0$. If its decomposition about the axis $0$ has exactly two
  nontrivial symmetry classes, then $\mathbf B$ is E1, E2 or E3 (up to rotations about and translations along the
  axis). In vacuum there are none.
  - *Proof:*
    1. About $a$ the field has the modes $(jm,jk)$, $j\in\mathbb Z$. About $0$, by Graf's addition theorem, a mode with
       $jk\ne0$ and $\gamma\ne0$ spreads into $(n,jk)$, $n\in\mathbb Z$. The coefficients are $J_{n-jm}(\gamma|a|)$, or
       $I_{n-jm}$ if $\gamma^2<0$, up to a phase. They are nonzero for all large $|n|$, since $J_l$ has no zero in
       $(0,l]$. These modes lie on the horizontal line $\{(n,jk)\}$, which meets each class (a line through the origin)
       at most once, so there are infinitely many classes.
    2. If $k=0$ the field is $z$-invariant and has one class. So $k\ne0$, and every harmonic is $(0,0)$, giving $bL_a$,
       or has $\gamma=0$. Two $\gamma=0$ harmonics would need $|jk|=|j'k|=\lambda$, which is the same real mode. So
       $\mathbf B=bL_a+\mathrm{Re}[c\beta(\cdot-a)]$ with $\beta\in\{N_{j'},M_{n'}\}$.
    3. Count the classes:
       - $L_a-L$ has one class ($\partial_z$);
       - $N_{j'}(\cdot-a)=\sum_l\binom{j'}{l}(-a)^{j'-l}N_l$ has $j'+1$;
       - $M_{n'}(\cdot-a)=\sum_l\binom{n'}{l}(-\bar a)^{n'-l}M_l+\text{const}\cdot N_0$ has $n'+2$.
    4. Exactly two classes means one of:
       - $b\ne0$, $N_0$: this is E3;
       - $b=0$, $N_1$: this is E1;
       - $b=0$, $M_0$: this is E2.
    5. In vacuum the Graf coefficients are $I_{n-jm}(|k||a|)\ne0$, and $\gamma=0$ means $k=0$. So there is either one class
       or infinitely many. $\square$
  - Tilted axes give continuous $z$-spectra and infinitely many classes, unless the field is constant. *(Proof
    sketch.)*
- **Reading.** The exceptions are "amplitudes on special loci": E3 needs the Graf coefficients of $\mathbf B_1$ to be
  locked to $b$. They are Killing-QS about another axis, not new symmetry. As $a\to0$, $\mathbf B_1\approx-ba\,\partial_xL$
  is the $(\pm1,0)$ exception of B1. E1 and E2 need $B_0=0$, since $bL$ is symmetric about $0$ and not about $a$. In
  all three, $N_0$, the translation-invariant mode, absorbs the shift.

**5.7 Refined statement (CLAIM, conjecture).** A sum $B_0+\mathbf B_1+\mathbf B_2$ in a linear class, with
$\mathbf K_1\nparallel\mathbf K_2$ about a straight axis, is weakly QS on an open set only if it is a Euclidean image of a
symmetric field, i.e. E1, E2 or E3.
- *Evidence:*
  - B1 at small amplitude.
  - Edge certificates at all amplitudes for all tested single-mode pairs with nonvanishing edges (385 + 378 + 91 and
    the null + CK pairs).
  - The sub-edge and dilation arguments for $N$-pairs.
  - Sample-amplitude certificates for the $(M_n,N_0)$ and $(M_0,N_j)$ pairs.
  - The random census of 354 pairs (§5.4), in which no exception other than E1 and E2 appeared.
  - E2 was found only because the $M_n$ family was added during the write-up. This is a warning that the mode
    census decides the list.
- *Not proved:* all mode pairs at finite amplitude. The edge coefficients are not proved nonzero in general.
  Near the axis all modes with $m\ge1$ are asymptotically null ($\propto w^{m-1}(1,i,0)$), so the leading terms cancel.
- *Not covered:* summands with infinitely many harmonics at finite amplitude, other than E3.

**5.8 Axes that are not straight; summands about different axes.**
- *Same circle or helix (proof).* The flux function $\psi$ of $(\mathbf B,\mathbf K)$ is $\mathbf K$-invariant. So the flow of
  $\mathbf K$ preserves the critical set of $\psi$ and its component $\Gamma$. The identity component of the symmetry
  group of a circle or a helix is one-dimensional. So Killing-QS fields about the same $\Gamma$ share $\mathbf K_\Gamma$.
  - In a linear class the sum is $\mathbf K_\Gamma$-invariant. $\mathbf J\cdot\nabla\psi=0$ holds automatically
    ($\mathbf J=\lambda\mathbf B$) and $h_{\mathbf K}=0$, so the sum is a QS pair with $\mathbf u=\mathbf K_\Gamma$.
  - Caveats: $\psi_1+\psi_2$ must keep $\Gamma$ elliptic (fails on a closed cone of amplitude ratios), $b_1+b_2\ne0$ on
    $\Gamma$, and $|\mathbf B|$ must not be constant on the surfaces.
  - For circles the sum is axisymmetric, hence Boozer-QS.
- *Shared symmetry with different axes.* Two Killing-QS summands share their symmetry only if one Killing field
  $\mathbf K$ preserves both axes. For a circle or a helix, $\mathbf K$ is then the generator of its stabilizer. So the
  configurations are:
  - coaxial circles (rotation);
  - coaxial helices of equal pitch (screw);
  - a circle or helix together with its own axis line;
  - parallel lines (translation). For example, $L_0+L_a$ is $z$-invariant and QS.

  Straight axes need the fields' own symmetries to coincide, not just the axes to be invariant.
- *Lemma B7 (first order about a Killing-QS field; proof).* Let $\mathbf B_1$ be $\mathbf K_1$-invariant with
  $dF_1\wedge dG_1\ne0$, so that $H_1=h(F_1,G_1)$ (L4 Lemma 1). For any $\mathbf X$,
  $$\frac{d}{d\epsilon}T[\mathbf B_1+\epsilon\mathbf X]\Big|_0\mathrm{vol}=dF_1\wedge dG_1\wedge d\Phi,\qquad
  \Phi=\delta H-h_F\delta F-h_G\delta G,$$
  where $\delta F,\delta G,\delta H$ are the first variations. In coordinates with $\mathbf K_1=\partial_s$ this is
  $\{F_1,G_1\}\,\mathbf K_1(\Phi)$.
  - So first-order weak QS of $\mathbf B_1+\epsilon\mathbf X$ means $\mathbf K_1(\Phi[\mathbf X])=0$.
  - Elements of the kernel: $\mathbf K_1$-invariant $\mathbf X$, and $\mathbf X=L_{\mathbf Y}\mathbf B_1$ for Euclidean
    Killing fields $\mathbf Y$, for which $\Phi=\mathbf Y(H_1-h(F_1,G_1))=0$.
  - *Proof:* substitute $dH_1=h_FdF_1+h_GdG_1$ into the first variation of $dF\wedge dG\wedge dH$.
- *Certified examples* ([code/b_axes.py](code/b_axes.py), [out/b_axes.txt](out/b_axes.txt); Cartesian jets, controls
  reproduce the brief's value $T=-4.4735\cdot10^{-6}$). All have $T\ne0$ at three points:
  - D1: Lundquist $+\tfrac15$CK$(1,\tfrac12)$ about the $z$-axis, plus the same about the parallel axis $x=0.25$ (same
    pitch);
  - D2: the second summand on an axis tilted by 0.4;
  - D3: two Lundquist fields about skew axes;
  - D4: vacuum $\hat z+\nabla(I_3\sin(z+3\theta))$ about two parallel axes.
- *Circles* ([code/b_circles.py](code/b_circles.py), [out/b_circles.txt](out/b_circles.txt)). $S_k=\mathrm{Re}\,$CK$(0,k)$ is
  axisymmetric and $z$-periodic, and its magnetic axes are circles.
  - Controls, same axis: $L+0.2S_{1/2}+0.2S_{1/3}$ (coaxial circles) and $L+0.2\,$CK$(1,\tfrac13)+0.2\,$CK$(2,\tfrac23)$
    (coaxial helices of equal pitch). $T$ lies in a ball containing 0, $\le10^{-60}$, at three points, as 5.8 predicts.
  - Different axes, all with certified $T\ne0$ at three points:
    - C1: $S_{1/2}$ about the $z$-axis plus $S_{1/2}$ about the parallel axis through $(0.25,0,0)$;
    - C2: the second summand about an intersecting axis tilted by 0.4;
    - C3: $L+0.2S_{1/2}$ about both parallel axes.

## 6. (C): the map of operations

| operation | QS pairs | equilibria | evidence |
|---|---|---|---|
| Euclidean motion $g$: $(g_*\mathbf B,g_*\mathbf u)$ | yes | yes | trivial (naturality) |
| scaling $x\mapsto\mu x$: $\mathbf B(\cdot/\mu)$, $\mathbf u_\mu=\mu\,\mathbf u(\cdot/\mu)$ | yes ($\psi_\mu=\mu^2\psi(\cdot/\mu)$) | yes, $p(\cdot/\mu)$; Beltrami $\lambda\mapsto\lambda/\mu$ | proof (one line) |
| $\mathbf B\mapsto a\mathbf B$, $a$ constant | yes | yes, $p\mapsto a^2p$ | trivial |
| $\mathbf B\mapsto a(\psi)\mathbf B$, $a'\ne0$ | yes (same $\mathbf u$) | **no** unless isodynamic | Cor. of A3 |
| $\mathbf u\mapsto f(\psi)\mathbf u$ | yes (same $\mathbf B$) | — | proof (§1) |
| $\mathbf B\mapsto a\mathbf B+\beta(\psi)\mathbf u/\vert\mathbf u\vert^2$ | iff $\beta\,\mathbf u(\vert\mathbf u\vert^2)=0$ | iff $\Pi$ is a first integral | A2, A3 |
| toroidal-field shift $I^2\mapsto I^2+c$ | yes | yes for rotations and translations ($\tau=0$); **no for screws** | A4 |
| sum of equilibria sharing $\mathbf u=f\mathbf K$ | yes | only $\mathbf B'=a\mathbf B$ or $+c\nabla\phi$ with $I'=0$ (generic) | A4 |
| superposition, linear GS profiles | yes (Killing $\mathbf u$) | yes (affine in $\psi$) | §3; this is the Killing case $p''=0$ of A1 |
| data-preserving maps | yes | yes | M275 §11 (not re-checked here) |
| sums with different screws (linear class) | **no** (except E1, E2, E3) | automatic | B1, B3, B5; CLAIM 5.7 |
| sums about different axes | **no** generically | automatic | Lemma B7; exact examples |

**Bracket (proof).** Let $(\mathbf B,\mathbf u_1)$ and $(\mathbf B,\mathbf u_2)$ be QS pairs.
- $[\mathbf u_1,\mathbf u_2]$ commutes with $\mathbf B$, is divergence-free and preserves $|\mathbf B|$. Moreover
  $\mathbf B\times[\mathbf u_1,\mathbf u_2]=\nabla(\mathbf u_1\psi_2)$, with $\mathbf u_1\psi_2=\mathrm{vol}(\mathbf B,\mathbf u_2,\mathbf u_1)$,
  because $i_{[\mathbf u_1,\mathbf u_2]}i_{\mathbf B}\mathrm{vol}=L_{\mathbf u_1}d\psi_2$.
- If the two pairs share flux surfaces, then $\mathbf u_2=\alpha\mathbf u_1+\beta\mathbf B$ with $\alpha,\beta$ $\mathbf B$-invariant.
  Then $\operatorname{div}$ gives $\mathbf u_1(\alpha)=0$, so $\alpha$ is a flux function, and $\beta\,\mathbf B(|\mathbf B|)=0$.
  **For non-isodynamic $\mathbf B$ the symmetry fields are exactly $\{f(\psi)\mathbf u_1\}$**, an abelian family; all
  brackets vanish.
- Different surface families need two independent first integrals of $\mathbf B$, i.e. integrable fields. Then the
  bracket is again a symmetry field when $\mathbf u_1\psi_2$ is a valid flux function. Example: $\mathbf B=\hat z$ with
  $\partial_x,\partial_\theta$ and $[\partial_x,\partial_\theta]=\partial_y$. This example is isodynamic; no
  non-isodynamic example with two surface families was looked for.

**Answer to the closing question of Question 4** ("What compatibility conditions suffice when the symmetry
directions differ?").
- *Linear classes, straight axis.* No compatibility condition produces new quasisymmetry. The only weakly QS sums
  found are those whose total is a Euclidean image of one symmetric field (E1, E2, E3). In that case the summands
  are "compatible" in that their symmetry classes are the Graf decomposition of one shifted field.
- *Small amplitude, any axes.* The condition is $\mathbf K_1(\Phi[\mathbf B_2])=0$ (Lemma B7). It holds for
  infinitesimal Euclidean motions and for shared symmetry, and fails in all certified examples.
- *Shared $\mathbf u$.* The sum stays in $\mathrm{span}(\mathbf B,\mathbf u)$ (A1, A2). With force balance it reduces to the
  toroidal-field shift (A4).
- Superposition is therefore not a route to a non-Killing QS field in these classes.

## 7. What this says about the structure (graded)

- **Proof.** Superposition with a shared symmetry field is rigid: one flux-surface family and two flux functions
  $(a,\beta)$. The non-Killing part of $h_{\mathbf u}$ is invisible on the flux surfaces exactly when
  $\mathbf u(|\mathbf u|^2)=0$.
- **Proof at small amplitude, exact evidence otherwise.** Quasisymmetry of a sum with different symmetries fails
  already at the first nontrivial order (order 2 for Beltrami on $L$, B1; order 3 or 4 in vacuum, B2), unless a summand
  is an infinitesimal Euclidean motion of the background.
  The obstruction is "symmetric up to a Euclidean motion"; this is the pattern of E1–E3 and Lemma B7.
- **Heuristic.** QS solutions near a symmetric one carry no linear structure beyond the Euclidean orbit and the
  flux-function freedoms $(a,\beta,f)$. This matches M275 §11 (data-rigid fields have only rigid motions as operations).
- **Which of the three remaining places this narrows (brief).**
  1. Nonlinear classes with pressure: narrowed only for a shared $\mathbf u$ (A2–A4). The cross force of summands
     with different $\mathbf u$ is untouched.
  2. Single QS tori: not touched.
  3. Non-Killing pairs on open tubes: if one exists on $\mathcal S_0$, it has the two-function family of partners
     $a\mathbf B+\beta\mathbf w$; on S1 or S2 this is open. Superposition does not create such pairs in the linear
     classes.

## 8. What failed, and its scope

- **Target theorem of (B) as posed: false** (E1, E2, E3). The correct form is the refined claim of 5.7.
- **A general proof that the edge coefficients are nonzero for all mode pairs: not obtained.** Near-axis asymptotics
  degenerate: all modes with $m\ge1$ are asymptotically null and parallel, and so are traveling waves at large $r$.
  The certificates cover the listed finite sets of $(m,k)$ only. Isolated mode pairs outside the table are not
  excluded.
- **$\gamma=0$ pairs with vanishing edges, at all amplitudes: not certified.**
  - The pairs are $(N_0,M_n)$ for $n\ge1$ and $(N_j,M_0)$ for $j\ge1$, with $B_0=0$ or $B_0=L$, and $(N_0,M_0)$ with
    $B_0=L$.
  - For $n,j\le5$, $T\ne0$ is certified only at one or two sample amplitude pairs ([out/b_bz.txt](out/b_bz.txt),
    [out/b_census.txt](out/b_census.txt)).
  - The pairs $(N_0,N_j)$ are covered: by the sub-edge for $B_0\ne0$, and by dilation for $B_0=0$.
  The script for the amplitude-free certificates, [code/b_bz2.py](code/b_bz2.py), was written but **not run**: the tool
  call was denied and, by the lane rules, not retried. It computes the sub-edge on Lundquist and the resultant of
  $T(\mathrm{Re}\,M_n+t\,\mathrm{Re}\,N_j)/t$ at two points, where the phases are removed by a rotation and a $z$-shift.
- **E2 was missed by the first census.** The B1 proof, the tables and B5 originally treated only $N_j$ among the
  $\gamma=0$ modes. All three were corrected in the write-up (§5.2 step 6, §5.4, §5.6).
- **Vacuum small amplitude, uniform in direction: not proved.** B2 holds per ray. Zero curves tangent to the axes are
  excluded only for the table pairs (edge certificates).
- **(A) strata S1, S2 without the sum hypothesis: open** (pointwise only).
- **Non-generic Grad–Shafranov branch** ($|\nabla\psi|^2$ affine in $k,k\tau$ on surfaces): not classified.
- **Dead end.** A symbolic sympy check of the force identity A3 ([code/a2_check.py](code/a2_check.py)) did not finish in 15 min because of
  expression swell. It was replaced by the jet check, which runs in seconds.

## 9. Unfinished runs, cluster requests, next steps

- No unfinished runs and no cluster requests. [code/b_bz2.py](code/b_bz2.py) was not run (see §8). It is the first
  thing to run (about 1 min).
- **Next 1 (about 2 h).** Prove the edge nonvanishing for single modes. Compute the Taylor coefficients at $r=0$ of
  $c_8$ ($=\{F_1,G_1\}\,\mathbf K_1(\Phi)$ at the complex mode, Lemma B7) symbolically in $(k_1,k_2)$ for fixed
  $(m_1,m_2)$. Use the exact formula $\beta\cdot\beta=\gamma^4e^{2i\chi}(J_m^2-J_{m-1}J_{m+1})$ to see past the null
  cancellation.
- **Next 2 (done).** Vacuum order 4 (§5.3, Theorem B2). The same top-mode argument might give the Beltrami edge
  coefficients in general (Next 1).
- **Next 3 (done in part).** The census of §5.4 (354 pairs) ran in 10 s. A larger census, with more random $k$,
  $|m|\le15$ and more points for the flagged pairs, costs minutes.
- **Next 4 (open-ended).** Decide S1 and S2 of (A). A transverse partner there would be a non-Killing $\mathbf u$ with two
  flux-surface families.
- **Idea not pursued.** Sums in the nonlinear class with pressure and different $\mathbf u$. Lemma B7 extends: the
  first-order force condition is that $\mathbf J_1\times\mathbf X+\operatorname{curl}\mathbf X\times\mathbf B_1$ is a gradient.

## 10. Files

- Code: [code/jets.py](code/jets.py) (cylindrical ball jets), [code/cjets.py](code/cjets.py) (Cartesian jets, arbitrary axes),
  [code/test_jets.py](code/test_jets.py), [code/a2_check_jets.py](code/a2_check_jets.py), [code/b_modes.py](code/b_modes.py),
  [code/b_table.py](code/b_table.py), [code/b_null.py](code/b_null.py), [code/b_subedge.py](code/b_subedge.py),
  [code/b_axes.py](code/b_axes.py), [code/g_leading.py](code/g_leading.py), [code/vac_order3.py](code/vac_order3.py),
  [code/b_bz.py](code/b_bz.py) ($M_n$ modes, E2), [code/b_census.py](code/b_census.py) (random census),
  [code/b_circles.py](code/b_circles.py) (circle axes), [code/vac_order4.py](code/vac_order4.py) (vacuum order 4);
  [code/b_bz2.py](code/b_bz2.py) (not run).
- Outputs: [out/](out/), one `.txt` per script (`out/test_jets.txt`, `out/a2_check_jets.txt`, `out/b_modes.txt`,
  `out/b_table.txt`, `out/b_null.txt`, `out/b_subedge.txt`, `out/b_axes.txt`, `out/g_leading.txt`,
  `out/vac_order3.txt`, `out/vac_order4.txt`, `out/b_bz.txt`, `out/b_census.txt`, `out/b_circles.txt`).
  Run any script from the repository root with
  `swarm/sw run M290 swarm/M290/code/<script>.py > swarm/M290/out/<script>.txt`. Each ran within the default 15 min
  limit of `sw run` (most in seconds). `b_bz2.py` imports `b_bz.py`, which reruns its own tests first.
