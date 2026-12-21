# M298 brief notes

**Closest earlier work.**
* X155 (34's proof, eight states, degree 21) and its Lean form `ZeroJoin*` (14,394 lines; 121 home
  modules, 2,603 s home build, 242 s own, [M273 companions.tsv](../M273/companions.tsv)).
* X312 [characteristic.md](../X312/characteristic.md): replaces the coefficient check, keeps the eight
  states. X312 [poloidal.md](../X312/poloidal.md): arbitrary zero sets of $A$ in full fillings.
* X186 rotation.md and M280 E1b: the six-row estimate on a known side at nonzero pairing.
* M280 B4.4: the table of what the six rows need, and the unchecked two-point idea (§6).
* M287 (running): Proposition A at nonzero pairing, written as `ZeroJoinHigh` tests.

**What is new.** Asking the six-row known-side estimate to work at zero pairing, uniformly in $nA$
and as $A'\to0$. Nobody has tried it.

**Where 34 and X186's continuation sit on the path to `QS.Rigidity`** (checked against
[plan.md](../../rounds/R25/rigidity_formalization/plan.md), [M280 split](../M280/split.md) and B4.4):
* 34 is **already formalized**. `QS.Rigidity` reads it only through frozen 41, imported from the
  cache. A new proof of 34 alone saves at most 2.6k s elapsed (about 240 s own) and replaces up to
  7,208 lines (`ZeroJoinHigh*`, 125 s own). R25's aim does not count lines, so for 34 the gain is
  conceptual only.
* B4.5 (flat frontier) never meets zero pairing: $A_0\ne0$ there (J1 item 3).
* Zero pairing enters the **new** code only in B4.4b (M181 Theorem 1, 1,500–3,000 lines that adapt
  34). B4.4c (nonzero pairing, Proposition A) has 3,000–6,000 new lines.
* So the lane simplifies something that is actually going to be formalized only if its estimate
  covers B4.4b. It pays off substantially only if it also covers B4.4c. The brief asks for both.

**First test.** Not run: there was no room for a computation in the 15-minute budget. What I
checked by reading:
* X186's rows invert $A$ ([rows.py](../X186/review/rows.py) l. 71: $Xh=r_h/A$). So the six-row
  estimate as written is singular at zero pairing.
* At $A_0=0$, shear reduces to $A'(0)I_1$. So the six-row route already has what it needs at simple
  zeros of $A$ (matching X155's pilot), and loses it exactly at multiple and flat zeros: the regime
  X312 names.
* At $A=0$, $P=T$ on coefficients and $Ph=0$ transports $|h_n|$ unchanged for any $nA$. $T(H/J)$
  has zero mean on the closed meridian, so $\mathcal G$ has zeros. That makes M280's two-point
  elimination of $h$ plausible.

The decisive cheap test for the lane is to re-derive R.1–R.6 with $w,r$ in place of $Xh,Xs$, with
$A$ never inverted, and see whether the explicit inverse and $L=JI'(h+\mathcal GW)$ have limits as
$A\to0$. That is a few minutes of sympy on `rows.py`.

**Likely failure point.** Without shear, $h$ is a free transported defect on leaves whose lines are
nearly closed. The six rows see it only through $h+\mathcal GW$. Wherever $\mathcal G$ and $W$
conspire, or at zeros of $\beta$ (34's meridians need not be convex), the estimate may need $w,r$
again. That would be the eight states by another name. At B4.4c's order $j=1$, $J$ can vanish
at points (M280).

**Recommendation.** Launch, retargeted. As posed ("34 and X186"), the formalization payoff is small:
* 34 is built and cheap;
* X186's own continuation (B4.5) has no zero pairing.

The brief therefore:
1. targets the one-sided 34, which is the form 41 consumes;
2. makes B4.4b the formalization consumer;
3. asks whether the same argument removes Proposition A from B4.4c. That is where R25's new lines are;
4. asks for a witness if the estimate fails, so that a failure still decides whether B4.4b should
   adapt 34's Lean route.

Coordinate with M287: if M298 succeeds on B4.4c, M287's step list becomes a fallback.
