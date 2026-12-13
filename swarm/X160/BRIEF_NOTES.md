# X160 · Launch recommendation

**Launch as proposed.** X152's accepted [S](../X152/transcendental.md),
[T](../X152/vertical.md) and [U](../X152/signed.md) leave a sharp
dimension-three question with three explicit leading forms at generic
curvature and tilt. The earlier [particular question](../../knowledge/graph/c94dfb8a.md)
excluded homogeneous modes. X152's [cubic result](../X152/cubic.md)
requires both early pairs absent and [X159](../X159/BRIEF.md) assumes
the first absent. Here the first pair changes $Q_2$ itself. Success
would put every first-degree exception to Question 1 on this disk in
dimension two. The level-six local target makes the question testable
without choosing a method or requiring more than the requested geometry.

**Pilot, exact computations and internally checked deductions.**
[Derivation](brief/pilot.md) · [script](brief/pilot.py) · [output](brief/pilot.txt).

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_CORES=0-3 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X160 swarm/X160/brief/pilot.py
~~~

The other two level-five rows vanish to leading order on all three
forms. In U's critical family $a_*\ne0$, the first correction rules
out simultaneous quadratic transport. It also rules out the index-three
cubic for $\gamma\ge1/2$. The check keeps the common arclength
exponential and both growing signs.

**Likely obstacle.** For $0\le\gamma<1$ in that family, all six
equations agree at the largest remaining power of $k$ at relative
loss one. Two corrections are fixed but $B'(s)$ is still free there.
This checks a specific limitation of the leading comparison. Lower
powers, the other growth ranges and the two subcritical families
remain open. The pilot gives no moving germ.
