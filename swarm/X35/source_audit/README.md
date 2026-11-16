# Exact generic-h / pressure-module provenance audit

Status: **PASS over Q**, 21.444 seconds; final run exited 0. The result and source
hashes are in `runs/source_module_audit.json`; the full text log is
`runs/source_module_audit.txt`.

Run from the repository root:

    SW_TIMEOUT=120 swarm/sw run X35 swarm/X35/source_audit/verify_source_module.py > swarm/X35/source_audit/runs/source_module_audit.txt 2>&1

All writes are in `swarm/X35/source_audit/runs/`. Input artifacts remain read-only
in X30. The three copied X30 audit scripts differ only in their output path;
`verify_source_module.py` adds an independent check of the interfaces between
their artifacts. It uses exact FLINT rational polynomials and no solver.

The serial run checks:

1. Raw normalized mode-2 recurrence to `normalized_mode2_generic`: all 17 source
   rows, all 11 first-order equations, all six quadratic equations, all declared
   pivots/denominator factors, and the exact expanded solver input.
2. The two-geometry system to `generic_h`: the invertible geometry substitution,
   all five remaining rows and their removed guard factors, cubic compatibility,
   no unintended pressure-leading division, and original `.ms`/JSON equality.
3. Five exact pressure pseudoreductions and all 15 multiplied quotient-module
   row identities. The original X30 audit additionally checks its E=0
   specialization and ten-row/four-column module, including five exact minors.
4. Explicit equality of original and module guards, every array dimension,
   every source/power pair, and every row-content factor. Matrix entries must
   lie in Q[w,x,y]; there are exactly six columns in the declared order
   `(h*p^2,h*p,h,p^2,p,1)`. The reduced solver input is checked polynomial-wise
   and its saturation is exactly the product of declared module guards.
5. SHA256 and sizes of every data input and audit script, recorded in
   `runs/source_module_audit.json`.

The original guard is `g=x*y*D1*D2*D3*Z`, with
`D1=2*y-1-w`, `D2=2*y-2-w`, `D3=y-1-w`,
`Z=x*(y-1)*(3*y-2*w)-y`. The module adds `E=y-1-3*w != 0`.
Its pressure leading coefficient is `48*y^6*E*D3^2`, a unit on that chart.
All pseudoreduction content factors are nonzero rationals times products of
these declared guards. Thus a source solution on `gE != 0` gives the module
kernel vector `(h*p^2,h*p,h,p^2,p,1)`, whose last coordinate is 1. In particular
all maximal minors vanish. This necessary condition may have extraneous
points; an arbitrary module kernel vector need not have the required form.

The audit verifies the chain of finite algebraic identities. It does not infer
characteristic-zero emptiness from modular rank samples, independently
rederive the differential hierarchy, or establish convergence of formal data.
