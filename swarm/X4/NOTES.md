# X4 notes

Status: active, round 1. Read the protocol, search instructions, mission, all four M14 background documents,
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
1. Derive and symbolically verify the compatibility of G=k b with M14's ODEs and force balance.
2. If a regular non-Killing, twisted MHS member exists, build its exact jets and impose full MHS on drift modes.
3. Otherwise write a complete obstruction proof and assess whether any remaining branch in this lane is promising.
