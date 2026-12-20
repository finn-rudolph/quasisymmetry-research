# M300 brief notes

- **Closest earlier work:**
  - M277 (the vacuum conic; its referee checked it in M126's `level4.py`, `review/m126_conic.py`);
  - M132 (census of $\mathbb F_p$-points on Fix and the ladder, CLAIM; blind to the conic);
  - M149 (`work/q0/lyap.py`: shooting for periodic orbits of the flow without the $\Xi_4$ constraint near helix A,
    none found, CLAIM);
  - X67 (`closed_flow.py`: closed orbits with $\Xi_4$ not constant);
  - M161 (`47cc635d`, open).

  Nobody has searched for periodic orbits of $X$ with $\Xi_4$ constant away from helices.
- **What is new:** a real-number search for symmetric periodic orbits on the full solution set
  $\{X^k\Xi_4=0\}$. It is complementary to the census, which sees only $\mathbb F_p$-rational points.
- **First test:** `swarm/M300/brief/conic_shoot.py` → `conic_shoot.txt` (2.3 s, rc 0).
  - The conic's symmetry point was built from its axis data. It lies on Fix exactly. $Q''$ from the export matches
    the Taylor value to $9\cdot10^{-16}$, and $\Xi_4=h_{FFF}$ to $4\cdot10^{-14}$.
  - Integrating X64's export of $X$ over half a cell reaches the other symmetry point ($|K|^2=A-e$, arrival
    residuals ≤ $3\cdot10^{-12}$), with $\Xi_4$ constant to $10^{-9}$.
  - So the engine works, and the conic is a symmetric periodic orbit of $X$ with $\Xi_4$ constant. This is a third
    check, beside `level4.py` and M277's own.
  - The shooting Jacobian: one null direction (scaling, $4\cdot10^{-7}$). With $k$ fixed it has full rank 9, but two
    singular values are small ($3\cdot10^{-3}$ and $2\cdot10^{-4}$ against $1.6\cdot10^5$). The conic is isolated
    but soft in two directions, consistent with M277's rigidity in outline.
  - Basin test: unfinished. Levenberg–Marquardt from $10^{-2}$ perturbations did not finish within 4 minutes. I
    killed it.
- **Likely failure point:**
  - Certification. Constancy of $\Xi_4$ is overdetermined, so a numerical orbit stays CLAIM unless it is
    identified algebraically.
  - Coverage. A search cannot prove that there are no other orbits, so a "yes" to (R4$^{\rm per}$) remains
    heuristic.
  - Poor conditioning (the soft directions) and integration through $Q\to0$ will make random searches slow and
    produce near-solutions.
- **Recommendation:** launch, with corrected expectations.
  - The lane is a counterexample search plus a test of local dimension. It is not a proof route for Q8.
  - Even a proved symmetric "yes" would not settle Q8: closed axes need not be stellarator-symmetric, and orbits
    through $Q=0$ lie outside the chart. So the brief carries the non-symmetric question as the second target.
  - The useful structural output is the local dimension of any orbit found. Rung 2 of the ladder leaves open
    families whose image has dimension ≤ 2, and generic closure needs exactly two.
  - It does not serve the round's aim (the pressure theorem); the user allowed lanes beyond the aim until 13:00.
  - Changes against the problem as given:
    1. The question now excludes the helical points P\* (828a3af9). Their data are constant modulo the rotation,
       so M277's wording of (R4$^{\rm per}$) is false as stated.
    2. "Settles Q8" was weakened to what a symmetric search can give.
    3. The rotation-invariant arrival conditions and the validated float engine were added.
