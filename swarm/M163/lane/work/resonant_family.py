"""Follow the curve of doubly resonant symmetric Killing data (t = -1) in the parameter dl, by repeated calls of
resonant_exact.py (each call: Newton, Krawczyk certificate, 5x5 minor, Omega, the eight rho).  Prints one line per value of dl.
Usage: pyenv/bin/python work/resonant_family.py [factor] [nsteps]      (dl is multiplied by `factor` at each step)"""
import sys, os, subprocess, re
from fractions import Fraction
here = os.path.dirname(os.path.abspath(__file__))
factor = Fraction(sys.argv[1]) if len(sys.argv) > 1 else Fraction(9, 10)
nsteps = int(sys.argv[2]) if len(sys.argv) > 2 else 12
start = ["0.190278238934", "4.28595540475", "2.92093234688", "-13.3724761633", "0.588363773866", "-0.0172941650113", "-1.48087755529"]
dl = Fraction(1)
names = ("c", "omF", "lGG", "mFGG", "mu", "x", "y")
for step in range(nsteps + 1):
    out = subprocess.run([sys.executable, os.path.join(here, "resonant_exact.py"), "-1", str(dl)] + start,
                         capture_output=True, text=True).stdout
    ok = "KRAWCZYK TEST PASSED" in out
    vals = {}
    for n in names:
        m = re.search(r"^\s+%s\s+= (\S+)" % n, out, re.M)
        if m: vals[n] = m.group(1)
    om = re.search(r"Omega = .*interval \[(\S+), (\S+)\]\s+=> nonzero: (\w+)", out)
    nrm = re.search(r"normalized \(divided by the norms of the four columns\): (\S+)", out)
    mn = re.search(r"5x5 minor.*=> nonzero: (\w+)", out)
    sg = re.search(r"sigma = dl\*t \+ 4c = (\S+)", out)
    rh = re.findall(r"rho_(e\d)\((R\d)\) in \[(\S+), \S+\]\s+=> nonzero: (\w+)", out)
    rho_ok = len(rh) == 8 and all(r[3] == "True" for r in rh)
    rho0 = rh[0][2][:10] if rh else "?"
    if not ok or len(vals) < 7:
        print("dl = %-8s  certificate FAILED (Newton lost the branch?)" % dl); break
    print("dl = %-9s Krawczyk ok | c = %-12.9s omF = %-10.8s lGG = %-10.8s mFGG = %-11.9s mu = %-11.9s | rank>=5: %s | Omega = %-14.12s nonzero: %s  normalized %-11s | all 8 rho nonzero: %s (rho_1(R0) = %s) | sigma = %s" % (
        str(dl), vals["c"], vals["omF"], vals["lGG"], vals["mFGG"], vals["mu"], mn.group(1) if mn else "?", om.group(1) if om else "?", om.group(3) if om else "?",
        nrm.group(1) if nrm else "?", rho_ok, rho0, sg.group(1) if sg else "?"), flush=True)
    start = [vals[n][:22] for n in names]
    dl = dl * factor
