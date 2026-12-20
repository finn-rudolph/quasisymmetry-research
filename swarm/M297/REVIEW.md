# M297 review: local two-end exclusion of the divergent full-speed end

Referee (Opus 5.5), 20 Dec 2026, cores 12-13. My scripts and logs are in [review/](review/); the scratch files they write
start with `scratch/M297R_`. All my runs are over $\mathbb F_p$, so all my checks are CLAIM-level evidence in the
project's sense (`rules/COMMON.md`, evidence levels).

**Summary.** The lane's local system is right. I re-derived it independently from the equations on: X161's complex
disk instead of X162's exporter, a different chart, my own series code and a different engine. This reproduces
every entry of the lane's table for 21 and every sampled inconsistency in 25. The headline for 21 survives a gap
the lane did not see. **$n$ is a real second parameter, not a scaling**, so the lane's "for every $g$" means every
$g$ at $n=1$. I closed most of that gap for 21. The 25 part is sampled, as the lane says. Some of the lane's
"consistent" entries in 25 are wrong at fixed $n$. Lemma E2 as written is a CLAIM. In 21 it is nearly complete
modulo $p$. In 25 it is a well-supported conjecture on samples. It has no characteristic-0 certificate yet, and its
Lean cost is unknown.

## Verdicts

### V1. The setup: chart, rows and conjugate end — ACCEPTED (as the system to be decided)

*Statement.* At a divergent full-speed end (X151 H, $r=-1$: $x\to Jn$, $D\log k\to-Jn$, $Y\sim t_0k$, $g=t_0^2\ne0$)
take integer-exponent series, Riccati and the six P5 reductions $Q,C,M,N,A_{42},\mathcal B$ times $H^{2,3,2,4,6,6}$.
At the conjugate end take $J\to-J$, its own jets, its own amplitudes and $t_0'$. The profiles are common, with zero
shear (plateau rows: $j_2=j_4=0$, $c_{03}=0$).

*Checks.*
- **Rows.** [review/code/rows161.py](review/code/rows161.py) builds the reduced rows from X161's independent
  complex-disk raw rows (`complex_disk.py`, `use_norm=False`) with X151's multiplier files and X161's own $D$
  (35 s). [review/code/cmp_rows.py](review/code/cmp_rows.py) maps X162's reduced rows into X161's variables. The
  difference has 0 terms for every one of $Q,C,M,N,A,B$. So the rows the lane uses equal an independently derived
  set. Any multipliers give valid consequences, and the chart asserts that no negative order occurs.
- **Chart.** [review/code/chart_s.py](review/code/chart_s.py) is independent of the lane's `series.py`/`local.py`.
  It uses $s=1/k$ exactly, X161's variables $X=x$, $P_0=D\log k$, $T_0=\tau-I_2$ and $D=-P_0\,s\,d/ds$. The
  oscillators are solved as series of the ODE (checked: [review/code/osc_check.py](review/code/osc_check.py)).
  [review/code/two_s.py](review/code/two_s.py) sets up one or two ends over $\mathbb F_p$. It checks units with
  msolve, either whole or after an exact linear elimination (`ELIM=1`, which solves only for variables with a
  constant pivot or, for symbolic $n$, a monomial pivot in $n,h$). It reads dimensions with Singular.
- **Reproduced, 21** ([review/two_s_battery.txt](review/two_s_battery.txt), each under 15 s). One end: order 2
  dim 10 and order 3 dim 8 with all six rows; order 5 dims 4 / 2 / 2 for $QCMN$ / $+A$ / $+B$; all six rows
  inconsistent at order 5. Two ends: order 3 dim 4 with all six rows; order 4 $QCMN$ inconsistent at $g=\pm4/49$;
  $QCM$ and $QCN$ consistent (dims 7, 5); $g=-1/2$ at order 4 dim 3 with $QCMN$, dim 1 with all six; order 5
  inconsistent. Every entry agrees with the lane's table.
- **Weights.** [review/code/weights.py](review/code/weights.py): the expanded system has no weighted homogeneity in
  which $n$ has nonzero weight. At order 4 the only free weight is that of $e_{40}$, which does not occur, whether
  or not $T$ may carry weight. So $n$ cannot be scaled to one (see V3).

