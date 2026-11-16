# X31 vacuum sublane: complementary chart and one singular-slice rigidity theorem

Evidence: exact rational polynomial identities and a written proof. These are statements about X28's finite formal near-axis hierarchy, not convergent magnetic fields. All computations are local and use no network. Python was run only via `swarm/sw run X31`.

## V1. Complementary seven-dimensional chart

Use M23's normalization `eta=g=B0=1`, `nu!=0`, and let

```
P=kappa'/kappa-nu*sigma, T=tau+nu/kappa^2,
kappa''=2P kappa'-(P^2-P'+nu^2)kappa+nu^2/kappa^3-2nu T/kappa.  (K)
```

On any real interval with `kappa>0` and `P!=0`, the vacuum third-order equations `Q2=C3=Q3=0` are equivalent to an explicit rational seven-dimensional flow on

```
(kappa,kappa',P,P',T,T',T'')
```

whose orbit stays in one algebraic hypersurface. The equations are obtained by solving

```
P''=-(3/8) [Q2-(8/3)P P'']/P,
T'''=-Cb/S,  S=-(P^2+T^2)/P,
```

where `C3=S*T'''+Cb` after substituting the first equation and its differential consequences. The reduced `Q3` has `T''''` coefficient `2*sigma*S`; therefore

```
Q3-2*sigma*(C3)'=Xa*T'''+Xb,
Xi_hat=S*Xb-Xa*Cb.
```

The constraint is `Xi_hat=0`. The saved polynomial contains 1604 terms.

Proof: `vacuum_other_chart.py` builds this reduction afresh from M23's unreduced `Engine2`; it checks `Q2=0`, the exact displayed separant, cancellation of the fourth derivative, linearity in `T'''`, and that `Xi_hat` has T-order at most two. Since `S!=0` for real P!=0, each elimination is reversible, exactly as in the proof of M23's Theorem 3. Thus M23's T!=0 chart and this P!=0 chart cover every nonzero real quadrupole. The remaining locus is P=T=0; vanishing at an isolated point must not be confused with vanishing identically.

Files: `vacuum_other_chart.py`, `runs/vacuum_other_chart.txt`, `runs/vacuum_other_chart_polys.txt`. This supplies the chart whose existence was stated, but not constructed, in M23's Remark 3(b). It does not classify the invariant set of either flow.

## V2. Rigidity at a normalized stellarator-symmetric zero-quadrupole point

**Theorem.** Consider a real formal Taylor solution in arclength s of the vacuum third-order hierarchy with `eta=g=B0=nu=1`, `kappa(0)=1`, stellarator parity

```
kappa(-s)=kappa(s), P(-s)=-P(s), T(-s)=T(s),
```

and `T(0)=0`. Prescribe `b2=u^2/2`, and take the even-strength third-order gauge `c21=c03=0`; leave `c30,c12,j2` free. Then

```
kappa=1, P=T=0, sigma=0, tau=-1,
j2=-1/4, 3*c30+c12=3/2
```

as formal Taylor series. Hence any real-analytic axis germ with these data which satisfies vacuum third order is a circular helix. Such an analytic germ cannot be part of a closed analytic axis. For merely smooth data, the conclusion here is that every Taylor coefficient agrees with that helix; no unique-continuation claim for smooth flat perturbations is made.

### Proof: finite elimination

Parity gives kappa'(0)=P(0)=T'(0)=0. At this point Q2 is

```
Q2(0)=(2/3)P'(0)*(4P'(0)+1).
```

There are two branches, P'(0)=-1/4 and P'(0)=0. Put `t=T''(0)`. Differentiate the exact differential polynomials with their derivation (K), then impose parity and the initial data. Derivative superscripts below denote arclength derivatives at zero, with no factorial normalization.

On the -1/4 branch the equations

```
Q2^(2), C3, Q3, Q2^(4), C3^(2), Q3^(2),
Q2^(6), C3^(4), Q2^(8), C3^(6)
```

successively solve for P3, (c30,j2), P5, T4, c12, P7, T6, P9, T8. All pivots are nonzero rational constants except the c12 pivot `-(80t+41)/5`. If `t=-41/80`, the remaining equation before dividing by that pivot is the nonzero constant `152962999/5760000`, so that exceptional case is impossible. The first solved coefficients include

```
P3=4t^2-t/2+1/3,
j2=t/8-7/6,
c12=(135936t^3-62400t^2-7662t+107243)/(576(80t+41)).
```

The remaining equations Q3^(4)=Q3^(6)=0 have numerators

```
f=-1698693120t^7+4589125632t^6+50641311744t^5
  +51821864064t^4-19043247648t^3+10469484048t^2
  -21631066893t+2190201383,
