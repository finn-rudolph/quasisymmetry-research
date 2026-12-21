#!/usr/bin/env python3
"""Per-module cost estimate of lean-pressure at the census tree (7f753b7's Lean tree).

usage: costs.py <lean-pressure dir> <ref_build_lines.txt> <out.tsv>

Sources, latest first:
  x315  Lake seconds of X315's build 33815017 and weights 33835183 for the 13 modules X315 regenerated
        (swarm/X315/build.txt, swarm/X315/result.md table);
  ref   Lake seconds of the integrated check 33884030 for the 494 modules it built (16 jobs at once,
        imports included: ref_build_lines.txt, the `Built` lines of its build log);
  m273  M273's own time (elapsed minus imports) at 5a74eef; for modules it could not finish, the larger of
        the recorded Lake time and the time at the kill (swarm/M273/modules.tsv).
Peaks: M273's measured peak, else its recorded peak (GiB); X315's weights table for EndForce*.
"""
import csv, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", ".."))

spec = importlib.util.spec_from_file_location("check", os.path.join(REPO, "lean", "check.py"))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

TOP_MODULES = ["QS.Proofs.PressureRigidity", "QS.Proofs.Rigidity", "QS.Proofs.Rigidity_witness",
               "QS.Proofs.AngularRigidity_witness_resonant", "QS.Proofs.AngularRigidity_witness_varying",
               "QS.Proofs.ForceFreeProfile_witness"]

# X315 result.md, matched weight trials (wall s, peak GiB) at 8ba1846
X315_WEIGHTS = {"QS.Data.TransverseEndForceN": (66.70, 4.73), "QS.Data.TransverseEndForceM": (24.87, 2.63),
                "QS.Data.TransverseEndForceElimination": (45.77, 4.57), "QS.Data.TransverseEndForceC": (11.65, 2.02),
                "QS.Data.TransverseEndForceDerivatives": (13.28, 2.17), "QS.Data.TransverseEndForceQ": (7.83, 1.81)}


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def graph(root):
    files = check.project_files(root)
    return check.import_graph(root, files)


def main(argv):
    root, ref_lines, dst = argv[1:4]
    g = graph(root)
    top = check.closure(g, TOP_MODULES)
    m273 = {}
    with open(os.path.join(REPO, "swarm", "M273", "modules.tsv")) as f:
        for r in csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"):
            m273[r["module"]] = r
    ref = {}
    for ln in open(ref_lines):
        m = re.match(r"Built (\S+) \(([\d.]+)(m?s)\)", ln.strip())
        if m:
            ref[m.group(1)] = float(m.group(2)) / (1000 if m.group(3) == "ms" else 1)
    x315 = {}
    for ln in open(os.path.join(REPO, "swarm", "X315", "build.txt")):
        m = re.match(r"^(early|rows|raw|poles|local|consumers) ([\d.]+) (edited|other) (QS\.\S+)$", ln.strip())
        if m:
            x315[m.group(4)] = float(m.group(2))
    for k, (s, _) in X315_WEIGHTS.items():
        x315[k] = s
    out = []
    for mod in sorted(g):
        r = m273.get(mod)
        peak, psrc = None, ""
        if r:
            peak = fnum(r["peak_rss_gb"])
            rp = fnum(r["rec_peak_gib"])
            if peak is None or (rp is not None and r["meas_status"] != "ok" and rp > peak):
                peak, psrc = rp, "rec"
            else:
                psrc = "m273"
        if mod in x315:
            cost, src = x315[mod], "x315"
            if mod in X315_WEIGHTS:
                peak, psrc = X315_WEIGHTS[mod][1], "x315"
        elif mod in ref:
            cost, src = ref[mod], "ref"
        elif r and r["meas_status"] == "ok":
            cost, src = fnum(r["own_s"]), "m273"
        elif r:
            cost = max(x for x in (fnum(r["rec_max_s"]), fnum(r["elapsed_s"]), 0.0) if x is not None)
            src = "m273rec"
            if r["meas_status"] == "timeout" and cost < 7200:
                cost = 7200.0   # killed at M273's 2 h cap: a lower bound
        else:
            cost, src = None, "none"
        if mod in ref and r and src == "ref":
            # a module rebuilt in 33884030 after an edit: M273's peak belongs to the old version
            psrc = psrc + "(old)"
        out.append((mod, "T" if mod in top else "-", cost, src, peak, psrc, (r or {}).get("home", "")))
    with open(dst, "w") as f:
        f.write("module\ttop_closure\tcost_s\tcost_src\tpeak_gb\tpeak_src\tm273_home\n")
        for mod, t, c, s, p, ps, h in out:
            f.write("%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (mod, t, "" if c is None else "%.1f" % c, s,
                                                      "" if p is None else "%.2f" % p, ps, h))
    tot = sum(c for _, t, c, *_ in out if t == "T" and c)
    print("%d modules, %d in the top closure; top closure cost %.0f s; no cost for %d" %
          (len(out), len(top), tot, sum(1 for o in out if o[2] is None)))


if __name__ == "__main__":
    main(sys.argv)
