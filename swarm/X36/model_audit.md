# Independent audit of the pressure line model

This note audits `line_model.py` against the accepted X32 finite-stage
model and M24's pressure normalization. No computational check is claimed
until its output is recorded in `runs/`.

## 1. Polynomial line constraints

Put `F=B.B`, `N=C(p) B+grad p cross B`, `u=N/F`,
`kappa=(C'-D)/C`, and take `a'/a=kappa`, `a(0)=1`.
For `v=u/a`, direct differentiation gives

    2 C F^2 a (S_v)_ij
      = C{F(partial_i N_j+partial_j N_i)
           -N_j partial_i F-N_i partial_j F}
        -F(C'-D){N_j partial_i p+N_i partial_j p}.             (1)

This is exactly `strain_numerator()`. At the base point `F=1`,
`C=c!=0` and `a=1`; thus its multiplier is an invertible formal
series. Its vanishing coefficients through any fixed degree are
equivalent, by triangular elimination, to the vanishing coefficients
of the normalized strain through that degree. This uses no variable
localization beyond the already fixed nonzero scalar `c`.

Stellarator parity makes all entries of `S_v` zero on the line except
`xy,xz` and their transposes. Retaining both components therefore
imposes precisely zero normalized strain along the line to the visible
order. The code does not rely on a truncated version of `S_v B=0`
to delete the second component.

## 2. Truncation

At stage `L`, the original unknowns have `p` degree at most `L`,
`B,C(p)` degree at most `L-1`, and `D(p)` degree at most `L-2`.
Formula (1) through spatial degree `L-2` needs `N` through degree
`L-1`, `F` through degree `L-1`, and `C'-D` through degree `L-2`.
`raw(L)` constructs these orders, including the otherwise symbol-free
profile coefficient `C_(L-1)` and `D_(L-2)`. In particular the model
does not reuse X32's residual-only `N`, which is one degree shorter.
All products prior to differentiation are retained to degree `L-1`,
so no missing higher coefficient can influence the retained constraints.

`line_step(L)` performs a full symbol solve even at the last stage,
then appends the line equations and applies only constant pivots.
Using X32's final-cokernel shortcut here would omit new line equations;
the implementation correctly avoids it. Assuming X32's accepted
symbol and syzygy equivalence, the resulting model is equivalent to
the original invariant stage `L` plus the degree `0..L-2` line strain
conditions, with all higher coefficients at that stage retained.

## 3. Targets

Along the line, write a prime for `d/dx`. Since `p'(0)=1`,
`p''(0)=r`,

    v''(0)=u''(0)-2 kappa(0) u'(0)
      +[kappa(0)^2-kappa_p(0)-kappa(0) r]u(0),
    kappa(0)=(c1-d)/c,
    kappa_p(0)=(2 c2-d1)/c-(c1-d)c1/c^2.                    (2)

The coefficients `c2,d1` are ordinary power-series coefficients,
not derivatives; the factor `2 c2` is necessary and is included.
`targets()` computes (2) correctly from the complete stage-three
data. Parity makes `v_x` identically zero on the line, so its two
targets are all components of `v|_line''`.

For an actual equilibrium whose line strain vanishes, M24 Proposition
2P gives `v|_line''=0` iff `S_v=O(rho^2)` iff the quadratic part of
the witness at each line point vanishes. For finite jets, using the
two explicit targets is the primary algebraic statement; equivalence
with the entire quadratic witness requires the corresponding low
identities `div v=0` and `S_v B=0`, which hold at the required orders
once the original equations are prolonged sufficiently. All proposed
base-case applications concern stages at least six, where those
identities are available.

## 4. Export detail and scope

The Rabinowitsch equations test nonvanishing of each target separately.
A unit ideal for both tests implies both targets vanish on every jet
over the algebraic closure of the chosen field. A nonunit ideal alone
does not supply a rational or real jet. If `--rank` is passed, `W!=0`
is an additional restriction; a result from that run must state it.

The original exporter wrote literal `-1` in the saturation equations.
This is mathematically harmless, but the lane's strict input policy
requires all modular coefficients to be reduced. It was changed to
`+(p-1)` for positive characteristic, retaining `-1` over Q.

The inherited export `stats` contain the counts immediately before
the line equations are appended. The actual `equation_count`, saved
equations and separate `line=True` log record contain the post-line
data. This does not change the equations; summaries should use the
post-line record to avoid a misleading equation count.
