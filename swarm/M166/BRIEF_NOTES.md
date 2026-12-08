# M166 brief notes: the (T⁰) probe

- **Closest earlier work.**
  - M163 (Theorem B): $\mathcal E_0$ is in a closed set of dimension $\le12$. Its Singular run (`work/zdim.py`) did
    not finish in 2.5-5 min.
  - M163's brief writer: coordinate-pair cuts in Singular with all 8 rows and three guards, one random profile,
    150-400 s per pair, 4 of 15 pairs, $(t,u)$ timed out (`swarm/M163/brief/ft_pairs_p32003.txt`).
  - S4: exact second-order test, local dimension 1 at generic points of two $\theta$-fixed families
    (`rounds/R19/strategy/symfibre.txt`, unrefereed). Its sliced runs at the radial model with two generic linear
    hyperplanes were killed at 1-2 GB (`slice_*.txt`).
- **What is new.** $\mathcal E_0$ itself was never examined. The tests here are the first complete ones at given
  constants.
- **First test.** I cut $Z(\kappa)$ by all 15 coordinate pairs from $t,c,d,a,u,v$ ($\eta$ is integral via $R_0$)
  and ran msolve over $\mathbb F_p$ on the six numerators with one guard $z\,tcd-1$ (`swarm/M166/brief/pairs.sh`).
  - All 15 are unit at the radial model (65521 and 65519, different cut values), at free fall
    $\alpha=\beta=\gamma=0$, at a random free-fall member, and at random constants.
  - Cost per $\kappa$: 1.5-2 min, 2.0 GB peak.
  - Controls: cuts through a planted point return that point (vdim 1); Singular agrees on one pair (134 s).
  - So (i) is answered as a CLAIM: no jumped fibre at the radial model or at free fall. The cut values were random;
    no adapted elimination and no cluster were needed. Two things made it cheap: coordinate cuts (not linear ones),
    and one guard instead of three, since three guards blow $(a,u),(a,v),(u,v)$ past 2.6 GB.
- **Likely failure point.** A null search proves nothing about the uncomputed $\mathcal E_0$. A random point of a
  family only tests whether the whole family lies in $\mathcal E_0$. Counting predicts no jumped fibres for a general
  map (M163 §4 item 3), so the probe will most likely find nothing. Its value then depends on whether the lane can
  reduce $\mathcal E_0$ to an explicit locus and test it:
  - the rank-5 locus with $q\equiv0$;
  - rank $\le4$;
  - the polar strata.
  
  If it can, the result is "a counterexample could live only in $X$". If not, the outcome is "weak evidence", as S4
  predicted (Sec. 2.3 item 2: even a true (T⁰) needs an analysis at the ends, without $D$-invariance).
- **Recommendation: launch.**
  - Why:
    - it is the user's choice for today, and it informs the order of the formalization;
    - the first test makes the lane cheap at each point (minutes, not cluster hours);
    - the targeted strata (ii), (iii) are well defined and computable.
  - How it serves R19's aim: it decides whether (T)'s threefold and surface nodes are formalized at all. It is not
    part of the aim itself.
  - What the brief changed against the problem as given:
    - (i) is marked done (CLAIM), so the lane starts at (ii), (iii);
    - the problem now asks for structure (reduce $\mathcal E_0$ to a named locus), because pointwise nulls answer
      only "family $\subset\mathcal E_0$?";
    - I added a necessary condition for a component of dimension $\ge2$: $q\equiv0$ on $\ker J_P$ at rank 5, or
      rank $\le4$, or the polar locus;
    - the free-fall constants are made explicit;
    - the 8 GB floor and the strict kill criterion are dropped, per the user, with the user's caution about the
      cluster;
    - the cluster needs no floor; the lane may need it only for parametric computations of the jump locus, with
      purpose and size stated.
