# Modular lift and exact rational certificate recovery

`modular_bezout.py` implements a route distinct from another rational
Groebner calculation. It asks Singular for an ideal-membership lift over
successive finite fields, independently verifies each modular identity,
combines coefficients by CRT, and attempts rational reconstruction.

**The only characteristic-zero success condition is exact equality**

    sum_i h_i f_i = 1

in python-flint's rational multivariate polynomial ring, using the
original rational input equations. Agreement at primes, reconstruction
of all coefficients, a small residual, or a solver success code is not
accepted as a rational proof.

## Procedure and limitations

1. Parse the original rational model and reduce its coefficients modulo p.
   Primes dividing input denominators are skipped explicitly.
2. Run exact Singular `lift(I,ideal(1))` over F_p, with bounded time and
   inherited lane CPU/memory limits. Singular's `short=0` makes printed
   monomials unambiguous. Every multiplier is written in chunks below
   1.4 MB, then gzip-compressed after reading.
3. Verify the entire modular identity independently in `nmod_mpoly`.
   Only verified multipliers enter CRT. Source equations are hashed and
   each modular proof has its own manifest and status file.
4. Combine coefficients on the **union of supports**, treating absent
   monomials as zero. This handles unlucky vanishing coefficients. Record
   support changes because representations can also differ genuinely.
5. After the requested minimum number of good primes, reconstruct each
   coefficient using the symmetric bound B=floor(sqrt((M-1)/2)) at CRT
   modulus M. Extended Euclid returns a reduced a/b with |a|,b<=B only
   if a is congruent to the CRT residue times b modulo M. Reconstruction
   is unique within these bounds, but that alone does not establish the
   desired ideal identity.
6. Multiply the reconstructed polynomials by the **rational** source
   equations and accept only literal equality to one. Save the rational
   multiplier chunks and manifest so a later `--verify-only` call can
   repeat this independent verification without a solver or CRT.

Ideal-membership representations are not unique. Singular can return
different representatives at different primes, in which case CRT may
never reconstruct a bounded rational identity. Coefficient heights may
also need more primes than the time budget allows. Either situation is
reported as `inconclusive_no_rational_certificate`, never emptiness or
a negative existence theorem. Verified modular identities remain valid
for their individual characteristics.

`--recover-only` reads and re-verifies saved modular proofs and forbids
new Singular jobs. It can recombine a different list of saved primes.
The in-memory CRT state is reproducible from these compressed proofs,
so it does not require a large separate state dump. Existing valid proofs
are reused in a normal run as well.

## Validation

The lightweight self-test passes 168 rational reconstructions and a CRT
coefficient that vanishes at the first prime. It then computes two actual
Singular lifts of the toy system

    2x+3y-5=0, 3x-2y+1=0, x^2+y^2+1=0,

over F32003 and F32009, verifies both identities independently, recovers
five rational multiplier coefficients, and verifies the characteristic-zero
identity twice. The full workflow takes under one second. The first test
exposed Singular's compact printing for one-letter variable names; adding
`short=0` fixed parsing. Artifacts: `runs/modular_bezout_test.txt/json`,
`runs/modular_bezout_toy*`. No production jet-model lift was run while
preparing this helper.

## Bounded production command

Only root should start this while the lane's heavy-job slot is free:

```
SW_TIMEOUT=330 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/modular_bezout.py \
  swarm/X29/runs/a0_alt_Q_L10.json --tag a0_alt_modlift \
  --primes 32003,32009,65521,65537,1000000007,1000000009 \
  --per-prime-seconds 70 --total-seconds 300 \
  > swarm/X29/runs/a0_alt_modlift_driver.txt 2>&1
```

All multipliers, chunk manifests, solver logs and status files remain in
X29/runs. The total-time bound is checked between stages; use the wrapper
timeout as a final cap during a large polynomial multiplication.
