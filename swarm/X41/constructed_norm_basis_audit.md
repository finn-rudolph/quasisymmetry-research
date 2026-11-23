Last updated 2026-11-22 23:36 by X41 (Codex), structural assistant

# Exact modular source quotient length828

The ten literal polynomials in `cluster/inputs/constructed_norm_plane_p65521.ms` define a quotient of dimension828 over F65521. This statement concerns the actual source ideal, not merely an advertised solver basis. Its characteristic-zero use additionally requires the separate finite-integral model and boundary-length arguments.

`check_constructed_norm_basis.py` independently parses that strict source and the41 returned polynomials in `runs/constructed_norm_plane_p65521.basis.txt`, with variables(r,z) and degree reverse lexicographic order. It computes an independent Singular source standard basis with a transformation, then derives a10-by41 matrix CC satisfying the exact identity

    (source_1,...,source_10) CC = (returned_G_1,...,returned_G_41).

It checks that every original source polynomial reduces to zero by the returned G. Thus both ideal inclusions hold. It also checks that all returned elements are monic and that ALL820 S-pairs reduce to zero. Buchberger's criterion therefore verifies the returned standard basis independently of msolve's status or header. Both the native source parser's staircase calculation and Singular give zero-dimensional quotient length828.

A planted change CC[1,1] +=1 is rejected by the exact polynomial identity. The final log also passes `singular_log_audit.fatal_messages`, which rejects recovered allocation/FLINT/signal failures even if a later success marker appears.

The complete, bounded transformation witnesses are in the41 column records of `runs/check_constructed_norm_basis_p65521.json`; each names compressed chunks with hashes. The source input and returned basis hashes, exact generated Singular script, complete log, and final fatal-log audit are retained beside that manifest. The transformation columns were saved before the planted mutation.

The successful run used445.1 seconds and1.909GB. An earlier auxiliary attempt reached its200MB scheduling boundary in10.7 seconds before any certificate conclusion; its resource-only log/status are retained as `*_light_deferred.*`. The successful run completed within its authorized3GB/full10800s allocation. No process from either attempt remains active.

The second agent's fresh no-Groebner replay has now PASSED: every literal modular source matches the exact primitive norm coefficient reduction, the native staircase has828 monomials, all820 S-pairs vanish, and all41 source-combination columns pass in fresh Singular processes. The replay took about40 seconds and27.5MB; see `runs/replay_constructed_norm_basis_p65521.json`. This note does not use the generally invalid inference that a modular zero-dimensional quotient alone bounds an arbitrary characteristic-zero family. The independently reviewed finite-O/properness and exact boundary-length22 certificates supply that separate bridge in the parent's constructed-completeness argument.