### V2. 21 at sampled $g$ — ACCEPTED as modular evidence (CLAIM level: one prime and engine-independent)

As in V1, with my chart. Also: with $t_0'$ an independent unknown (complex $g$ allowed), $QCMN$ at order 5 is
inconsistent at $T=2/7$, $T=12345$ ($n=1$) and $T=3/5$ ($n=2$) ([review/two_s_25order6.txt](review/two_s_25order6.txt)).
So in 21 reality of $g$ is probably not even needed, though this is sampled.

### V3. 21 for all $g$ — accepted in outline. Complete mod 65537 for real $g$ and every $n$, except 6 guard factors tested at $n=1,2,3$ only

*Lane's statement.* For every $g\ne0$, with $QCMN$ through order 5 at both ends, there is no solution, modulo 65537
and 65521.

*Reproduction* (from the repository root, copies of the lane's scripts with my cores in `review/code/`):
- `elimp.py 21 5 QCMN +` (37 s) gives the same 34 guard factors and the same 9-equation residual in
  $T,n,e_{22},e_{04},I_2,\mathrm{pp}_2$.
- `resms.py … n1` (1 s) gives the same degree-30 polynomial $f_{30}(T)$ and its factors.
- `guardtest.py … 5 QCMN 0` (about 6 min) gives 34 of 34 inconsistent.
- The sign $-$ gives the identical guard set and $f_{30}$, consistent with a symmetry $T\to-T$.
- Prime 65521 ([review/elimp21_5_p65521.txt](review/elimp21_5_p65521.txt)): 33 guards, $f_{30}$ of degree 30 with the
  lane's factor pattern, and 33 of 33 guard tests inconsistent ([review/guard21_5_p65521.txt](review/guard21_5_p65521.txt)).

*The gap: $n$.* The lane sets $n=1$ in the residual elimination and the guard tests. It states (result.md §5) that
it "did not prove that $n$ scales out", but treats this as harmless. It is not harmless: there is no scaling (V1).
After $I_2=W/n$ the residual depends on $n$ through $\mu=n^4$ ([review/code/ndep.py](review/code/ndep.py)). What I
added:
- **Residual, all $n$.** [review/code/resms_mu.py](review/code/resms_mu.py) (34 s) keeps $\mu$ symbolic. The
  Gröbner basis contains $f_{30}(T)$, and besides $\mu s_\mu-1$ it has no other element in $(\mu,T)$ alone. So off the
  guard roots the residual is inconsistent **for every $n\ne0$**. `resms.py` at $n=2,3$ returns the identical
  $f_{30}$.
- **Guards, all $n$.** Of the 33 nonzero guard factors:
  - The 22 linear ones, with $n$ symbolic and $t_0'=\pm t_0$ in my chart, are inconsistent
    ([review/guard21_nsym_pm.txt](review/guard21_nsym_pm.txt), about 2 s each).
  - Three nonlinear ones reconstruct to $g=2/3$, $g=-1/7$ and $10g^2-7g-1$. They are inconsistent for symbolic $n$
    at primes where they split (65521, 65173; [review/guard21_nonlinear_nsym.txt](review/guard21_nonlinear_nsym.txt)).
  - The other **eight** nonlinear factors, six polynomials in $g$ ($T^2+64812$, $T^2+24150$, $T^4+14862T^2+10721$,
    $T^4+30218T^2+12320$, and two pairs of quadratics $T^2\pm27234T+54782$, $T^2\pm4251T+29634$ whose products are
    even), are inconsistent at $n=1,2,3$ only (lane's `gbt.py` with `NVAL`,
    [review/guard21_5_p65537_n2.txt](review/guard21_5_p65537_n2.txt), [..._n3.txt](review/guard21_5_p65537_n3.txt)).
    A symbolic-$n$ run on $T^2+21845$ hit the 2 GB cap, so it is unfinished.

*Grade.* Accepted in outline: the case logic is sound (see below) and reproduced. CLAIM for the result: it holds mod
65537 for real $g$, every $n$, except the six $g$-polynomials at unsampled $n$; mod 65521 only at $n=1$, sign $+$.
*Missing for ACCEPTED:* those six at symbolic $n$, and a characteristic-0 certificate (see "What a
characteristic-0 or cluster check adds").

*Case logic, checked.*
- Pseudo-substitution gives consequences for every parameter value. Only content division needs its guard nonzero,
  and all contents are among the tested guards.
- $f_{30}\in$ ideal is the direction needed.
- The guard tests with $t_0'$ free are stronger than the branch $t_0'=\pm t_0$ they cover.
- Reality of $g$ comes from X151 J's order one ($B=3\,\mathrm{Im}\,g$ and the imaginary part of $d$). It is cheap
  and kept, as the lane says.
- Zero shear in 21 is X151 J's order-one $H=0$. It is an input, built into the plateau rows.

### V4. 25 with all pairs, order 6, at sampled $g$ — ACCEPTED as modular evidence on samples (CLAIM)

The lane's 7 samples, all at $n=1$, are reproduced by my chart and engine (`two_s.py 6 QCMNAB … 1`, `ELIM=1`, about
25 s each, [review/two_s_25order6.txt](review/two_s_25order6.txt)). All are inconsistent at order 6, and order 5 is
consistent at $g=4/49$. I added:
- **$g=-1$ without the lane's $\lambda,\lambda'\ne0$.** Inconsistent. The lane's $g=-1$ entry covered only an active
  first pair.
- **$g=1/2$** (irrational $t_0$), which the lane did not run. Inconsistent.
- **$n=2,3$ and two special $n$ at $g=4/49$.** Inconsistent. The two special $n$ ($n\equiv7853,21279$) are values
  where order 5 is genuinely consistent; see E1.
- **Prime 65521 at $g=4/49$.** Inconsistent.
- **Complex $g$ with $B_{11}\ne0$.** Four independent pairs $(t_0,t_0')$ — $(2/7,3/5)$, $(1/2,5/3)$, $(4/9,-7/2)$,
  $(12345,777)$ — are all inconsistent at order 6. The same system is consistent at orders 3–4, so the test is not
  trivial; at $(2/7,3/5)$ order 5 is already inconsistent. With $t_0'$ symbolic the run hit the 2.5 GB cap
  (unfinished).

*Missing:* any statement for all $g$, symbolic $n$, or complex $g$ in general. Nothing in 25 is complete. The lane
says so.

### V5. 25 subcases at order 5 ("first only", "no first pair") — the inconsistencies stand; the "consistent" entries are rejected as stated (E1)

- **Sampled inconsistencies.** "First only, order 5, all six rows", with $g=-1$ and $g=-1/4$: my chart agrees.
- **First pair only.** In fact $QCMN$ alone is already inconsistent at order 5 for $n=1,2,3,5,7,12345$.
- **No first pair.** In the setting of K and L, order 5 with all six rows is inconsistent at $n=1$ and $n=3$.
- **The lane's own data.** Its chart, sent whole to msolve ([review/code/lane_ms.py](review/code/lane_ms.py)), and
  its own residual pickles at $n=1$ (`resms2.py`) also give UNIT in both cases.

### V6. Incidental claims — CLAIM

These are not checked in full. 28 needs nothing new: X165's endpoint is one end with $Z$ free. The order-one check
against X151 J (`check_order1.py`) I read, and it is consistent with my order-0 and order-1 results. The module
times in §3 match M273's `modules.tsv` when an unmeasured module's record maximum is used. For example,
ClockOrdinaryPole's 9,954 s includes 8,417 s recorded for `ClockOrdinaryPoleDivergentCheck`, which has no uniform
measurement. They are upper bounds that overlap.

## Errors and overstatements

- **E1. [result.md §2, 25 table](result.md).**
  - *As written.* The rows "first only | 4 / 5 | QCMN | consistent, dim 5 / 3" and "no first pair … | 5 | all six |
    consistent, dim 1 (the scaling n)" are wrong at fixed $n$.
  - *Why.* `resid.py` keeps $n,h$ as variables, so its dimension counts the $n$ direction. The consistent part lies
    over finitely many $n$: [review/code/resn.py](review/code/resn.py) eliminates to univariate polynomials in $n$,
    mostly in $n^4$. Two of these $n$ lie in $\mathbb F_p$ at $T=2/7$; at both, my independent chart is consistent at
    order 5. So these are genuine special parameters, not an artefact. "The scaling $n$" is a misreading.
  - *Correct statement.* At fixed generic $n$, the first-pair-only system is inconsistent at order 5 with $QCMN$; the
    no-first-pair system is inconsistent at order 5 with all six rows; both are consistent on a finite $n$-locus;
    order 6 with all pairs is inconsistent at the two special $n$ tested.
- **E2. [result.md](result.md) headline and §2.** "For every $g$" in 21 is, in the lane's own computation, "for every
  $g$ at $n=1$". Corrected scope: V3.
- **E3. [result.md §5](result.md).**
  - "21 is complete for all $g$ modulo one prime" contradicts the headline ("two primes"). The lane ran two primes,
    the second only for the sign $+$ and at $n=1$.
  - "25 is shown at four values of $g$ only" contradicts §2's seven; seven is right.
  - "The value of $n$ … X151 J sets the row scales to one on the same grounds" does not apply. X151's argument
    concerns the $2\times2$ indicial minors, which lose $n$. The full system does not.
- **E4. [result.md §2, 25 table, $g=-1$ row](result.md).** The row requires $\lambda,\lambda'\ne0$. As a test of 25
  it covered only an active first pair. Repaired by V4: inconsistent without that condition.
- **E5. [result.md §1, Lemma E2](result.md).**
  - The lemma lists no parameter $n$. A correct statement must quantify over $n\ne0$ real, or prove the orders
    uniform in $n$; the order-5 special $n$ in E1 show the order can depend on $n$.
  - (E2) "integer exponents through $t^N$" is a hypothesis that the companions discharge with the kept fractional
    tests, as the lane says; the lemma itself does not prove it.

## Relation to the graph

- **8760daf8 (21, proved) and aaa773f7 (25, proved).** M297 contradicts neither. It gives a second, local route to
  their divergent full-speed parts. It is new; no fact covers it. X312's "common treatment of all divergent ends"
  (CLAIM, X312 REVIEW line 204) is answered by it in a local form.
- **Proposed new fact** (graph merge to copy; topic: pressure disk, divergent ends):

  > **Local two-end exclusion of the divergent full-speed end (M297) — CLAIM.** In the plateau P5 system
  > ([b29712d1](../../knowledge/graph/b29712d1.md)), take a divergent full-speed end ($x\to Jn$, $D\log k\to-Jn$,
  > $Y\sim t_0k$, $g=t_0^2\ne0$) and a second end with $J\to-J$, its own jets, its own amplitudes and its own
  > $t_0'$. Suppose integer-exponent series without logarithms, and Riccati and the reduced rows times
  > $H^{2,3,2,4,6,6}$ through $t^N$ at both. Suppose common profiles, zero shear and $n\ne0$. Then:
  > (a) without pairs and with $t_0'=\pm t_0$, $Q,C,M,N$ have no solution at $N=5$, for every $g\ne0$ and every
  > $n\ne0$ modulo 65537, except six guard polynomials in $g$ checked at $n=1,2,3$ only; modulo 65521 at $n=1$;
  > (b) with all pairs $(1,1),(2,2),(3,1),(3,3)$, growing and opposite with free amplitudes, all six rows have no
  > solution at $N=6$ at the sampled $(g,n)$ of the review (eight real $g$, five values of $n$, four complex pairs
  > $(t_0,t_0')$, mostly mod 65537, one sample mod 65521); order 5 is consistent at $g=4/49$, and on a finite
  > $n$-locus also in the subcases without the first pair.
  > Evidence: modular Gröbner bases with two independent derivations of the system (X162 rows in the lane's chart;
  > X161 rows in the referee's chart $s=1/k$), Singular and msolve. Files: `swarm/M297/result.md`,
  > `swarm/M297/runs.txt`, `swarm/M297/REVIEW.md` (the review's own logs are not committed). Not proved; no
  > characteristic-0 certificate.

## Open questions

1. **(25, decisive)** Do all six P5 rows at the divergent full-speed end and its conjugate, with all pairs, have
   no solution at order 6 for **every** $(n,g)$, $n$ real nonzero, $g\ne0$, including complex $g$ with $t_0'$
   independent? What is the exceptional set, and is any of it real?
2. **(21)** Are the six remaining guard polynomials in $g$ inconsistent at symbolic $n$? Do the guard factors of 21 reconstruct
   over $\mathbb Q$ to the special $g$ the lane listed from its rational run?
3. **(both)** What is the size of a characteristic-0 certificate (symbolic $T$, and $n$)? The lane's elimination over
   $\mathbb Q$ grew to 6,000-digit coefficients. Does a better pivot order or a different chart keep it small?
4. **(form)** Is there a short contradiction, a few coefficient differences between the two ends, as in X165's
   endpoint? That is the proof to write and formalize.
5. **(21)** Is reality of $g$ dispensable, as V2's samples suggest? Is $r=-2/3$ excluded locally in the same way?

## What it answers

- **Priority 4 of X312's map.**
  - *The question asked.* "Can the two principal parts of one regular function determine the lift before the
    repeated profile calculations?"
  - *M297's answer.* It answers the purpose of the question, not its letter: no regular function is needed. The
    end and its conjugate overdetermine the finitely many real profiles locally, because the rows
    $M_m,N_m,A_m,\mathcal B_m$, $m\ge2$, were never imposed at the end.
  - *Why the brief's expected failure point does not arise.* That point was ordinary regularity from M and N, and
    the argument never leaves the end.
  - *Local or global.* The brief asked for an early decision. The answer is local, in two versions: two conjugate
    ends for 21 and 25, one end with $Z$ free for 28 (unchanged). I agree.
- **What it saves, if completed.**
  - In 25 it would remove every divergent-end comparison that X313 keeps: J §3's partner comparisons, K, L, M, N,
    O, P (including $g=-1$, $B_2=0$) and Q. The module families concerned (ClockOrdinaryPole, ClockProfile,
    ClockMixed, ClockCurveBranch) total about 21,600 elapsed seconds as an upper bound, with overlap. One
    unmeasured module (8,417 s, a record maximum) is included.
  - In 21 it would replace the $r=-1$ global part of X151 J. The PlaceSpin family has $\le3{,}900$ s, and the
    module names do not say which part belongs to it.
  - 28 gains nothing.
  - This is the costly part that X313 says "mere removal of general P6 cannot save".
- **What it does not yet deliver.**
  - 25 is sampled: no symbolic $g$, no symbolic $n$, no complex $g$ in general.
  - Everything is modulo $p$.
  - The replacement cost in Lean is unknown and may be large. It is a certificate in characteristic 0 with
    symbolic $T$ (and $n$), not a mod-$p$ basis.
  - So the saving is a credible target, not a realized one.
- **Premise.** The brief asked what the project needs: a cheaper route through 25's divergent ends under X313's P5
  inputs. The lemma uses only P5 rows and local inputs that 25 already proves (H, I, J §2, Q's $3/2$ and P's
  fractional test). The P5 witness of 25 ([ClockCurveExclusion.md](../../lean-pressure/statements/ClockCurveExclusion.md#witness))
  has bounded-spin ends ($\tau=I_2-n/K$, so $Y=0$). It lies in the kept bounded branch and does not conflict.

## What a characteristic-0 or cluster check adds, and whether two primes suffice

- **Two primes and the case analysis.** Each prime's analysis is complete for that prime: guards, residual and
  guard tests. Together they show the unit ideal over $\overline{\mathbb F}_p$ with $T$ symbolic. They do not need to
  agree factor by factor, and they do not. At 65537 $f_{30}$ has four linear factors of multiplicity 2,2,3,3, two
  quadratics, a quartic and a quartic of multiplicity 3. At 65521 it has four simple linear factors, two of
  multiplicity 2, two quadratics and two cubics of multiplicity 3. That is as expected for one degree-30 polynomial
  over $\mathbb Q$. A complex solution could
  hide only if both primes divided the denominators of all its points, which is unlikely but not excluded. So two
  primes meet the project's CLAIM standard; they do not prove anything. For 21 the missing pieces are the
  second-prime runs for the sign $-$ and for $n\ne1$, and V3's six $g$-polynomials.
- **A characteristic-0 check adds four things.**
  1. Exact evidence: a certificate over $\mathbb Q(i)$, or over $\mathbb Q(i)[T]$ with guards.
  2. The real cost for Lean. Lean can only use such a certificate, and its size decides whether the saving is real.
  3. Reality of the exceptional loci, which no prime can see. Examples are the special $n$ of E1 and any special
     $(n,g)$ in 25; real $n$ and conjugation might remove them cheaply.
  4. A check that no unlucky prime was used.

  Cheap first step: reconstruct $f_{30}$ and the guard factors over $\mathbb Q$ from 3–4 more primes (each prime costs
  about 1.5 min plus about 6 min of guard tests).
- **Cluster.** 25 for all $g$ needs `elimp.py 25a 6 QCMNAB ±` with $T$ symbolic (over 580 s on the workstation),
  then the residual with $\mu=n^4$ symbolic, as in [review/code/resms_mu.py](review/code/resms_mu.py), then
  guard tests with $n$ symbolic. Complex $g$ needs $t_0'$ as a second parameter; Riccati and $Q_0$ at the two ends
  tie it to $B_{11}$, so it may be cheaper to parametrize by $B_{11}$. On the workstation the symbolic-$t_0'$ and
  symbolic-$n$ runs exceed 2–2.5 GB.

## Tools and techniques

- **The two-end local projection.** Freeing the conjugate end's jets, amplitudes and $t_0'$ weakens the system, so
  inconsistency is the robust direction. This is reusable at any place whose conjugate is another place of the same
  type. It replaces "global product on a compact curve" by "reality doubles the local conditions".
- **The cheap sampler.** [review/code/two_s.py](review/code/two_s.py) with `ELIM=1` decides an order-6 all-pairs
  two-end system in about 25 s. The exact linear elimination uses constant pivots only, so no guards are needed.
  It is the right tool for dense sampling of $(n,g)$ and $(t_0,t_0')$ before a cluster run.
- **Watch $n$.** In this chart $n$ is a genuine parameter. It enters through $\mu=n^4$ after $W=nI_2$. Any lane that
  sets $n=1$ in these local systems needs an argument, not a spot check.

## Important

1. **$n=1$ is not without loss of generality.** The local system has no scaling in $n$ (V1). The lane's
   "dim 1 (the scaling $n$)" is wrong. In 25, order 5 is genuinely consistent at special $n$ (E1). Any use of Lemma
   E2 must quantify over $n$. For 21 I closed this mod 65537 except six guard polynomials in $g$. For 25 only samples exist.
2. **The 25 replacement is not established.** It holds at the sampled $(n,g)$ and four complex pairs, mod $p$. The
   K–Q savings should not be booked until open question 1 is settled, and the char-0 certificate size is known.
3. **Nothing in the graph is wrong.** M297 touches no accepted fact.

## Next steps

1. **Cluster lane (priority).** 25 for all $(n,g)$ at order 6, at two primes. Use `elimp.py 25a 6 QCMNAB ±` with
   $T$ symbolic, the residual with $\mu$ symbolic, then guard tests with $n$ symbolic and $t_0'=\pm t_0$. A separate
   pass covers complex $g$, with $t_0'$ symbolic or parametrized by $B_{11}$. Before the cluster, sample 50 random
   $(t_0,t_0',n)$ with `two_s.py ELIM=1` on the workstation (about 25 min).
2. **21 closure (workstation, under 1 h).** The six remaining guard polynomials at symbolic $n$: use a prime where they
   split, or rational reconstruction over 3–4 primes. Also the sign $-$ and $n$ symbolic at 65521.
3. **Char-0 certificate design** (one Opus lane). For 21, find a pivot order with small rational growth. X151's
   $z$-chart and my $s=1/k$ chart give different coefficient growth from the lane's $t$. Report the certificate size
   before anyone promises a Lean saving.
4. **The short form.** Find which few coefficients of $M_m,N_m$ at the two ends give the contradiction in 21 at
   order 4. That is the readable proof, and probably the cheapest Lean object.
