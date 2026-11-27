Last updated 2026-11-27 08:39 by X47

# BPLANE

High priority. Settle piece B of ea4faafd in characteristic zero. Two one-variable polynomial identities suffice if their gcd has the same six linear factors as in the probe. Four nonguard exceptional fibres have already been excluded over Q (plane_special.txt, bexception.txt). The two remaining values are incompatible with s g1 nonzero.

From the repository root in the project environment, use a fresh output directory for this version. The shell_job driver supplies PYTHONPATH. One job, 8 cores, 24 GiB, 4 hours. No msolve or symbolic parameter weighting is involved. The two linear systems share a generator and the final exact gcd check.


    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    python swarm/X47/cluster/bplane.py ../out/X47/BPLANE --prepare --workers 8

Structural reduction and price. The first native equation solves for g1 with unit s. Monomial pivots in s with linear factors in z=k3v3 eliminate all higher unknowns except at z=1/32,1/24. The sign involution yields t=s², u=s k3v0, v=s k3v1; t is the target. The two K65 systems have rank 270 (407 columns); nominal z-fibre has a length-four boundary at t=0. The common denominator degrees at the probe prime are 473 and 460, with common nonguard roots -1/312 and 5/3. The independent projection weights and all-column Padé tail check are in the driver. Each exact identity is verified by M55 over Q before taking the gcd. PP work resumes from atomically written per-prime files with the same generator. The code stops after the first successful batch and exits 3 if reconstruction is unfinished at 600 primes. The local smoke test ran both actual modular images (bsmoke.txt).

Return the VERIFIED lines, both certificate SHA256s and content hashes, number of primes, exact gcd factorisation and residual degree. A constant residual closes the generic chart over Q. A nonconstant residual identifies an exact finite list still to check. An unfinished reconstruction measures the required height or a computational limit. Preserve both certificate JSONs outside git for checking. The script, commands and small local checks suffice to regenerate the inputs.

# HSTRICT3

High priority. Decide whether h³ vanishes in the entire strict finite h chart modulo h⁴ at 65521. The pole chart for a=(sg+16z²-2z)/h is already excluded by an exact invertible 2-by-2 block. On the finite chart row 7 gives a factored residue and solves for w away from two z values. Even at those two exact z values all four tested (s,z) fibres have h-nilpotence order 3 (hthick.txt), down from 6 in the original coordinates. One uniform NF determines whether to reconstruct this order-3 basis or resolve its jump locus.

From repository root in the project environment, 8 cores, 32 GiB, 65 minutes. Preserve the .ms and .ms.out. The driver regenerates the rational core, changes variables exactly, discards multiples of the explicit generator h⁴, writes a linted input and reads its exact modular F4 basis with Singular. No guard at z=1/24 or 1/32. The units s, z and 8z-1 suffice at this boundary.

    python swarm/X47/cluster/hfamily.py ../out/X47/HSTRICT3 --gw 16 --threads 8 --seconds 3300 --gb 27

Unknown substitutions x³,w⁴,a² at scale 1, parameter variables s,z and h unweighted. The guard has weight 16. Use g2, -l 2 and -m 300. Baseline g=1 input 504ee897f931e3e55143a16bc0d932d9bddd6d97de4963cc01776a16249346db. Selected g=16 input 776ebba164ca5b7711d4cfa415716e1eb609295ee354c1ae703d14d5abbd8812. Line calibration in hcal_exact.txt (--par s,z --guards 1,4,16 in the same mode). For g=1,4,16 respectively, CPU seconds 3.8,7.3,3.3 and largest reported matrix 232301x254285,191247x212966,35809x45639. The 16-weight line has the smallest matrix by more than an order of magnitude in area. The plane is the requested directional probe itself.

Return D1, remainder_terms, dim, size, exact input and basis hashes and resource usage. A zero normal form supplies (T1f) for the strict chart, after which the basis size decides the T2 strategy. A nonzero form rules out uniform membership at order 3 even after the blow-up, and the stored basis is input for a colon. Such a residue can be missed by fixed fibres. An unfinished run measures this formulation only.

# HANN3

Superseded. The literal remainder is h³ and its support dominates both s and z. The pure lower ideal after adjoining the guard is (h,P,guard). The direct quotient timed out twice (1200 s and 7200 s, peak 1.23 GB on the second run). The order-four simple-root lift and the adapted wall proofs using the integral P/h variable exhaust this edge. See theorem.md.

# HREG4FLAT
Hold. HREG4FLAT ended without a candidate. The exact three-generator presentation and height argument in theorem.md now give T2 without any reconstruction.

Medium-high priority. Obtain the exact p-regularity input at h-order 4 on the simple-root open. The complete modular T1 has already passed on that open. After eliminating w and the common H² coefficient, the only missing T2 is p-regularity of the order-three coefficient ideal (E,A_i) in 4 variables with a guard. The two direct Q fibre controls (z=13,17) time out, and DRL weight preserving sign quotient used more coefficients and time. The original coefficient ideal has 466 elements and 511456 coefficients at the 31-bit primes, with identical leading digest 1934e6c0 across p=65521,65519 and 24 large primes. At 24 images/744 bits only 154/1398 sampled coefficients reconstruct compatibly with both test primes. Thus the modular stage is cheap and coefficient height is the first issue.

