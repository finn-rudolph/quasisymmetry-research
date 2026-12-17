# X293 Lean checks

## frame

At 40ec621, build both shared interfaces on cached pressure dependencies
while the local workstation hold is active. One CPU, 8 GiB and 15 minutes.
Return diagnostics or the successful build confirmation. No comparator.
This first check is for X304 and X305. No local trial due to the audit.

```bash
cd lean-pressure && LEAN_NUM_THREADS=1 lake build QS.Lib.AlgLargeTiltChart
```
