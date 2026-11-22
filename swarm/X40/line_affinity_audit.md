Last updated 2026-11-21 20:36 by X40

# Raw line-kernel ranks and affinity: audit of the finite-precision inference

Evidence: hand analysis, **CLAIM pending referee review**. This note distinguishes a symbolic regular-chart input from the ranks measured on the formal arc. No new computation was run here.

## 1. The finite regular chart and the rank bounds

The raw line exporter freezes k0,h0,g0,s0,a0 and (k1,h1,k2,g1,g2). Its 48 columns are all the other line coordinates through chi-degree10. Before fixing those five low coordinates there are 43 coordinates through chi-degree9 (closure_audit.md); extending to degree10 adds ten, and fixing five leaves48.

On the regular chart a*h*g*s*k*(1+a^2)!=0, the triangular L13 equations have the following finite-stage pivots, as read from M25 Proposition5 and its differentiated equations:

| nominal cutoff | a derivatives solved | h derivatives solved | g derivatives solved | k derivatives solved | remaining highest line coordinates |
|---|---|---|---|---|---|
| 9 | a2,...,a6 | h3,...,h5 | g3,...,g5 | k4,...,k6 | h6,g6,k7,h7 |
| 10 | a2,...,a7 | h3,...,h6 | g3,...,g6 | k4,...,k7 | h7,g7,k8,h8 |

The seven regular phase coordinates are (k1,h1,k2,h2,k3,g1,g2); fixing five leaves h2,k3. The source of the h pivots is CA (nominal7, h3 actual degree5), of the g,k pivots the two other level3 equations (nominal7, g3 and k4 actual degree6), and of the a pivots level1 (nominal5, a2 actual degree5). All harmonic coordinates are eliminated by unit pivots.

**Additional full-system input.** To apply this table to all stage9/10 residuals, the level5 rows must be independent of the four displayed free top coordinates after the regular elimination. This is present in the regular pointwise exporter, not a consequence of the ODE phase dimension alone. For stage9 at the lane's fixed parameter point it is the existing a-symbolic calculation `prior/t1_export.py` / `PRIOR_ART.md`, uniformly in the seven regular phase coordinates. The old numeric source trace `swarm/M25/runs/slice_seed1_L10.txt` shows the identical four-coordinate pattern through stage10, but a numeric trace by itself is not a proof for all low parameters. Any all-parameter claim should cite the corresponding top-symbol identity or a parameter-symbolic regular elimination.

Under that full regular-chart input, the lower Jacobian B has at least14 kernel directions: the four free stage9 top directions, completed by the triangular solution, and ten arbitrary degree10 additions. Therefore rank B<=48-14=34. A measured nonzero34-minor over the formal fraction field proves equality and exhausts the kernel by these fourteen directions. Likewise the four free stage10 top directions give dim ker[B;P]>=4. Combining this with dim ker B=14 gives rank(P restricted to ker B)<=10. A measured nonzero10-minor then proves equality. The second inequality is not a consequence of dimension counting on the ODE phase space alone; it uses the full-system input just stated.

## 2. Why the exhausted kernel has no low-degree support

The h6 parameter has chi-degree8, and g6,k7,h7 have chi-degree9. Holding all regular phase coordinates fixed, triangular completion changes only the same or higher chi-degrees. It cannot change chi-degrees below8: the lower-stage system has already determined every such coordinate from the frozen phase data. The ten newly introduced degree10 directions have still higher support.

Consequently, once rank B=34 exhausts the14-dimensional explicitly available subspace, **every** element of the generic kernel has delta chi of degree at least8. This is an all-orders statement conditional on the regular-chart parametrization; it does not infer exact zeros from a truncated list of zero coefficients. Its validity does not extend to every one of the48 ambient coordinate directions: h2 and k3, for instance, start at chi-degrees4 and5. The affine assertion applies on ker B after this exhaustion, not on the entire ambient slice.

The same support bound holds for bounded sections of the kernel lattice. Saturating a module in its input space can change a-adic valuations, but it cannot create a coordinate outside a linear coordinate subspace that already contains its fraction-field span.

## 3. Exact degree proof of affinity through stage10

Give each differentiated chi factor its derivative order as weight. The polynomial residuals have these homogeneous degrees and total derivative weights:

    F=grad(chi).grad(chi): degree2, weight2;
    G=B.grad F: degree3, weight4;
    H=B.grad G: degree4, weight6;
    N=grad F cross grad G: degree5, weight8;
    W=N.B: degree6, weight9;
    T=N.grad H: degree9, weight15;
    D=N.grad W: degree11, weight18.

Subtracting a constant from chi changes none of them, so its background Taylor series may be assumed to start at degree1. Suppose delta chi starts at degree8. A term in T containing r factors from delta chi has Taylor degree at least

    8r+(9-r)-15 = 7r-6.

The corresponding lower bound for D is

    8r+(11-r)-18 = 7r-7.

These bounds remain valid if some differentiated background factors vanish: removing zero summands cannot produce a lower-degree term. For every r>=2 the respective bounds are8 and7. Therefore **all quadratic and higher terms in delta chi vanish in the residual Taylor coefficients of total degree<=6**, exactly the coefficients through nominal stage10. The stage9 lower system and stage10 map restricted to this high-supported linear space are truly affine, with their full affine source, not merely tangent approximations.

Finally the map from these high line-coordinate increments to chi through degree10 is itself affine. The first changed c1 coefficient has degree7 in its one-dimensional x-series (h6); two such factors first affect chi at degree15 after the transverse linear factor. A changed high gamma coefficient likewise cannot multiply a changed high c1 coefficient to reach degree10. Thus no hidden quadratic coordinate-change term spoils the conclusion.

## 4. Scope of the audit

The support/exhaustion and degree arguments are sound once the full regular free-top parametrization is supplied. The stage9 symbolic prior export supports that input at (3,5,7), uniformly in low coordinates and a away from its guards. The stage10 four-top claim should retain its source or be backed by an explicit exact kernel construction. A successful finite-order rank calculation alone supplies lower rank bounds, not an upper bound or eventual kernel stabilization.

None of this upgrades the formal-arc experiment from its one-prime CLAIM scope, nor proves the five stage10 obstruction functions have no common zero for all parameters.
