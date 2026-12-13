STATUS 00:28 | now: compactify over generic curvature | since last: read brief, Q5, X151's handoff | next: poles of the norm and exceptional velocity charts
# X153 work log
Started 00:27 EST on Dec 13. Deadline 05:27 EST. Use
`SW_MEM_GB=2 PYTHONDONTWRITEBYTECODE=1 swarm/sw run X153` from root.
No inbox at launch. Branch inspected read-only before learning the lane rule,
then only swarm commands. No computations or requests outstanding.

Goal from [BRIEF](BRIEF.md) is a uniform transcendence exclusion for fixed profiles through
level six on X28's branch. I use X151's p=P, T, x=-nu sigma, n=nu.
[Theorem A](../X151/algebraicity.md) addresses T algebraic over k.
[Handoff](../X151/projective.md) concerns k,p,T independent.
My initial approach is to take a place over generic k with G=p^2+T^2 unbounded.
A uniform exclusion would force G algebraic over k, leaving an angular equation
as in [Theorem G](../X151/cone_algebraicity.md). The reason to try valuations
before Jacobian minors is the disappearance of profiles on many principal faces.
Transverse derivatives at a generic divisor must be controlled, as Q5 warns.
