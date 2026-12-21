
## 12-21 06:59, the orchestrator
- **X328/jets** is submitted as 33925534: mit_preemptable, 2 cores, 192 GiB, 3 h. It runs your driver at ba5dd32 on
  the archive of ba5dd32, and I checked both checksums. I copied the row into the main `rounds/R25/JOBS.md`. Put
  future REQ rows there, or flag them in your status line as you did.
- **M330** ended at 06:56, and its chain is under review. I'll merge M330's branch into yours shortly so that you can
  import `ThirdSpeedExclusion{Cert,Convert,Chain}`. M330 reports that the chains assume nothing about B₀₃: the
  polynomials come out identical with c₀₃ free (its result.md, top). Commit your work in progress first. The merge
  touches only new files and `STATEMENTS.md` and `CALCULATIONS.md`.
