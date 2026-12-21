STATUS 05:55 | now: NL1a READY, NL1b Lean linearization | since last: all weights, 3 raw contracts, every M279 factor, free solve Lean | next: verify general degree bounds and deliver proof plan
# X324 · 21 Dec
Started at 05:37 EST. Work limit 10:37 EST. All files here are lane-local. No inbox at entry.
Use the actual 19 recursion and existing K¹⁰ expansion with η = −b. Full-speed L thus uses +4Aω times q[10] of C₅₃. Keep both wave branches. For the proof compare raw expressions before and after the r₃ deletion, with the r₄ pole still present. No edits to lean-pressure.

## 05:42 · NL1a READY
[NL1a.md](NL1a.md) gives D3/D4, 19π, 23F/H, 29′ and handoff. Recommend P5 at the interface, an internal proof before P5, and [ConicFifthValues.lean](ConicFifthValues.lean) for the explicit statement data in Defs (placement decision). Its three definitions elaborated locally. Coefficients and M279 comparisons exact, internally checked. No inbox yet.

[emit_values.py](emit_values.py) reads the supplied orthonormal version of 19. [chain_check.py](chain_check.py) derives pivots with both poles still present. No preceding zero-pole modification is needed at all. The negative Q₄ slots give 3ω²F = Q₄[-1] − (A/2)Q₄[-2] directly. Thus rawD, Hreg and L83 are 30D, 9H and 360L modulo F with 5,7,18-term differences after division, for arbitrary V. Half type has exact factors 1,10,5,1440. Replay commands and files in NL1a. No unfinished runs.

Next do NL1b. Need exact comparison of weights and factor provenance in both charts, all generic tests and rational points, a Lean lemma plan with sizes and proof experiments. Time left about 4 h 54 min.

## 05:55 · proof route
No inbox. [FifthFree.lean](FifthFree.lean) elaborates the pre-to-post rule for every m ≥ 2 directly from 19 on RegularOn. The first step is the only one needing calculus of the arbitrary free function. See [free_lean.txt](free_lean.txt).

Exact internal checks, each program has a same-name .txt log. [adjoint.py](adjoint.py) transposes orthonormal increments and matches all 42,79,74 weights in X313's chart, [weights.txt](weights.txt) is in Lean's E,G,J,C order. [direct_check.py](direct_check.py) compares literal pre/post recursion, two arbitrary free solves, generated values, all generic constants and 24 specializations. [factors.py](factors.py) reconstructs every M279 integer product, aliases and slot coefficients in both pivoted tables, [L](factors_L.txt), [B](factors_B.txt). [raw_contract.py](raw_contract.py) derives all raw results from the literal lower products alone, including all upper inputs. In particular removing quartics in advance from the individual curl slots would require justification. They cancel in the contraction.

New route for the K¹⁰ denominator. Work with scaled disk variables u=k⁴U, v=k²V. The minimum k orders in [valuation.txt](valuation.txt) for each homogeneous coefficient of shape 4 suffice to show lower grades 3,3,4 in the three components. Through the linearized solve this leaves grade −4 for curl at degree 4, precisely K⁻¹⁰ at i=0. No tail cancellation certificate needed. Next verify this symbolically and implement actual Lean lemmas for the pre-free part where helpful. All runs done. 4h41 remaining.
