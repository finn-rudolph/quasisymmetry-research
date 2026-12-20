# M311 brief notes

**Closest earlier work.**
- **X314, Theorem Q** (ACCEPTED). It covers closed lines on a collar. The strength on one torus and the class fix the
  field; in smooth regularity the difference is flat. Files: `swarm/X314/trace.md`, `swarm/X314/REVIEW.md` Q1–Q2.
- **The X314 referee's lemma** (CLAIM). It recovers the trace from $|B|_S$ and the asymptotic cycle.
- **M289** covers constant $\lambda$. Theorem V says the trace and $\lambda$ determine the field. K2 says $\iota'$ is
  affine in $\lambda$ with positive slope. For nonconstant $\lambda$ with the same $\lambda$ profile, NOTES records
  formal uniqueness as "easy" (not written); the smooth step failed. Files: `swarm/M289/result.md`, `flat.md`,
  `kam.md`, `NOTES.md`.

**What is new.**
- The data are the transform profile, not the $\lambda$ profile, for nonconstant $\lambda$.
- The rational torus, with and without shear.
- Smooth versus analytic.

**First test.** `brief/slab_kernel.py` → `brief/slab_kernel.txt`, under `swarm/sw run`, 2 cores, about 1 min.
- *What it is.* The linearised force-free slab $\mathbf B=(0,B_y,B_z)(x)$, $\operatorname{curl}\mathbf B=\lambda(x)\mathbf B$,
  with one helical harmonic and the same $\lambda$ profile. The term $\lambda'(\psi)\,\delta\psi$ is kept. The
  solution space is computed exactly over $\mathbb Q$ by power series to order 9.
- *What it showed:*
  - *Resonant and sheared:* one solution with $b=O(1)$, the displacement-type one that changes the trace; none with
    $b=O(x)$.
  - *Nonresonant:* the two Cauchy data, and none with $b=O(x)$.
  - *Resonant and shearless* ($\lambda(0)=0$): one solution with $b=O(x)$ and none with $b=O(x^2)$. This is a
    linear non-uniqueness at fixed trace and fixed profile. It is the indicial pair $\{2,-1\}$ for $b_x$ when
    $k\cdot\mathbf B\sim x^2$, against $\{1,0\}$ with shear.
- *Caveats.* This is one symmetric model at the linear level. A first version had the sign of the $\lambda'$ term
  wrong and found no displacement solution at all; the corrected run reproduces the expected Frobenius exponents.

**My sketch of case 1 (unchecked, for the referee).**
- Take X314 trace.md §2 at the first differing order $k$. It gives $C$ tangent, $\eta$ closed, $\mathcal L_B\eta=0$,
  and $\eta(B)=0$ at constant pressure.
- On a torus with dense lines, pick straight-line angles: these exist for any nonvanishing closed $i_B(f\,dA)$, with
  no small divisors.
- Then $\eta=a(d\theta-\iota d\varphi)+dh$ with $B\cdot\nabla h=0$, so $\eta=a(d\theta-\iota d\varphi)$.
- The resulting change of $\iota$ at order $x^k$ is $a$ times the positive average of
  $|d\theta-\iota d\varphi|^2_{g^{-1}}/B^\varphi$. The flux labels differ only at order $k+1$, so equal profiles give
  $a=0$.
- If right, case 1 is short. The lane's weight is on cases 2 and 3, smooth regularity, and pressure.

**Likely failure point.**
- *Smooth regularity beyond flatness.* The difference equation contains $\lambda(\tilde\psi)-\lambda(\psi)$, which is
  nonlocal, so Carleman estimates do not close. M289 failed exactly there.
- *Case 3 in 3D.* Persistence of the slab mode to all orders needs the coupled-harmonic inner problem at a
  degenerate rational torus.

**Recommendation.** Launch, with the problem as given, cases 1–3 made explicit and the slab result in the brief.
- *What the brief changed.* It splits the rational case by shear order. The first test shows that this is where the
  answer changes.
- *Value.* It is a tool lane, and success excludes nothing: a sheared QS torus would still live in existence across
  rational gaps. But it makes the one-torus shear question (2baabc0b, M289) an existence question. The case-3
  non-uniqueness, if it is real, is a new free parameter at a single torus.
- *Time.* 4 h is enough. Case 1 may take under an hour.