One job, 8 cores, 48 GiB, 5 hours. Exact modular F4 uses four threads, x³,s²,a², z unweighted, inverse weight 4. The symbolic family was directly measured at both residue primes and 24 31-bit primes in this same g2, linalg 2, pair-cap 300 mode. It takes 2.4 s and at most 0.54 GB per full modular image, so a generic line price is unnecessary. The larger budget is for reconstructing and exactly verifying the characteristic-zero basis. Peak verification size has not been measured.

From repository root in the project environment:

    set -e
    folder=../out/X47/HREG4FLAT
    mkdir -p "$folder"
    python -B swarm/M107/prior/coreq107.py --out "$folder/coreq.pkl"
    python -B swarm/X47/hcflat_prepare.py "$folder/coreq.pkl" "$folder"
    python -B swarm/X47/hcflat_recon.py reconstruct "$folder/coefficients.pkl" "$folder" --primes 256 --seconds 120 --gb 8 --threads 4
    python -B swarm/X47/hcflat_recon.py inclusion "$folder/coefficients.pkl" "$folder" --seconds 4200 --gb 42
    python -B swarm/X47/hcflat_recon.py gb "$folder/coefficients.pkl" "$folder" --seconds 6000 --gb 42

The coefficient input SHA256 is 7a23946dd06a45f15b47cae06beeb2ff4048c34c3e292a4f22acb63c484efeb3. Normalize and check every leading coefficient and every coefficient at p. Both final stages independently check the p reduction against the exact modular F4 result. The inclusion stage reduces original generators by the candidate. The other stage uses system("verifyGB") with no isSB attribute to check Buchberger over Q. Both are needed for G''.

Return any candidate content hash, number of primes, max rational height, and both verification answers and resources. If reconstruction is unresolved at 256 primes or an exact verification cannot finish, retain the intermediate file and report which test remains. A positive result verifies T2 for order 4 on the simple-root chart and closes that chart. The pivot walls remain separate. Hold HANN3.

# HWALL2

Archived. The wall-32 answer is positive and paired with exact T2 in theorem.md. The archived wall-24 hash below records a misguarded generator with variable shadowing. Its nonzero class is inconclusive on the desired chart. The generator is fixed and will emit a different wall-24 input. The independent order-two pivot-open proof and the graph valuation proof now close that wall. No retry or basis copy is needed.

Original request. Test relative T1 at order two in the two adapted h charts. The exact P/h pole argument makes that ratio integral on the full bounded finite h-edge. Use the first normal rows F_i=P U_i+h V_i(h). At the 1/24 wall set r=P/h, eliminate w by P=h r using its unit w coefficient, and retain r U_i+V_i. At the 1/32 wall use the unit U_0 to eliminate r directly. Retain U_0 P+hV_0 and U_0 V_i−U_i V_0. In each chart test h² membership modulo the ideal with h³ and (c z−1) h² adjoined, with c=24 or 32. This specializes only the top h coefficient, leaving z symbolic in lower degrees. Order two at the archived inputs terminated on signal 11 on the workstation after 31 and 42 seconds, at about 2 GB. See hcwall_thin.txt and hcwall_thin2.txt. The two ordinary fixed-wall fibres have strict order four.

One job, 8 cores, 32 GiB, 2 hours. Run the two charts serially. Exact g2/linalg2 with pair cap 300. Kummer weights x³,w⁴,a²,r⁴ when present, s,z,h unweighted, inv weight four. The K70 line controls at guard weights 1/4/16 are in hcwall_cal24.txt and hcwall_cal32.txt. The 1/24 line is tied at 0.2 CPU seconds, largest matrix 2636×4263 for all three. The 1/32 line prefers default four at 0.3 CPU seconds and 8593×9708 largest matrix, compared with 0.5 and 31936×34407 for one, and 1.2 and 10150×11605 for sixteen. The first normal artifact hash is d46f951a89b0605c12ef34ad732c45bf9f109cadd686051bc83a355bfff7fc73. Inputs 600b63ca1c0c9420bd6761fc3164d7b97fd6646ebbe2252c9a44ce6397fc1f26 (1/24), 01645226c784f311e54b3fdb0f4f395246d3470514983acc37acc70096204a3e (1/32).

    set -e
    folder=../out/X47/HWALL2
    mkdir -p "$folder"
    python -B swarm/M107/prior/coreq107.py --out "$folder/coreq.pkl"
    python -B swarm/X47/hcflat_prepare.py "$folder/coreq.pkl" "$folder" --walls
    python -B swarm/X47/hcwall_thin.py "$folder/first_normal.pkl" "$folder/wall" --depth 2 --threads 8 --seconds 2800 --gb 28

Preserve both bases if obtained. Return hashes and exact T1 normal remainder status, dimension and resources on each chart. If relative T1 holds, the next T2 ideal here is just the adapted chart modulo h². A nonzero remainder identifies the remaining order-two wall obstruction, and an unsuccessful run does not decide order. Hold the full original h³-colon request.