g=-1512091680768t^8-403182767407104t^7+218514283794432t^6
  +335482279013376t^5-13029063848064t^4+126795049433280t^3
  -150347337218976t^2+11700892145951t+6109089237751.
```

Their gcd is 1 over Q; `runs/vacuum_zero_cross_bezout.json` supplies the exact Bezout multipliers. Thus this branch is impossible, even over C.

On the P'(0)=0 branch, the same triangular elimination has c12 pivot `-8t`; all other pivots are nonzero constants. For t!=0, the remaining two equations are nonzero scalar multiples of t^2 times

```
f0=55296t^4-43776t^3+24288t^2+772t-16667,
g0=274268160t^6+176848896t^5+245015552t^4
   +31945728t^3-18455604t^2-210129t+629661.
```

Again gcd(f0,g0)=1 over Q, with exact Bezout multipliers in `runs/vacuum_zero_flat_bezout.json`. Consequently t=0. At t=0 the undivided equations give P3=0, j2=-1/4, and 3c30+c12=3/2; c12 is still arbitrary. This step does not use a formula obtained by division by t.

All used polynomial equations and complete rational substitution formulas are saved in `runs/vacuum_zero_{cross,flat}_{equations,elimination}.json`. `vacuum_zero_audit.py` separately verifies the substitutions, both Bezout identities, the excluded pivot value, and the undivided t=0 branch. The differential polynomials are generated, rather than fitted, by `vacuum_zero_eliminate.py` from M23's exact recurrence.

### Proof: no higher-contact formal departure

It remains to show that P'(0)=T''(0)=P'''(0)=0 cannot hide a departure at a higher Taylor order. Linearize Q2 and C3 at the helix just identified, keeping c12 arbitrary and setting `h=kappa-1`. Their linear terms are exactly

```
Q2_lin=(2/3)P'-(4/3)T,
C3_lin=(5/4-4c12)h-(1/3)P'+(1/12)P'''+(25/6)T-(5/12)T''.
```

Also (K) has linear part `h''+4h=P'-2T`. The nonlinear remainders are analytic differential polynomials in h,kappa',P,T, with rational analytic coefficients in kappa near 1. In Q2 and C3, respectively, the total derivative weight of any monomial in P,T is at most 2 and 4. These support bounds and every displayed linear coefficient are checked exactly in `vacuum_zero_linear.py`.

Suppose P,T are not both zero as formal series. Parity and the already established coefficients imply `ord P>=5`, `ord T>=4`. Put `r=min(ord P-1,ord T)>=4`. From (K), with h(0)=h'(0)=0, one has `ord h>=r+2`. In Q2, every nonlinear term has order strictly greater than r. Its first nonzero-order equation therefore forces

```
ord P=r+1, ord T=r, P'=2T+O(s^(r+1)).
```

In C3 the nonlinear terms have order at least `2r-4>r-2`; terms with h or kappa' have still higher order. The only possible coefficient at degree r-2 is

```
(1/12)P'''-(5/12)T''=-(1/4)T''+O(s^(r-1)),
```

which is nonzero because r>=4 and T has a nonzero leading coefficient. This contradiction proves P=T=0 as formal series. Equation (K), with kappa(0)=1 and kappa'(0)=0, then has the unique formal solution kappa=1. The definitions recover sigma=0 and tau=-1. Analyticity promotes equality of formal Taylor series to equality of germs; analytic continuation along a connected analytic axis then gives a helix, which is not closed. QED.

### Scope and open points

The numerical values kappa(0)=nu=1 and b2=u^2/2 are genuine restrictions, not freely disposable gauges after eta=1. This theorem is not a classification of every quadrupole-zero crossing, every stellarator-symmetric axis, or every vacuum third-order solution. It is an exact exclusion of a previously uncovered singular slice and a formal-rigidity statement on its surviving branch.

Reproduction, all short:

```
swarm/sw run X31 swarm/X31/vacuum_other_chart.py
swarm/sw run X31 swarm/X31/vacuum_zero_eliminate.py 8 cross
swarm/sw run X31 swarm/X31/vacuum_zero_eliminate.py 8 flat
swarm/sw run X31 swarm/X31/vacuum_zero_audit.py
swarm/sw run X31 swarm/X31/vacuum_zero_linear.py
```

Exploratory precursor files `vacuum_singular_probe.py`, `vacuum_zero_crossing.py` are superseded by these exact certificates. No global closed-axis vacuum decision was obtained. General variable-quadrupole solutions and other singular crossing data remain open.
