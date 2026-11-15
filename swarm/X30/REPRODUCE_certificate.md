# Minimal reproduction of the eta=-1 certificate

Every command is run from the repository root, through the X30 wrapper. No
network, installation, raw Python invocation, large Groebner reconstruction,
or long computation is needed. The commands below are the successful route;
the historical failed approaches are unnecessary.

```
SW_TIMEOUT=30 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/cert_resultants.py --stage 1 --pairs 01,02,03,12 > swarm/X30/runs/cert_resultants_final.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/cert_mod_resultants.py --pairs 01,02,03,12 > swarm/X30/runs/cert_mod_resultants_final.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/cert_degree_toeplitz.py 01_02 > swarm/X30/runs/cert_degree_toeplitz_01_02.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/cert_degree_toeplitz.py 01_03 > swarm/X30/runs/cert_degree_toeplitz_01_03.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/cert_degree_toeplitz.py 01_12 > swarm/X30/runs/cert_degree_toeplitz_01_12.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/audit_resultant_certificate.py > swarm/X30/runs/audit_resultant_certificate.txt 2>&1
```

The first command creates four exact bivariate resultant polynomials overQ. The
second creates the modular univariate resultants, degree/valuation assignment
certificates and gcd1. The next three create the exact rational Toeplitz kernel
certificates establishing degree preservation. The last command independently
replays the complete proof in about6seconds, including deterministic checks of
every modular resultant coefficient and an explicit modular Bezout identity.
The explanatory proof is in `certificate.md`; the audit summary and log record
its successful validation.

Only the following data families are needed for this proof:

- `swarm/X28/runs/circular_parametric_linear_reduced.sing` (read-only input);
- `runs/cert_resultant_P_{01,02,03,12}.json`;
- `runs/cert_mod_resultant_01_{02,03,12}_p32003.json`;
- `runs/cert_degree_toeplitz_01_{02,03,12}.json.gz`;
- the independent audit script, log and summary.

The modular resultants alone are not the proof. The exact rational nullspace
certificates prove that their degrees are preserved fromQ toF32003. Only the
first univariate resultant is divided by the rigorously established factor
x^600; the other two are used raw in the coprimality argument. The separately
proved X28 exceptional divisors remain necessary for the all-real-branch
near-axis corollary.
