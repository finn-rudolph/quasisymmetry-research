STATUS 15:44 | now: DONE, result.md written | since last: all four items of definite.md ACCEPTED (P5 at C⁵; P6, circle, local rotation, continuation on A≠0 at C⁶); witness remark CLAIM | next: none (end)

# M184 notes

Task: review the C⁵/C⁶ definite-core proposal in swarm/X165/review/definite.md (referee CLAIM).
Accepted baseline (X165 REVIEW): P5 at C⁸, P6 + local rotation at C⁹, continuation on A≠0 at C⁹.

## Plan
1. §1 (regain a derivative via the three-form solve): check K/A ∈ C^{r-1}, K,A ∈ C^{r-1}, Ψ ∈ C^r, then disk C^{r-3}.
2. §2 (E_j expansion bookkeeping): check each rule, each step, especially the pulled-back density and
   final input to disk_regularity §6.
3. §3 (trace estimate at C⁶): Dc ∈ C⁵, ΔG ∈ C³, rows (4)–(7) and the start of rotation §2 at degree 4.
4. Continuation on A≠0 at C⁶.

## Done (15:45)
- §1 (three-form solve with dF_t): rederived. Combination of two ACCEPTED rows (fields §2 at r≥3, fields §4 incl. its
  converse). Gives K,A ∈ C^{r-1}, Ψ ∈ C^r for r ≥ 3 definite. Disk count of disk_regularity §3 shifts to C^{r-3}.
- §2 (E_j bookkeeping): rules 1–2 rederived; each step checked; inputs of disk_regularity §6 at m = r-1 obtained.
  The "stronger derivative assertion" Dz ∈ E_{m-1} is genuinely needed for det Dv ∈ E_{m-1}, hence j ∈ E_{m-1}.
- §3 (trace estimate at C⁶): Dc ∈ C^{5,α} via div/curl of a_3 = Dc/6 (GT 6.17); ΔG ∈ C³ via
  ΔD²H = D² tr M² + D𝓛H + 𝓛DH; (5),(6),(7) coefficient classes C⁴, C³, C²; five-jet argument OK.
  Start: X154 circle through m=4 needs K ∈ C⁵ (degree-m step reads ∂_φ of degree-m coefficients); Z ∈ C⁵ with
  zero 4-jet gives (3) at d=4, θ=1/2.
- Continuation on A≠0 at C⁶: S6 local Cauchy needs ≤3 derivatives of U, Δ²s; resonant interval ≤5 of B.
- checks/identities.py (27 identities; general operator identities + ABC and Solov'ev equilibria): all OK.
- checks/kernel.py: frozen system (10)-(11) rank 60 generically, 59 at β=0.


## End (15:44)
- result.md: verdicts per item, derivative ledgers, survival table (§6), witness-formulation remark (§5, CLAIM).
- Imprecise citation in definite.md §3 ("time lemma induction" at C^{5,α}) replaced by direct div/curl formulas
  for c and Dc plus GT Thm 6.17. No error found.
- No runs pending, no cluster requests.
