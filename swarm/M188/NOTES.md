STATUS 21:30 | now: single-torus tests on the exact web family (finite-return members any filling, irrational/sheared members), proofs of exclusion lemmas written | since last: proof.md (reversing isometries = mirror or half-turn; similarity symmetry excluded; 2nd-order closure at c grad phi); first T1 result: iota=1/3 member has no nonresonant QS torus (numerical) | next: T2 runs, 2nd-order numerical check, then finite-return theory

# M188 notes

Started 2026-12-13 20:55. Deadline 2026-12-14 00:55.

## Working picture (not yet proofs)

- **Field-line chart.** With $P=\mathrm{id}$, $V\cong D\times S^1$ with coordinates $(a,t)$, $t=\Phi$,
  $\mu=\iota_B\mathrm{vol}$ basic on $D$. Euclidean metric $=dt^2/F+h_{ij}(a,t)\,da^ida^j$, $\det h=1/F$ in
  $\mu$-Darboux coordinates. A closed-line vacuum field is a flat metric of this form, periodic in $t$.
- **Transverse candidate, $P=\mathrm{id}$.** A circle $\Gamma\subset D$ and a degree-one $\alpha:\Gamma\to S^1$ with
  $F(a,t)=f(M\alpha(a)-N't)$, $N'=N-M\iota\in\mathbb Z\setminus0$. So all profiles on $\Gamma$ are translates and
  the phase winds $M\neq0$ times.

## Results so far

1. **Conical class excluded (internally checked, short).** $\Phi=\operatorname{Re}h(\zeta)$, $\zeta$ the
   stereographic coordinate of $x/|x|$ (radial projection, a harmonic morphism). Lines lie on spheres and on cones
   $\operatorname{Im}h=\Psi$; all close. $F=E(\Phi,\Psi)/r^2$. Nonresonant QS on a torus with section $\Gamma$ in
   the $(r,\Psi)$ plane gives $\max_tF=\max f$ on every line, so $r^2=E_{\max}(\Psi)/\max f$ on $\Gamma$: $\Gamma$
   would be a graph over $\Psi$, impossible for a closed curve. No Euclidean symmetry is needed for the argument;
   dilation is the symmetry used.

2. **proof.md** (internally checked): Lemma 1 field-line chart $X_t=X_u\times X_v$; Lemma 2 reversing isometries of
   $(V,\mathbf B)$ are mirrors (then $P=\mathrm{id}$ and (B) applies) or half-turns (no closure); Lemma 3 continuous
   similarity symmetry excludes all nonresonant QS tori; Lemma 4 = (A) with $\max F,\min F$; Proposition 5
   second-order return at $c\nabla\phi$.
3. **Exact finite-return fields with no mirror exist**: paraboloidal members of `refs/vacuum_nested_surfaces.tex`
   with rational constant $\iota=j/q$ (code `web.py`, checks `web_check.py`: div, curl, metric, label, $P^q=\mathrm{id}$
   to 1e-12). They are sums of two harmonic-morphism charts, not single-chart. So finite return does not force a
   mirror or a single-chart harmonic morphism.
4. **T1** (`web_test1.py`, output `web_test1.txt`): for $\iota=j/q$ members, $T=\oint dl/|B|$ is a function of the
   label, strictly monotone, so any candidate section for any filling is a label circle; on label circles
   $\max F$ along the line varies. No nonresonant QS torus (numerical, float64).

## Wall-clock note
The first status time was wrong; real start 20:55, the clock runs slowly relative to the work, so check `date`.
