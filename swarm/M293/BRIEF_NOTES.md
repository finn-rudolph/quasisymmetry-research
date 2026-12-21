# M293 brief notes

## Closest earlier work

- **X158** (`ad58b373`, `40380b5f`): Theorem A and Lemma L give the conic for cubic-first transport at $j_2=0$.
  Files: [places.md](../X158/places.md), [algebraicity.md](../X158/algebraicity.md).
- **X151** Theorem J: the local and compact-curve argument (J1)–(J4) on which L §4 rests. Its formulas already carry
  $H$, and they force $H=0$ on the particular branch. Files: [spin.md](../X151/spin.md), [level5.md](../X151/level5.md).
- **M278** §3.5: audited L with $H$ symbolic, found the open configuration (ratio $-1$, divergent spin, third harmonic),
  and killed the sinusoid (J4) at any shear (Proposition 3). Referee: verdicts 12 and 13, and open question 1.

## What is new

Lemma L and Theorem A with $j_2\ne0$. At $j_2=0$ the third harmonic at ratio $-1$ was impossible ($N_1=0$). With shear
it is required.

## First test

[brief/half_shear.py](brief/half_shear.py) → [brief/half_shear.txt](brief/half_shear.txt), 2.5 s on cores 18–19.

**What it does.** It reruns X151's 3/2-exponent test (`spin_half.py`) with two changes:
- $H$ comes from $C_1$, with $P$ free;
- the third-harmonic term of $N$ is added. It is exact, since $D\log u^s=-3Jn$.

**Control.** At $P=5/6$ ($H=0$) the script reproduces X151's $144W-59=432W+623=0$.

**Result.** With shear there is exactly one local solution at order $5/2$:
$(g,P,W,H)=(-\tfrac14,-\tfrac5{14},-\tfrac{59}{56},\tfrac{25}{112})$.

**What it shows.** Step 1 of M278's list does not transfer as it stands. The difficulty is now one explicit profile
point plus the integer-exponent branch, not an unlocated gap.

**Caveats.**
- One engine only.
- The pair coefficient $-2\delta_{3/2}$ is my derivation from the chart. The lane should check it.

## Likely failure point

**At the profile point.** Higher orders (3, 7/2) bring in $A'$, $C_{42}$ and the first harmonic. I expect them to decide
this point, but that has not been computed.

**On the integer branch.** Steps 2 and 3, and (J1)–(J4), use comparisons between the profile table and the bounded-pole
data. With $H$ free each comparison becomes one equation in $H$ instead of a contradiction (shifts $-H/5$, $H/3$). Whether
the bounded poles fix $H$ independently decides these steps:
- X151's (P1) gives $H=-d/2$ at $r=-1$;
- but with a third harmonic, $N$ at a bounded $r=-1$ pole has a pole of order $e=3$, which changes that order-one $N$
  equation.

Theorem A with shear is probably routine: X153 keeps $j_2$. It still has to be rerun.

## Recommendation

**Launch.** It removes the only open hypothesis of M278's strict Theorem 1 apart from M294. The first test
gives the lane a concrete first target and shows the transfer is not a formality.

**How it serves the round's aim.** This is a jet-classification question, which the user chose. It does not change the
pressure theorem or `QS.Rigidity`: fields are rigid (`9bf982ee`).

**Changes against the problem as given.**
- (K$_{\rm closed}$) is stated as a sufficient target, because Theorem 1 concerns closed axes. Periodicity may then
  be used.
- The unaudited items of M278's table are added to the three named steps:
  - Theorem A;
  - L (2), the ordinary-pole profile table;
  - L §4 at ratios $-2/3$ and $-7/16$;
  - L §5.
