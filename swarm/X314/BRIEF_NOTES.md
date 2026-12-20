# X314 brief notes

**Closest earlier work.** Three lanes worked on this question, and none decided it:
* X142 (R21, Astra, 4 h) studied analytic branches from $\nabla\phi$. It found the two-surface criterion, special
  linear pairs for every $n\ge2$, rigidity of two circles, and a second-order block on one subfamily. General second
  order is still open (d975806e). Files: [result](../X142/result.md), [second.md](../X142/second.md).
* M183 (R23, Fable, 4 h) treated the harmonic-morphism vacuum class (2229f7c4, with the referee's extension ce40b8f3 at
  CLAIM), the line-space reformulation for closed lines and constant pressure, and first-order rapid-spin tests.
  File: [result](../M183/result.md).
* X169 (R24, Astra persistent, 5 h) covered planar lines, thin cables, pressure near the rotating cylinder and
  force-free rapid spin, with eleven accepted pressure-pair results. File: [result](../X169/result.md).

None of the three obtained a general theorem or a candidate. Each stopped at a class or chart, with hypotheses that
analyticity of one field does not supply.

**What is new.**
1. The setting. Version (C) is the first target and (I) the second. Earlier briefs asked for both at once.
2. The bar for partial results. They must be general in one structural direction, for example lines closed near both
   tori or all vacuum fields. Chart exclusions do not count unless they are complete for their base.
3. Two observations. In vacuum either torus fixes the field up to a factor. On a QS torus every $\mathbf B$-derivative
   of $|\mathbf B|^2$ is a function of the phase.
4. The first test below.

**Setting chosen: same helicity first.** The reasons:
1. Wherever both versions were settled in one regime, common helicity was the more rigid case. Near the pressure
   cylinder, (C) forces rotation at every size, and (I) only under size bounds (6d354fd3, 0964d8c5). In the
   harmonic-morphism class the two spectra must agree (2229f7c4). Near $\nabla\phi$ helicity locks to QA, so that
   regime is (C) anyway.
2. With one helicity, both tori carry the same generator class $K=N\partial_\vartheta+M\partial_\varphi$ (5a3f3149).
   That gives one candidate object to carry from one torus to the other, as the shell proof does with its single
   $K$. Two helicities give no such object.
3. (C) is the analytic counterpart of 2.a, and the physically relevant case.
4. A counterexample is likelier in (I). That is why the brief welcomes a construction in (I) as much as one in (C).
   The fixed first target is there so that a 6-hour lane can finish one complete statement.

**First test** ([script](brief/outer_kernel.py), [log](brief/outer_kernel.txt),
[n = 3 at K = 40](brief/outer_kernel_n3_K40.txt), [boundary check](brief/boundary_loops.py)). This is float64 and
heuristic. It took about 45 min of runs on cores 4–7, at 1 GB.

*Question.* In the X142 regime, can an inner QS torus at first order exist for a generic outer curve?

*Method.*
* Outer curves: random noncircular curves of mean radius 0.22–0.34 about $(R,z)=(1,0)$, with harmonics 2–4 and aspect
  ratio 0.75–1.3.
* Kernel: least squares with up to 30 (or 40) regular solid harmonics $r^lP_l^n(z/r)$, in a generalized SVD that
  normalizes $h$ on the solid.
* Scan: for the whole one-parameter kernel (90 directions), look for closed nodal loops of $W_nh$ inside the curve.
* Detector control: a known circle is found.

*Results.*
* $n=2$, all ten curves converged. At $K=30$ two generalized singular values are $4\cdot10^{-5}$ to $10^{-2}$, against
  a third of 0.12–0.16, so the kernel is two-dimensional, as X142 states. No direction gives an interior loop.
* $n=3$, convergence is slower: $6\cdot10^{-5}$ to $3\cdot10^{-2}$ at $K=40$. No interior loop appears in nine curves.
  In curve 4, two directions show loops 0.01–0.02 across, about 0.03 from the outer curve. There $W$ on the outer
  curve is still 25–33% of its interior rms, so the kernel has not converged. The loops vanish when the outer 15% is
  excluded, so they are artifacts.
* A loop much smaller than 0.01 would have been missed.

*Reading.* For a generic outer curve, no inner partner exists at first order at $n=2,3$. Near $\nabla\phi$, (C) pairs
then need a special outer curve (X142 used near-resonant circles with a collapsing oval) and must still pass second
order (d975806e). This regime is therefore a poor place for a construction. It is also why a proof must use more than
the linearization, which has special kernels. The test does not decide the lane's main question, and I know of no
cheap test that does.

**Likely failure point.** Both analytic rigidity theorems (shell and accumulation) get their identities on an open set
and then continue them analytically. Two tori supply identities only on two surfaces. No route from there to an open
set is known. All three earlier lanes ended in a class or chart for that reason. The likely outcome is another class
result. The brief asks that it be a class general in one direction, and that the lane state where the reduction stops.

**Recommendation.** Launch; the user asked for this lane, and the brief is written so that a partial result is still
useful. It does not serve R25's aim (the pressure-proof simplification).

Changes against the problem as given:
* "Axisymmetry" became "a rotation commuting with $\mathbf B$", with preservation of $S_1$, $S_2$ and the filling to be
  stated separately. With constant pressure and closed lines the given tori need not be symmetric even when the field
  is.
* Version (C) comes first, for the reasons above.
* The near-$\nabla\phi$ and other chart exclusions are excluded as the main result unless complete for their base.

**For the orchestrator.**
* The workstation's `/tmp` is a tmpfs, and the Claude quota on it was full during this brief, which blocked shell
  commands for a while. The coordinator's scratchpad holds three `ORCH-X261-*.tar` files of about 690 MB together. I
  did not touch them.
* Nothing committed.
