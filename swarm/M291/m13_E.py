"""M291: convert M13's validated floor spectra (signed Boozer cosine amplitudes per axis-relative line) to the
two-term residual E of cb049dac/365e972e.
E^2 = sum (n_full)^2 b^2/2 for QA (N=0), b = cos amplitude AS STORED (swarm/M13/spec3.py l.87 already divides by
b00; the row's B00 is b00 itself; version 1 divided a second time, review Error 1), n_full = nfp*n (keys 'm,n' with n in
field-period units: the files carry '0,1', '0,3' and '1,1', '1,-1' for nfp=2).  rms = sqrt(sum_{n!=0} b^2/2) is
M13's statistic.  rho is in units of Delta (outboard axis-boundary distance at phi=0; DEL in the file).
Also prints the (1,0) slope b10/rho, to calibrate rho against r = sqrt(s) of the Boozer files (NOTES).
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/m13_E.py > swarm/M291/m13_E.txt"""
import json
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
M13 = os.path.join(HERE, "..", "M13")
NFP = 2
for f in ["spec_B2b.jsonl", "spec_W15b.jsonl", "spec_W075end.jsonl", "spec_W0375end.jsonl"]:
    for line in open(os.path.join(M13, f)):
        d = json.loads(line)
        DEL = d.get("DEL")
        R0 = d["axis"][0]
        print(f"# {f} file={d['file']} nstep={d['nstep']} Delta={DEL:.4f} Raxis(phi=0)={R0:.4f}")
        print("   rho/Delta  rmsb(file)  rms(n!=0)  E          E/rms  E/rho^4    rms/rho^4  b10/rho  nmodes  "
              "top E-contributions (m,n_fp):amp")
        for row in d["rows"]:
            rho = row["rho"]
            B00 = row["B00"]
            e2 = r2 = 0.0
            top = []
            b10 = row["cos"].get("1,0", 0.0)
            for k, c in row["cos"].items():
                m, n = map(int, k.split(","))
                b = c
                if n != 0:
                    e2 += (NFP * n) ** 2 * b * b / 2
                    r2 += b * b / 2
                    top.append(((NFP * n * b) ** 2, m, n, b))
            for k, c in row.get("sin", {}).items():
                m, n = map(int, k.split(","))
                b = c
                if n != 0:
                    e2 += (NFP * n) ** 2 * b * b / 2
                    r2 += b * b / 2
            top.sort(reverse=True)
            E = np.sqrt(e2)
            rms = np.sqrt(r2)
            tops = " ".join(f"({m},{n}):{b:+.1e}" for _, m, n, b in top[:4])
            print(f"   {rho:8.5f}  {row['rmsb']:.3e}   {rms:.3e}  {E:.3e}  {E/rms:5.2f}  {E/rho**4:.3e}  "
                  f"{rms/rho**4:.3e}  {b10/rho:+.4f}  {len(row['cos']):4d}   {tops}")
