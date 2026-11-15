# X4 notes

Status: active, round 2. Explicit MHS base found (proved, force_balance.md Lemma E); preparing exact tangent tests.
Read the protocol, search instructions, mission, all four M14 background documents,
the M8/M9/M14 referee sections, and M14's family generator. No previous X4 work exists.

## Scope and decisions
- Only write in `swarm/X4/`; Python only through `swarm/sw run X4`; no network or packages.
- Task 1 first: exact force balance for the fixed M14 strong-QS pair, including the most general amplitude.
- The intended MHS setting has pressure constant on the common u/n surfaces. I will distinguish this
  hypothesis from an arbitrary pressure with u(p) nonzero, rather than silently infer it.
- No heavy run is currently active. No numerical statement has been promoted to a lemma.

## Round 1 derivation (in progress, not yet a lemma)
Let q=g/h, c=G/h, j=-b/h, psi=z+int F ds-int q dt. In coordinates (s,t,psi),
u=d_s, n=d_t and n-flat=dt+c(t) ds+q(t) dpsi. Every nonzero amplitude respecting
div B=0 and u(|B|)=0 is beta=Phi(psi)/j(t).
The force one-form is

    (J x B)-flat = beta (beta c)_t ds + beta ((beta q)_t-beta_psi) dpsi.

For p=p(psi), its ds component forces G=k b, k constant. Define H=1/j^2 and
R=(q/j)'/j. The remaining condition is p'=Phi^2 R-Phi Phi' H. If H varies,
Phi'/Phi=lambda constant and R=lambda H+mu, p'=mu Phi^2. Next: combine with
the three Riccati-family flatness ODEs; handle degenerate branches explicitly.

## Next steps
1. Complete classification of twisted G=k b branch (strong evidence it forces b,G constant).
2. Build exact Cartesian jets of Lemma E at r=1,phi=z=0, A=alpha=k=1, ell=-3/4.
3. Compute M14 F1 tangent kernel at THIS equilibrium point; augment by general amplitude variation,
   div B=0, u(beta)=0, curl(force)=0 and u(force)=0. This permits varying profiles, not only C=const,D=0.

## Round 2 notable result (proved)
`force_balance.md` Lemma E: B=A e_phi+A alpha r(phi+k log r+ell)e_z,
p=A^2[alpha z-log r-alpha^2 r^2(phi+k log r+ell)^2/2] is exact strong-QS MHS,
u=-curl B non-Killing, J.B=-A^2 alpha k!=0 and B(|B|^2)!=0 away from L=0.
It comes from b,G constant, h g'=alpha, F'=alpha F^2 in M14.
It is z-independent but angularly multivalued; p_z!=0 excludes compact pressure tori.
This is a BASE POINT, not FOUND. Symbolic checker: check_explicit.py.
