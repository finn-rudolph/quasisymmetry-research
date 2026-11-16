# Independent read-only review of X35 certificate machinery

Reviewer: X35 scope/source-audit helper. No solver or heavy test was run for
this review, and no reviewed implementation file was edited. The existing
smoke-test and toric-audit outputs were read. Findings were sent to the parent
and certificate helper while the implementation remained open for amendments.

## Mathematical correctness

**No mathematical error found in the guard-power conversion, generator
permutation, exact-Q identity verifier, or toric scheme equivalence.**

For nonsaturation generators f_i and saturation generator s*g-1, a verified
identity sum a_i*f_i=g^k yields

    sum (s^k*a_i)*f_i - (s*g-1)*sum_(j=0)^(k-1) (s*g)^j = 1.

The implemented sign and exponent limits are correct. Omitting s from the
membership solve is legitimate because the exporter checks that the first
variable occurs nowhere in the nonsaturation rows and has exponent exactly 1
in every nonconstant saturation monomial; its sole constant is -1. The
intermediate Singular identity is checked before lifting to the larger ring.
The final verifier nevertheless checks the full saturated identity directly,
so correctness does not depend on trusting the membership solver or conversion.

When generators are reordered by degree, the sorted source indices are used
consistently in the solver input and multiplier matrix. In guard-power mode
only the nonsaturation rows are sorted, then the saturation row is appended.
`collect` places each multiplier into its original source index before writing
the manifest. `verify_manifest` then multiplies that list against the original
source order, not the solver order. This prevents a permutation error from
producing a false acceptance.

The rational verifier hashes the original source bytes, checks variable names
and multiplier count, hashes every compressed chunk, parses rational monomials
without eval, verifies support counts, and computes the full polynomial sum
in Q. Both its FLINT and Fraction branches require the exact constant 1.
Thus a successful characteristic-zero replay is a genuine ideal-membership
certificate, independent of Singular's report. A wrong source, truncated
multiplier, or incorrect permutation cannot pass unless it still supplies a
valid identity for the exactly hashed source. Script/hash/permutation metadata
are useful provenance but are not logically needed once this identity passes.

## Concrete operational bug found and relayed

At review time, `cert_bezout.py` generated plain

    write("prefix_m..._part....txt", ...);
    write("prefix_m..._nparts.txt", ...);

at its lines 161-162. Singular's default ASCII write mode is **append**.
The installed primary documentation explicitly says this at
`/usr/share/singular/html/sing_122.htm`, lines 103-106, with a plain-string
append example at line 150. Reusing a prefix after a completed or partially
written attempt can therefore append the new count to the old count (such
as `1\n1`) and duplicate old multiplier fragments. This breaks collection and
can waste a completed expensive solve. It cannot defeat the final exact
identity check, but it matters for restartability.

Recommended fix, relayed immediately: use explicit `write(":w "+filename,...)`
for both chunk and count writes, then regenerate all exported `.sing` files
and their hashes. The certificate helper acknowledged this and is applying
it, with repeated-same-prefix smoke tests. This review does not claim those
new tests have already passed; their final recorded outputs are the evidence.

## Smaller implementation/provenance issues

1. `verify_manifest` obtains `prime` directly from the manifest, whereas only
   `export_job` checks primality. A hand-edited composite value can make the
   Fraction backend validate a congruence modulo a composite while labeling
   it `F_p`. Revalidate that the manifest field is integer 0 or a positive
   prime before choosing the verifier ring. This does not compromise a
   `prime=0` rational acceptance, but matters for modular evidence labeling.
   Relayed to the certificate helper.
2. The main function initializes `status['seconds']` with solver elapsed time,
   then `status.update(verify_manifest(...))` overwrites it with verifier
   elapsed time. Preserve `solver_seconds` and `verification_seconds`
   separately so a long cluster solve is not reported as a subsecond run.
   Relayed to the certificate helper. Again, this does not affect the identity.
3. Source hashes and exact multiplication are the authoritative verification.
   The manifest's `script_sha256`, `method`, `order`, `permutation`, and
   `generator_terms` fields are not independently rechecked by replay.
   Do not describe these metadata as independently verified execution history.
   Checking their shape/consistency is useful, but is not required to prove
   the particular rational identity actually replayed.

## Resource-handling assessment

The driver sets core-dump and individual-file limits for its Singular child,
sets TMPDIR inside the selected X35 prefix directory, redirects output there,
and uses `subprocess.run(..., timeout=...)`. The current Singular job is serial
and does not start an external solver worker; the timeout kills/reaps the
immediate solver. Python's wrapper or the cluster allocation remains responsible
for memory and whole-job lifetime. The `--seconds` setting limits the Singular
call only, not later certificate collection and independent verification.

Each multiplier is serialized as a string in Singular memory and written in
one-million-character fragments; each gzip fragment is individually bounded.
There is no giant unsplit multiplier **file**. Collection still joins one
whole multiplier in Python memory before parsing, and verification holds all
multipliers, so large certificates can need substantial RAM. This is compatible
with the package's large-memory cluster purpose, but is not a streaming-RAM
bound. The Fraction verifier can be much more expensive than FLINT, as the
README already states. The file-size process limit is imposed by the Python
driver; a direct external invocation of an exported `.sing` file does not
inherit that driver-specific limit automatically.

## Toric equivalence and its independent checker

The coordinate map and inverse in `toric_equivalence.md` are mutually inverse:

    X=1/x, Y=y, W=w, H=h/x, P=p*y^2/x^2, t=s*x^3;
    x=1/X, y=Y, w=W, h=H/X, p=P/(X^2*Y^2), s=t*X^3.

Writing Zhat=(Y-1)*(3Y-2W)-X*Y gives Z=Zhat/X and g=G/X^3.
Hence s*g-1 maps exactly to t*G-1. The source saturation makes x,y units,
and target saturation makes X,Y units, so both maps are regular in the
respective affine quotient algebras. Multiplication of the six transformed
rows by X powers (6,6,6,8,8,9) only uses units. Therefore the claimed isomorphism
of saturated affine schemes, and equivalence of unit-ideal questions, is valid.
The positivity correspondence x,y>0 iff X,Y>0 is correct.

`toric_audit.py` imports no producer. It reads the original and target `.ms`
files, checks ring names and seven-row counts, applies the inverse integer
exponent map, and reconstructs every original row exactly after its stated
x-power correction. Its exponent map is injective, so equality cannot hide
an omitted monomial branch. It checks the entire saturation equality,
the explicit transformed guard, and the cubic pressure leading coefficient.
It also checks both modular inputs coefficient-by-coefficient using exact
integer reduction. The existing `toric_audit.json` reports PASS and binds:

- Original source SHA256:
  `419be6e3b7da796fb57161e4847dc10e5d0275412cf1d96d17c7209d1491029b`.
- Transformed source SHA256:
  `34539111a3aad19423a7cf64ed24337c4656d3831f5e6bb9ca2c6276ae273ff1`.

The proof and checker therefore provide the required transfer from a future
Q certificate of the toric source to the original generic-h chart, with no
additional E or y-1 guard. They supply no unit-ideal certificate by themselves.
