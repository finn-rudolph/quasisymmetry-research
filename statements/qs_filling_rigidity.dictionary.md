Last updated 2026-12-19 by the brief writer of M275 (Claude Opus 5.5)

# Dictionary for `qs_filling_rigidity.md`

**Graph fact and source of truth.** The statement is `QS.Rigidity`, frozen on 19 Dec 2026 in
[`lean-pressure/statements/Rigidity.md`](../lean-pressure/statements/Rigidity.md) (sha256
`9bddc02c98ecad894b38c34d84253c9d3dee49a0868ad1954ad55adfc44411f7`, last change `36918bf`), which stays the source of
truth. Its mathematics is the accepted extension [fc0f10e6](../knowledge/graph/fc0f10e6.md) of
[9bf982ee](../knowledge/graph/9bf982ee.md); see "Relation to what was proved" in `Rigidity.md`. Its faithfulness to
the user's paper was reviewed in [`swarm/M274/REVIEW.md`](../swarm/M274/REVIEW.md) (FAITHFUL).

**Form chosen.** A verbatim copy of the mathematics of `Rigidity.md`, written for an independent lane:
- removed: the "Source of truth" paragraph, every link and graph ID, the sentence "Conclusions 1 and 2 are the
  conclusion of the source", the paper's names $R=-c_\theta$, $O=c_\phi$ (kept $I=b_\theta$, $G=b_\phi$);
- "Conventions fixed" dropped: each convention is already part of the definitions. Its one derived remark (the
  label's values form an interval $(0,c)$) moved to the end of "Quasisymmetric fillings". (It is a consequence:
  $V$ is connected, $s>0$ has infimum $0$, and a maximum would be a critical point.)
- "Relation to what was proved" dropped, except its two mathematical remarks on surfaces of constant strength, kept as
  "Remarks";
- "Witness" renamed "Example", its last two sentences shortened (the content is unchanged);
- one sentence of motivation added; prose reflowed in two paragraphs.

The diff against `Rigidity.md` with links stripped shows exactly these changes:

```bash
diff <(sed 's/\[\([^]]*\)\]([^)]*)/\1/g' lean-pressure/statements/Rigidity.md) \
     <(sed 's/\[\([^]]*\)\]([^)]*)/\1/g' statements/qs_filling_rigidity.md)
```

**Conventions.** Identical to `Rigidity.md` (same symbols $U,\Gamma,B,p,s,V,S_t,D_t,X,b_i,c_i,Q_v,T_v,W_f,Z_{f,d}$).
"Quasisymmetric torus" in the M275 brief's test section means quasisymmetric with nonconstant $b$; the graph calls
this "angular QS". "Helicity" there is $(M,N)$ in the marking "first angle a positively linking meridian, second a
zero-linking longitude", the graph's usual marking.

**Checks.** This is a theorem about fillings, not a finite-stage statement, so there are no jets to compare with an
engine. Checked:
- the diff above;
- the example by hand: with $\phi$ the azimuth as second angle and a poloidal angle $\theta$ along the meridian
  level curve with $(R_\theta,z_\theta)=cR(-s_z,s_R)$, one gets $b_\theta=0$, $b_\phi=1$, $c_\theta=c$, $c_\phi=0$,
  all constant, and $|B|=1/R$ a nonconstant function of $\theta$ alone: helicity $(1,0)$.

**Known results in the M275 brief, by item** (all statuses from the graph on 19 Dec 2026):
1. [99f4cd15](../knowledge/graph/99f4cd15.md) (X141 REVIEW verdict 5 and l. 101 for the failed transverse symmetry).
2. [a808ac75](../knowledge/graph/a808ac75.md), analytic: [2c218e3f](../knowledge/graph/2c218e3f.md).
3. [d4dd018b](../knowledge/graph/d4dd018b.md), analytic: [7a6b145b](../knowledge/graph/7a6b145b.md). Open items:
   [6b43c62c], [2baabc0b], [f0b0d07a], [43164507].
4. [5a842a33](../knowledge/graph/5a842a33.md), [ea11d2b1](../knowledge/graph/ea11d2b1.md) (last QA leaf, one-pair
   branch), X167 REVIEW verdicts 4 and 7; "no smooth example nonsymmetric on the shell itself": [366eb6f1] open.
5. [da88e81d](../knowledge/graph/da88e81d.md) (M180 item 1 A and its scope note), second half: M180 item 2 A′.
6. [ff4c5d30](../knowledge/graph/ff4c5d30.md).
7. [20072a76](../knowledge/graph/20072a76.md); exact check of one member in `swarm/M275/brief/local_facts.py`.
8. [93d5fe31](../knowledge/graph/93d5fe31.md) (X4 Lemma E as in `reports/quasisymmetry.tex`), exact check in
   `swarm/M275/brief/local_facts.py`; the rank-two remark is [ce977e39](../knowledge/graph/ce977e39.md); the open
   local question is [b4e9106f] (Q5).
9. [3ce08a68](../knowledge/graph/3ce08a68.md) (ACCEPTED: Ric(B,B)=0); [3533ee53](../knowledge/graph/3533ee53.md)
   (accepted in outline: scalar curvature 0, shear, pressure).
10. [e9ddaa30](../knowledge/graph/e9ddaa30.md). Order counting: "Level L is physical order L-1"
    ([b29712d1](../knowledge/graph/b29712d1.md)); third order = level 4 = P4.
11. [3a5e47e5](../knowledge/graph/3a5e47e5.md), [4211353a](../knowledge/graph/4211353a.md),
    [b99627ae](../knowledge/graph/b99627ae.md) (open); fourth order = level 5 = P5, the necessary rows of b29712d1.
Side question: `OPEN_QUESTIONS.md` Question 4 and its example, unchanged in substance.
