STATUS 13:36 | now: protocol committed, building direct drift code | since last: start, inventory of public inputs | next: Boozer transform for wout inputs, direct code, T0–T3

# M182 · independent validation of X166's response score

Started 12:54 EST, finish by 16:54. Brief `BRIEF.md`, note `BRIEF_NOTES.md`, inbox read 12:57 (orchestrator staged
public inputs in `scratch/public/`, not in git; sha256 + pinned URLs in `scratch/public/inputs.txt`).

## Log

- 12:55 Network blocked in sandbox; orchestrator supplied 11 public files (INBOX 12:57).
- 13:12 Metadata only (no outcomes): li383 boozmn nfp3 ns49 sym; LSP §5.3 boozmn nfp3 asym; QA_asym boozmn nfp3 asym
  iota −0.13…−0.33; precise QA boozmn nfp2 (LP ancestry); wout: QH β5% nfp4 iota≈−1.1, HSX nfp4 iota≈1.03–1.10,
  NCSX nfp3, LS19 B2 A80 nfp4, three LP2021.
- 13:35 `PROTOCOL.md` written, frozen copy of metric.py at 71e6ad3 in `frozen/` (sha256 70cd50b8…).

## Derivation of the direct quantity (own, for independence)

Along a line labelled by $u$ (toroidal phase at $t=0$), $\phi=u+t/w$, $\theta=t+N\phi+\chi_0$, Jacobian of
$(t,u)\to(\theta,\phi)$ is 1 and $(t,u)\in[-\pi,\pi)\times[0,2\pi)$ covers the torus once. With
$J=\int z/B\,dt$, $T=\int dt/(Bz)$, $z=\sqrt{1-B/y}$: the line-length factor $(G+\iota I)/B\,d\phi$ cancels between
$J$ and $\tau_b$, so $\dot\psi\,e/(mv^2)=\partial_\alpha J/T$ with $\alpha=\chi_0-wu$. Volume weight $\propto B^{-2}$
in Boozer angles and isotropic pitch give the density $dt\,du\,dy/(8\pi^2\overline{v^2}Bzy^2)$. Hence
$P_b=(4\pi\overline{v^2})^{-1}\int\langle T\rangle_u dy/y^2$ and
$D_b^2=(4\pi w^2\overline{v^2})^{-1}\int\langle(\partial_uJ)^2/T\rangle_u dy/y^2$, matching response (5). The value is
invariant under scaling $B$ and independent of $G,I$, so it is the same with finite beta.
Two-term residual in Boozer coordinates (own check): $(\iota-N)(B\times\nabla\psi\cdot\nabla B)-(G+NI)B\cdot\nabla B
=-B^2(N\partial_\theta+\partial_\phi)B$, so the LP $f_C\propto B^{-1}(N\partial_\theta+\partial_\phi)B$.
