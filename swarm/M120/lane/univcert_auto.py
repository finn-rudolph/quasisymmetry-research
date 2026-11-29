"""M120: after a universal probe (lane/univ_probe.py, request UNIVPURE7), choose a target and build its certificate.

Reads PROBE_DIR/univ_m7_D<D>.log for D = 18, 19 (in this order).  In the first log that lists monomials
mu = kappa^a b^i g^c with mu * r2 in the universal ideal (mod p), it takes
  - the monomial with the smallest exponent of b (then the smallest exponent of kappa);
    with i = 0 the certificate gives r2 = 0 wherever g != 0; with i > 0 wherever b g != 0 (b = 0 is PROOF_A.md);
and runs  lane/maccert.py univ D "<mu>*r2" OUT_DIR/<name>.cert --raw RAW --lm PROBE_DIR/lm_m7_univ_D<D>_p<P>.txt
          --prime P --solver abcd,  then lane/certcheck.py on the result.
The certificate is the proof (exact identity over Z, checked twice); this script only chooses.
If no log lists a monomial, it prints what the logs say (K_D may still contain non-monomial forms: `forms_m7_D<D>.txt`)
and exits with status 3.

Usage: python3 swarm/M120/lane/univcert_auto.py PROBE_DIR OUT_DIR [--raw swarm/M120/lane/raw_m7.json] [--threads 32]
       [--prime 2147483647] [--degrees 18,19] [--max-b 99]
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("probe_dir"); ap.add_argument("out_dir")
ap.add_argument("--raw", default=str(HERE / "raw_m7.json"))
ap.add_argument("--threads", type=int, default=32)
ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--degrees", default="18,19")
ap.add_argument("--batch", type=int, default=500)
ap.add_argument("--max-b", type=int, default=99, help="largest exponent of b accepted in the target")
ap.add_argument("--dry", action="store_true", help="print the choice and the command only")
args = ap.parse_args()
probe, out = Path(args.probe_dir), Path(args.out_dir)
out.mkdir(parents=True, exist_ok=True)


def expo(mu):
    e = {"k": 0, "b": 0, "g": 0}
    for tok in mu.split("*"):
        if tok == "1":
            continue
        v, _, pw = tok.partition("^")
        e[v] = int(pw or 1)
    return e


chosen = None
for D in map(int, args.degrees.split(",")):
    log = probe / f"univ_m7_D{D}.log"
    if not log.exists():
        print(f"degree {D}: no log {log}")
        continue
    text = log.read_text()
    dim = re.search(r"K_D: dimension (\d+)", text)
    mon = re.search(r"monomials mu with mu \* r2 in the ideal: (.*)", text)
    print(f"degree {D}: K_D dimension {dim.group(1) if dim else 'not printed (unfinished run?)'}; monomials: "
          f"{mon.group(1)[:300] if mon else 'not printed'}")
    if not mon or mon.group(1).strip() == "none":
        continue
    mus = [m.strip() for m in mon.group(1).split(",")]
    mus.sort(key=lambda m: (expo(m)["b"], expo(m)["k"]))
    if expo(mus[0])["b"] > args.max_b:
        continue
    lm = probe / f"lm_m7_univ_D{D}_p{args.prime}.txt"
    if not lm.exists():
        print(f"degree {D}: the leading-monomial file {lm} is missing; maccert.py will compute it (Singular)")
    chosen = (D, mus[0], lm)
    break
if chosen is None:
    print("RESULT: no monomial target in the probe logs; no certificate attempted")
    sys.exit(3)
D, mu, lm = chosen
e = expo(mu)
name = f"univ_m7_D{D}_k{e['k']}_b{e['b']}_g{e['g']}_r2"
target = (mu + "*r2") if mu != "1" else "r2"
print(f"target: {target} at degree {D}"
      + ("  (covers every (b, g) with g != 0)" if e["b"] == 0 else "  (covers b g != 0; b = 0 is PROOF_A.md)"), flush=True)
cert = out / f"{name}.cert"
cmd = [sys.executable, str(HERE / "maccert.py"), "univ", str(D), target, str(cert), "--raw", args.raw, "--prime", str(args.prime),
       "--threads", str(args.threads), "--solver", "abcd", "--batch", str(args.batch), "--work", str(out / f"work_{name}"),
       "--lm", str(lm), "--timeout", "150000", "--mem", "150"]
print(" ".join(cmd), flush=True)
if args.dry:
    sys.exit(0)
rc = subprocess.run(cmd).returncode
if rc != 0:
    print(f"RESULT: maccert.py ended with status {rc}; no certificate")
    sys.exit(3)
rc = subprocess.run([sys.executable, str(HERE / "certcheck.py"), str(cert), args.raw]).returncode
subprocess.run(["sha256sum", str(cert)])
sys.exit(rc)
