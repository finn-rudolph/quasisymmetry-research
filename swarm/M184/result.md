# M184 · Review of the lower definite counts in X165's referee proposal

**Important.** All four improvements in [X165 review/definite.md](../X165/review/definite.md) hold as stated: **ACCEPTED**, re-derived below. This review only covers the **definite** case: the canonical primitive has a definite transverse Hessian. Within the [accepted scope](../X165/REVIEW.md#scope-and-evidence) ($B\in C^r$ in space, regular label $s\in C^r$ off the core, every filling hypothesis kept):

| Item | Claim | Verdict | Where |
|---|---|---|---|
| 1 | $r\ge3$ gives $K,A\in C^{r-1}$, $\Psi\in C^r$ through the core, with no measurement hypothesis. Hence an actual disk in $C^{r-3}$, P5 at $r=7$, P6 and a circle at $r=8$, local rotation at $r=8$. | **ACCEPTED** | §1 |
| 2 | $r=5$ gives P5, with its stated consequences (X161 application, circle at zero pressure slope). $r=6$ gives P6 and a circle. | **ACCEPTED** | §2 |
| 3 | $r=6$ gives the trace estimate and actual rotation $K=R$ near the core. | **ACCEPTED** | §3 |
| 4 | $r=6$ on regular bands gives continuation of $K=R$ up to the first zero of $A$. | **ACCEPTED** | §4 |

So the strongest justified counts in the definite case are **P5 at $C^5$**, and **P6, a circle, local rotation and continuation on the adjoining $A\ne0$ interval at $C^6$**. This replaces the accepted $C^8$ / $C^9$ ([X165 REVIEW, verdicts](../X165/REVIEW.md#verdicts)). No error was found. I found one imprecise citation in item 3 and give a direct replacement (§3.1). Every derivative count below is met with no slack at the stated $r$. A further lowering would need a new idea (§7). Nothing here concerns a zero-pairing join, a singular Hessian rank, the $C^1$ problem or weak QS (W).

**Evidence level.** These verdicts are a referee's re-derivation of another referee's CLAIM. My written checks are in §§1–4. Two symbolic checks support them:
- [checks/identities.py](checks/identities.py) checks 27 identities, output in [identities.txt](checks/identities.txt). It covers the general operator identities of item 3 and the MHD-specific div–curl formulas, the latter on ABC and Solov'ev equilibria.
- [checks/kernel.py](checks/kernel.py) checks the frozen trace system at the core, output in [kernel.txt](checks/kernel.txt).

Both ran on the workstation with exit status 0. There is one new remark of my own, for the symmetry-field (witness) formulation (§5). It is **CLAIM, internally checked**.

## 0. Conventions

I use the notation of [fields](../X165/fields.md), [disk_regularity](../X165/disk_regularity.md), [rotation](../X165/rotation.md) and [X154 continuation](../X154/continuation.md):
- $F=|B|^2$, $G=BF$, $Z=B\times\nabla F$, $\alpha=B^\flat$.
- $K$ is the canonical primitive generator, $A=\alpha(K)$, $d\Psi=\iota_K\iota_B\Omega$, $V=K/A$ (in §§1–2).
- $D=B\cdot\nabla$, $M_{ij}=\partial_jB_i$, $H=p+F/2$, $c=\nabla H=DB$.
- $Sf=M:\nabla^2f$, $\mathcal L=[\Delta,D]=2S+(\Delta B)\cdot\nabla$.

"Definite" means the transverse Hessian of the **canonical primitive** $\Psi$ is definite on the core. At $r\ge3$, [fields §2](../X165/fields.md#2-the-core-strength-is-constant-even-in-the-literal-c1-version) constructs the $C^2$ primitive this needs. "P5" and "P6" are as in the [first review](../X165/REVIEW_1.md#L13) and [X162 disk §3](../X162/disk.md#3-checking-the-level-six-dictionary): the forced rows through shape degree $m=4$ and $m=5$.

## 1. Item 1: regaining a derivative before building the disk

**Verdict: ACCEPTED.** The step only combines two rows already ACCEPTED in [X165 REVIEW](../X165/REVIEW.md#verdicts):
- row 2: [fields §2](../X165/fields.md#2-the-core-strength-is-constant-even-in-the-literal-c1-version) at $r\ge3$;
- row 3: [fields §4](../X165/fields.md#4-recovery-from-two-strength-measurements), including its converse sentence.

I re-derived the combination.

1. **Start.** For $r\ge3$, fields §2 gives $A\ne0$ near the core, $K,A\in C^{r-2}$ and $\Psi\in C^{r-1}$, with $d\Psi=0$ on the core. It also gives constant core strength and $\kappa>0$ everywhere on the core.
2. **The identity at a curved point.** Contracting $K=AB/F+w_s(\nabla s\times B)/F$ with $\nabla F$ and using $KF=0$ gives $AG+Z\Psi=0$. This holds on the punctured tube and, by continuity, through the core. Both terms are $C^1$ because $r\ge3$.
3. **Differentiate along $Z$ at a core point $a$.** There $G=0$ and $d\Psi=0$, so
$$A\,dG(Z)=-\operatorname{Hess}\Psi(Z,Z).$$
At $a$, $Z=2F^{3/2}\kappa L$ is a nonzero binormal. Definiteness therefore gives $dG(Z)\neq0$.
4. **Independence of the three forms.** On the frame $(B,N,Z)$ at $a$, the matrix of $(\alpha,dF,dG)$ is lower triangular: $\alpha=(F,0,0)$, $dF=(0,2F\kappa,0)$, $dG=(\ast,\ast,dG(Z))$. So $\alpha\wedge dF\wedge dG\neq0$. Since $dF_t=dF+\int_0^t\Phi_v^*dG\,dv$, we get $\alpha\wedge dF\wedge dF_t=t\,\alpha\wedge dF\wedge dG+o(t)\ne0$ for small $t\ne0$. This is condition (*) of fields §4.
5. **Solve for $V$.**
   - $V=K/A$ takes the values $(1,0,0)$ on these forms off the core. The last value holds because $(\Phi_t)_*V=V$, by commutation and because $A$ is a leaf constant. By continuity the same holds through the core.
   - The coframe is $C^{r-1}$: $\alpha\in C^r$, $dF\in C^{r-1}$, and $dF_t=d(F\circ\Phi_t)\in C^{r-1}$ because the flow of a $C^r$ field is $C^r$ ([Hartman, ODE, Ch. V §4, Thm 4.1, p. 100](https://find.library.upenn.edu/catalog/9932101003503681)). Cramer's rule gives $V\in C^{r-1}$ on a patch.
   - Pushforward by the $C^r$ flow of $B$ covers a tube.
6. **Recover $K$, $A$ and $\Psi$.**
   - The $V$-orbits close after one longitudinal turn (fields §2, $|M|=1$). Their period is $2\pi|A|$.
   - The first-return time to a smooth meridional section is $C^{r-1}$ by the implicit function theorem. So $A\in C^{r-1}$ and $K=AV\in C^{r-1}$.
   - Then $d\Psi=(B\times K)^\flat\in C^{r-1}$, so $\Psi\in C^r$.

**What item 1 alone gives.**
- **Disk.** [Disk §3](../X165/disk_regularity.md#3-cost-of-building-the-definite-disk) loses three derivatives from $\Psi$ and two from $K$. Starting from $\Psi\in C^r$ and $K\in C^{r-1}$, I recounted each step: the disk chart is $C^{r-2}$; the density, angle change, longitude shift and radius change are $C^{r-3}$. So the actual disk ($X$, $b$, $\omega$, and the lifts of pressure, $G$ and $I$) is $C^{r-3}$. With disk §4 at $m=r-3$: **P5 at $r=7$ and P6 at $r=8$.**
- **Local rotation at $r=8$.** The unreduced count of [rotation §1](../X165/rotation.md#1-a-finite-start-for-the-circle-argument) needs seven derivatives of $U$ and $V$ and eight of $H$ ([REVIEW check 5](../X165/REVIEW.md#5-local-rotation-with-nonzero-binormal-entry)). At $r=8$, item 1 gives $K,A\in C^7$, so $U\in C^7$. Also $V=[R,B]\in C^7$ and $H\in C^8$.
  - I recounted the coefficients without the reductions of item 3. At most eight derivatives of $H$ occur (through $D\Delta G$, read at two derivatives) and at most seven of $B$.
  - The start (X154 circle through degree five) needs $K\in C^6$.
  - The statement "$B,p\in C^9$" in rotation §1 is therefore not needed once $K\in C^7$.

**Scope note.** The definite hypothesis enters only at step 3, as $\operatorname{Hess}\Psi(Z,Z)\neq0$ at one curved point. The proposal's remark about a merely $C^1$ label is exactly the converse sentence of fields §4. It still requires a supplied $C^1$ extended generator and a definite $C^2$ primitive.

## 2. Item 2: transverse expansions, P5 at $C^5$ and P6 at $C^6$

**Verdict: ACCEPTED.** Set $m=r-1$. By item 1, $K\in C^m$, $\Psi\in C^{m+1}$, and $B,F\in C^{m+1}$.

### 2.1 The rules

A map $f$ of the disk (possibly depending on a circle parameter) is in **$E_j$** if:
- $f=P+R$ with $\deg P\le j$ and $R=o(|z|^j)$, and
- $Df=DP+o(|z|^{j-1})$,

uniformly in the parameter. $C^j$ implies $E_j$ by Taylor's theorem applied to $f$ and to $Df\in C^{j-1}$. I checked each rule.

1. **Products and smooth functions of $E_j$ data are $E_j$.** Expand. The truncation error is $O(|z|^{j+1})$, and every cross term with a remainder is $o(|z|^j)$, or $o(|z|^{j-1})$ after one derivative.
2. **Composition with a centered $E_j$ change $\phi$ is $E_j$.** Use $|\phi(z)|\le C|z|$ and Lipschitz continuity of the polynomial parts.
3. **Inverses.** Let $\phi\in E_j$ be a $C^1$ local diffeomorphism with $\phi(0)=0$ and $D\phi(0)$ invertible, with polynomial part $\Phi_j$ and formal inverse $\Psi_j$. Then
   - $\phi(\psi(w))-\phi(\Psi_j(w))=o(|w|^j)$, and bi-Lipschitz continuity gives $\psi-\Psi_j=o(|w|^j)$;
   - $D\psi=(D\phi\circ\psi)^{-1}$. Since $(M+E)^{-1}=M^{-1}+O(|E|)$, this equals the formal series plus $o(|w|^{j-1})$.
4. **$E_{j-1}$ times $E_j$ vanishing at $0$ is $E_j$.** The only delicate terms are $R_aQ=o(|z|^{j-1})O(|z|)$ and $(DR_a)b=o(|z|^{j-2})O(|z|)$. Both are fine. This is where the **derivative** clause of $E_{j-1}$ is used.
5. **Rotation averages, rotation primitives $\frac1{2\pi}\int_0^{2\pi}v\,h(\mathrm{Rot}_vz)\,dv$, and $\int_0^1f(\sqrt u\,z)\,du$ preserve $E_j$.** These are linear and isometric, or contracting, in $z$. Differentiation under the integral sign is legitimate since $f\in C^1$.

### 2.2 Ledger for the X162 §4 construction

| Step | Input | Output |
|---|---|---|
| $C(v)=2\int_0^1(1-\tau)\operatorname{Hess}\Psi(\tau v)\,d\tau$ | $\Psi\in C^{m+1}$ on the plane | $C,C^{1/2}\in C^{m-1}$ (the square root is analytic on positive matrices) |
| $z=C^{1/2}(v)v$ | rule 4 | $z\in E_m$ |
| $Dz=C^{1/2}+(DC^{1/2})[\cdot]\,v$ | $C^{m-1}$ plus ($C^{m-2}$ times $v$) | $Dz\in E_{m-1}$ (the "stronger assertion") |
| $v(z)$, $Dv=(Dz)^{-1}\circ v$ | rules 1–3 | $v\in E_m$, $Dv\in E_{m-1}$ |
| density $j=(FK\cdot n_0)\circ v\cdot\det Dv$ | $FK\cdot n_0\in C^m$ | $j\in E_{m-1}$. **This needs $Dv\in E_{m-1}$, not just $v\in E_m$.** |
| $q=(Y\cdot n_0)/(K\cdot n_0)$ | $Y\in C^{m+1}$, $K\in C^m$ | $q\in E_m$ in $z$ |
| $J=\langle j\rangle$, $f=\partial_\theta^{-1}(j/J-1)$ | rules 1, 5 | $J,f\in E_{m-1}$ |
| flattening $\mathrm{Rot}_{f(z)}z$ and its inverse | rules 4, 3; derivative $\mathrm{Rot}_{f(0)}$ at $0$ | $E_m$ |
| $q$ re-expressed, $\nu=\pm1/J$ | rule 2 | $q\in E_m$, $\nu\in E_{m-1}$ |
| $f_1=\nu^{-1}\partial_\theta^{-1}(\langle q\rangle-q)$ | the primitive is $E_m$ and $0$ at $0$; rule 4 | $f_1\in E_m$ |
| multiplier $g=(\int_0^1(J\langle q\rangle)(\sqrt u z)\,du)^{1/2}$ | rule 5 | $g\in E_{m-1}$; radius change and inverse $E_m$ |
| speed $\omega=\nu/(g_0\langle q\rangle)$, $g_0=\mathcal L/2\pi$ | | $\omega\in E_{m-1}$ |
| $X(z,\phi)=\mathcal F(\phi-f_1(\cdot),v(\cdot))$, with $\mathcal F$ the flow of $K$ from the plane | $\mathcal F\in C^m$ jointly in time and space; Taylor's formula in $(t,v)$ about $(\phi,0)$, uniform on the circle | $X\in E_m$ with continuous longitudinal coefficients |
| $B\circ X$, $J\circ X$ | $B\in C^{m+1}$, $J\in C^m$ | $E_m$ |

Each change is also an honest $C^{m-2}$ map ($z\in C^{m-1}$, $j,f,f_1,g\in C^{m-2}$), so $X\in C^{m-2}\supset C^2$ for $m\ge4$. The polynomial phase translation (for $c_{03}=0$) and the polynomial flux translation of $l$ are $E_\infty$ and can be inserted before Taylor's formula. Alternatively they can be handled at the end, as [disk §6](../X165/disk_regularity.md#6-a-conditional-version-with-c1-fields-and-transverse-expansions-only) allows.

**What disk §6 needs, and where it comes from:**

| Input | Supplied by |
|---|---|
| an actual normalized joint disk | X162 §4, whose identities need only $C^1$ changes |
| $X\in C^1$ through $0$ and $C^2$ at positive radius | $X\in C^{m-2}$ |
| profiles differentiable at positive radius | $C^{m-2}$ |
| $n\ne0$ | definiteness |
| linear strength variation | $\nabla F=2F\kappa N_f\ne0$ |
| $B\circ X$ through $m$ | ledger |
| $X_u,X_v,J\circ X,\omega$ through $m-1$ | ledger |

Disk §6 is an ACCEPTED row of [X165 REVIEW](../X165/REVIEW.md#verdicts) ("Same row conclusions for $C^1$ fields …"), together with the row-consequence row "For these real disk inputs P5 forces …". I spot-checked the three §6 steps this application leans on:
- **pressure derivative through $m-2$.** $\nabla p=J\times B$ holds through $m-1$; divide by $u$ on a diameter.
- **$G$ through $m$.** Integrate the mean equation; each integration in $\psi$ gains two degrees.
- **curl row.** $(W-W_0)\cdot d_zX$ is $O(|z|)$ through $m$ times data through $m-1$.

**Consequences.**
- $m=4$ ($r=5$) gives **P5**. By the accepted consequence row, it also gives the four-row (X161) application, the restriction of an active second pair to the matched conic, and a **circle at zero pressure slope**.
- $m=5$ ($r=6$) gives **P6**. By [X162 disk §4](../X162/disk.md#4-which-result-applies) and [disk §5](../X165/disk_regularity.md#5-exactly-what-the-lower-order-buys), $k,\tau,\sigma$ are constant and the closed core is a **circle**.
- Longitudinal analyticity of $k,\tau$ comes from [magnetic time](../X165/disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1) at $C^{1,\alpha}$. It costs no transverse derivative.

**Without item 1**, the same rules apply with $K\in C^{r-2}$ and $\Psi\in C^{r-1}$, that is $m=r-2$. This gives P5 at $r=6$ and P6 at $r=7$.

## 3. Item 3: the trace estimate and local rotation at $C^6$

**Verdict: ACCEPTED.** Take $r=6$. Then $B,p,F,H\in C^6$, and by item 1, $K,A\in C^5$, $\Psi\in C^6$, $U,V\in C^5$, $u=c\cdot U\in C^5$.

### 3.1 Two regularity gains

**(a) $c\in C^{5,\alpha}$ and $Dc\in C^{5,\alpha}$, for every $\alpha<1$.**

The proposal cites "the induction of the time lemma". That lemma, [disk §1](../X165/disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1), is written at the $C^{1,\alpha}$ level. Here is a direct two-line replacement using exact formulas (identities A3, A8, A9 in [identities.txt](checks/identities.txt), with MHD checks B on ABC and Solov'ev):
$$\Delta H=\operatorname{div}(DB)=\operatorname{tr}(M^2),\qquad \operatorname{curl}c=0,$$
$$\operatorname{div}(Dc)=3\operatorname{tr}(M\nabla c)-2\operatorname{tr}(M^3),\qquad (\operatorname{curl}Dc)_k=-\epsilon_{kli}\,\partial_iB_j\,\partial_lc_j .$$
1. The first formula needs only $\operatorname{div}B=0$. Since $\operatorname{tr}(M^2)\in C^5\subset C^{4,\alpha}$, interior Schauder regularity gives $H\in C^{6,\alpha}$, so $c\in C^{5,\alpha}$. The source is Gilbarg–Trudinger, *Elliptic PDE of Second Order*, Thm 6.17, §6.4; for constant coefficients, Lemma 4.4 and Thm 4.6. I could not confirm the page number of Thm 6.17 online.
2. For the curl formula, use $Dc=\nabla(DH)-M^\top c$ when $c$ is a gradient.
3. Both right sides are then $C^{4,\alpha}$. Since $\Delta(Dc)=\nabla\operatorname{div}-\operatorname{curl}\operatorname{curl}\in C^{3,\alpha}$ classically, the same theorem gives $Dc=6a_3\in C^{5,\alpha}$.

Hence:
- $\nabla DH=Dc+M^\top c\in C^5$;
- $D^2H=|c|^2+B\cdot Dc\in C^5$, so $G=\nabla D^2H\in C^4$;
- $P=2Dc\in C^5$;
- $d=Du=\nabla DH\cdot U+c\cdot V\in C^5$. This uses $DU=MU+V-(u/A)K$ and $c\cdot K=0$.

**(b) $\Delta G\in C^3$.** The general identity is
$$\Delta D^2H=D^2\Delta H+D\mathcal LH+\mathcal L(DH)\qquad\text{(A1, A2).}$$
Each term is $C^4$:
- $D^2\operatorname{tr}(M^2)$ uses $DM=\nabla c-M^2$ (A4) and $D\nabla c=\nabla Dc-(\nabla c)M$ (A5);
- $D\mathcal LH$ uses $D\Delta B=\nabla\operatorname{tr}(M^2)-\mathcal LB$ (A7, with $\Delta c=\nabla\Delta H$);
- $\mathcal L(DH)$ uses $\nabla DH\in C^5$.

Then $\Delta G=\nabla(\Delta D^2H)\in C^3$.

### 3.2 Derivative ledger for X154 (2)–(11)

"Read at $k$" means the equation is differentiated $k$ times in the five-jet argument. The coefficient class needed is $C^k$.

| Row | Form after reduction | Coefficient class available | Read at | OK |
|---|---|---|---|---|
| (2), $DU$, $DV$, $\operatorname{div}U$, $B\cdot U$, $B\cdot V$ | X154 (2) | $C^4$ ($M$, $\nabla A$, $\mathcal L_KB^\flat$, $K$); $\nabla F\in C^5$; $B\in C^6$ | 4, 4, 4, 5, 5 | yes |
| (4) $\Delta u+2T_V=0$ | divergence of $DV$ | $M\in C^5$ | 3 | yes |
| (5) $\Delta d=4Su+E$, with $E=(\Delta B)\cdot\nabla u-2E_1$ and $E_1=\operatorname{tr}((DM)\nabla V-M(\nabla(MV)+(\nabla V)M))$ | $DT_V=-Su+E_1$ (A10), $D\Delta u=\Delta d-\mathcal Lu$ (A13) | $C^4$ | 3 | yes |
| (6) $\Delta(Dd)=6Sd+4[D,S]u+DE+(\Delta B)\cdot\nabla d$, expanded as $G\cdot\Delta U+P\cdot\Delta V+2c\cdot\nabla T_V-6Sd+Q:\nabla^2u=O_1$ | $[D,S]$ has coefficients $DM$ and $\nabla^2B$ (A12); $D\nabla u=\nabla d-M^\top\nabla u$ (A11); $D\nabla V$ adds only $\nabla^2u$ | $C^3$ (the worst are $\Delta G$, $\nabla^2c$, $D\Delta B$, $D^2M$) | 3, then trace | yes |
| (7) $4c\cdot\nabla(Su)=O_2$ | $D$ of (6); $D\Delta U$ via $DU$; $D\Delta V$ via (4); $D(2c\cdot\nabla T_V)\to-2c\cdot\nabla(Su)$; $-6S(Dd)\to+6c\cdot\nabla(Su)$ | $C^2$ (the worst is $D\Delta G$) | 2 | yes |
| $u_5\simeq c\cdot U_5$, $d_5\simeq\nabla DH\cdot U_5+c\cdot V_5$ | | $c,\nabla DH\in C^5$ | 5 | yes |

Every identity is classical at these classes, so no remainder estimate is ever differentiated. In the five-jet argument every product with a lower jet is bounded by $C|j^4(U,V)|$ uniformly on a compact tube.

The frozen system (10)–(11) at the core is injective when $\beta=N\cdot ML\ne0$ and $c_0=b^2\kappa\ne0$:
- I redid the [X154 §3](../X154/continuation.md#3-uniform-estimate-for-the-traces-of-fifth-derivatives) computation by hand. The $y$-coefficient is $12c_0\beta^2e$; then the $x$-coefficient is $12c_0\beta f$. This includes the $M$-entries other than $\beta$, which drop out.
- [kernel.txt](checks/kernel.txt) gives rank 60 of 60 for generic symbolic parameters and at five random rational points. At $\beta=0$ the kernel has dimension 1.
- In the definite case $\operatorname{Hess}\Psi(L,L)=-(A/b)\beta\ne0$. So [rotation (2)](../X165/rotation.md#1-a-finite-start-for-the-circle-argument), $|\nabla^3\Delta Z|\le C|j^4Z|$, holds on a tube at $r=6$.

### 3.3 Start and improvement

1. **Circle.** By item 2, the core is a circle at $r=6$.
2. **[X154 circle](../X154/circle.md) through $m=4$.** Each step $m$ reads (81) and the divergence at degree $m-1$, the azimuthal row at degree $m$, and $\partial_\phi$ of degree-$m$ coefficients in (82)–(83). It needs $K\in C^{m+1}$, which is exact at $m=4$, and $h=\bar\lambda-\lambda\in C^m$; here $h\in C^5$. The result is $K-R=O(r_\perp^5)$ and $h=O(r_\perp^4)$.
3. **The 4-jet of $Z$ vanishes.**
   - Let $K-R\in C^5$ have zero transverse 4-jet along the core. Then every derivative of order at most 5 with at most four transverse slots vanishes on the core: tangential derivatives commute.
   - Hence $V=[B,K-R]$ has zero 4-jet. The tangential term has one $\partial_l$; the other terms have factors $B_\perp=O(r)$ or at most four derivatives of $K-R$.
   - $U=a(K-R)-(B\cdot(K-R)/A)R$ has zero 4-jet too.
   - With $Z=(U,V)\in C^5$ this gives $|\nabla^iZ|\le Cr_\perp^{5-i}\le Cr_\perp^{4+1/2-i}$ for $i\le4$. That is [rotation (3)](../X165/rotation.md#2-uniform-improvement-of-vanishing-order-on-a-circle) at $d=4$, $\theta=1/2$, again exact.
4. **[Rotation §2](../X165/rotation.md#2-uniform-improvement-of-vanishing-order-on-a-circle).** It uses only:
   - $Z\in C^5$, so $\Delta$ of a third derivative is continuous;
   - (2);
   - the leading orders of (1), with Lipschitz $c$ and a $C^1$ longitudinal coefficient;
   - $j^3Z\in C^2$ for the Carleman point estimate (X154 (12)).

   The improvement, least-period step and absorption need no further derivatives. So **$K=R$ near the core** at $r=6$.

## 4. Item 4: continuation on the adjoining $A\ne0$ interval at $C^6$

**Verdict: ACCEPTED.** On regular bands, $B,s\in C^6$ give $K\in C^5$ ([fields §1](../X165/fields.md#1-a-literal-low-regularity-formulation)), so $v=K-R\in C^5$.

**[S6 local Cauchy step](../../rounds/R22/strategy/strategy.tex#L553).**
- It needs $U=v-fK\in C^3$:
  - $\operatorname{div}(\mathbf B^2U)$ and $\mathbf B^2\operatorname{div}U$ use $\mathbf B^3U$;
  - (bint) uses $\mathbf B^2j^1U$;
  - the $L$-transport uses $j^2z$.
- Coefficients:
  - $\ell_0,\ell_1$ (built from $K$ and $\nabla B$) are differentiated twice;
  - $M_0,M_1$ (built from $\nabla K$, $\nabla^2B$, $\nabla^2\mathcal H$) once;
  - the Frenet frame of the field lines is $C^{r-2}$.
- The Carleman weight needs $\Delta^2\varphi$, that is $s\in C^4$.
- This is all within $C^6$, $C^5$.

**Patch-to-leaf propagation.** It uses magnetic-time analyticity at $C^{1,\alpha}$, $K(\Phi_tx)=D\Phi_tK(x)$, and affine $R$.

**[Resonant intervals](../../rounds/R22/strategy/strategy.tex#L648).**
- $k,N,L$ use one derivative of $B$; $\tau,\lambda,x,y$ two.
- $d=-1+2(x'-2\tau y)/b$ uses three.
- $Dy=(x'+x^2-y^2+b/2)'$ and $DE=S'$ use four.
- Jacobi needs $V,W\in C^2$, and $T(DE)=D(TE)$ needs $E\in C^2$.

All of this fits $B\in C^6$ (I count at most five derivatives). With the [interval argument of X162 §5](../X162/geometry.md#5-from-one-circle-to-the-whole-solid), equality propagates up to the first zero of $A$. Continuation at $r=8$, needed for the item 1 intermediate count, also rests on this recount; the original count was "$C^8$ generator", i.e. $r=9$.

## 5. Symmetry-field (witness) formulation, kept separate

The proposal and the verdicts above are in the **angular** formulation, with the canonical $K$ from a given filling. For the normalized witness formulation of [fields §3](../X165/fields.md#3-what-the-vacuum-argument-transfers-to-current) (ACCEPTED row "normalized solenoidal commuting $C^1$ pair", with $uF=0$), the accepted count is "$u\in C^{r-2}$ by the solve with $\alpha,dF,dG$". The witness there is a solenoidal $u\in C^1$ with:
- $[u,B]=0$, $\alpha(u)=1$, $uF=0$ (equivalently $up=0$);
- $u\parallel B$ on a closed orbit;
- a definite Hessian of the cross form $\iota_u\iota_B\Omega$ at one point.

**Remark (CLAIM, internally checked).** The item 1 trick improves this to **$u\in C^{r-1}$ for $r\ge2$**.
1. $(\Phi_t)_*u=u$ by commutation of $C^1$ fields. With $uF=0$ this gives $dF_t(u)=0$.
2. The computation of item 1 steps 3–4 applies verbatim, with $Z\Psi_u=-G$ from fields §3. So $\alpha,dF,dF_t$ form a $C^{r-1}$ coframe, and $\Psi_u\in C^r$.
3. By fields §3, the small levels of $\Psi_u$ form a local angular filling with label in $C^r$, and $u=K/A$ there (the same three equations). The definiteness of the two primitives is equivalent, since $d\Psi_K=A\,d\Psi_u$ with $A$ a leaf constant.
4. So the local conclusions carry over: P5 at $C^5$, P6, a circle and local rotation at $C^6$.

Continuation beyond the core tube needs the filling, or a witness on the whole regular interval as in [fields §6](../X165/fields.md#6-a-witness-formulation-on-the-given-regular-interval). That is not covered here at finite regularity.

**No statement** is made for the problem statement's weak symmetry field (W), $u\cdot\nabla B=0$, $B\times u=\nabla p$, $\operatorname{div}u=0$, without the pairing and commutation conditions. On closed-line surfaces it is strictly weaker ([PROBLEM_STATEMENT](../../PROBLEM_STATEMENT.md)).

## 6. Which counts survive if a part fails

All counts are definite, in the angular formulation. A dash means "not used".

| Assumed valid | P5 | P6 and circle | local rotation | continuation on $A\ne0$ |
|---|---|---|---|---|
| none (accepted X165) | 8 | 9 | 9 | 9 |
| item 1 only | 7 | 8 | 8 | 8 with item 4, otherwise 9 |
| items 1, 2 | 5 | 6 | 8 | 8 with item 4 |
| items 1, 3 | 7 | 8 | 8 (circle-limited) | 8 with item 4 |
| items 2, 3 without item 1 | 6 | 7 | 7 (needs $K\in C^5$, i.e. $r-2\ge5$) | 7 with item 4 |
| items 1, 2, 3, 4 | **5** | **6** | **6** | **6** |

Every row is a valid sufficient count, given the items it lists. I found no failure, so the last row stands.

## 7. Structure, limits and what was not done

**Structure (heuristic).**
- The decisive idea is item 1: one derivative is lost only once, in $dF$, so $K\in C^{r-1}$. Items 2–4 are bookkeeping once that is known.
- Every count is now limited by a single mechanism:
  - $K\in C^{r-1}$ caps the transverse expansion of the $K$-flow at degree $r-1$, so P5 needs $r-1\ge4$ and P6 needs $r-1\ge5$;
  - the trace estimate needs fifth derivatives of $Z$, so $K\in C^5$.
- So $C^5$ and $C^6$ are the natural floors of **this** route.
- Going lower would need either a transverse expansion that does not pass through the $K$-flow, or a trace estimate at lower jet order. I see neither.

**Not done.**
- Whether item 4's continuation already works at $r=5$. My rough count suggests yes on the Cauchy step, and the resonant interval uses about five derivatives of $B$. This is unchecked. It is also moot in the definite case: continuation starts from the rotational core tube, which needs $r=6$. It would matter only for a known-side start elsewhere, about 1 h.
- A cluster run. None was needed.
- An independent replay of X165's certificates. Not needed: unchanged.

**Pending.** No unfinished runs and no cluster requests.

**Suggested graph update (for the orchestrator).** Amend X165 REVIEW's proposed entries 5 and 6 to the counts in the summary: definite P5 at $r=5$; P6, circle, local rotation and continuation on $A\ne0$ at $r=6$. Keep the $C^8$/$C^9$ statements as superseded evidence. Record the witness remark of §5 as CLAIM.

**Next.** I see no remaining gain in the definite case worth a lane. X165's [next step 3](../X165/REVIEW.md#next-steps), a low-order replacement for the zero-Hessian frequency argument, is the place where finite counts are still huge.

## Reproduction

From the repository root:
~~~sh
SW_THREADS=1 SW_MEM_GB=2 SW_CORES=0-3 swarm/sw run M184 swarm/M184/checks/identities.py   # about 1 min
SW_THREADS=1 SW_MEM_GB=2 SW_CORES=0-3 swarm/sw run M184 swarm/M184/checks/kernel.py       # about 1 min
~~~
The outputs are [identities.txt](checks/identities.txt) (27 OK) and [kernel.txt](checks/kernel.txt) (rank 60, 59 at $\beta=0$).

## References

- [X165 review/definite.md](../X165/review/definite.md) (under review)
- [X165 REVIEW](../X165/REVIEW.md) (accepted scope)
- [X165 result](../X165/result.md)
- [fields](../X165/fields.md)
- [disk_regularity](../X165/disk_regularity.md)
- [rotation](../X165/rotation.md)
- [X162 geometry](../X162/geometry.md)
- [X162 disk](../X162/disk.md)
- [X154 continuation](../X154/continuation.md)
- [X154 circle](../X154/circle.md)
- [S6](../../rounds/R22/strategy/strategy.tex#L553)
- P. Hartman, *Ordinary Differential Equations*, SIAM Classics 2002, Ch. V §4 "Higher order differentiability", Thm 4.1, p. 100. Used for the $C^k$ flows of $C^k$ fields.
- D. Gilbarg and N. Trudinger, *Elliptic Partial Differential Equations of Second Order*, Springer Classics 2001, Thm 6.17 (§6.4, interior higher regularity of $C^2$ solutions). The page number could not be confirmed online. For the Poisson equation alone: Lemma 4.4 and Thm 4.6 (Ch. 4).
