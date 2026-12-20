"""M291: design table from design.txt (no new computation): per configuration the edge first-harmonic |B|
modulation eps_B = b_{1,N}/B00 at s ~ 1 (from b1/r * r), E at the axis, minimum and edge, and E/eps_B^4, E/eps_B^3.
The M13 basin floors in these units (part A of design.txt, E and eps_B on the same outermost line).
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/table.py > swarm/M291/table.txt"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
txt = open(os.path.join(HERE, "design.txt")).read()

print("# M13 floors in mirror units: E and eps_B = |b_(1,N)|/B00 on the SAME line, the outermost line inside rho_max")
print("# (version 1 took E as the max over lines and eps_B = slope*rho_max; for QH H1 the outermost line is rho = 0.45")
print("#  < rho_max = 0.5, review Error 2).  Amplitudes as stored by swarm/M13/spec3.py (review Error 1).")
seen = {}
for line in txt.splitlines():
    if line.startswith("spec_"):
        f = line.split()[0]
        seen[f] = seen.get(f, 0) + 1
        rmax = float(re.search(r"rho_max=([0-9.]+)", line).group(1))
        Emax = float(re.search(r"max_in E=([0-9.e+-]+)", line).group(1))
        rho = float(re.search(r"edge_rho=([0-9.]+)", line).group(1))
        E = float(re.search(r"E_edge=([0-9.e+-]+)", line).group(1))
        # eps_B from the 4-digit slope times the line's rho (eps_edge is printed with 4 decimals only)
        eps = abs(float(re.search(r"slope b1/rho=([0-9.e+-]+)", line).group(1))) * rho
        print(f"  {f:20s} block={seen[f]} rho_max={rmax:<7} edge_rho={rho:.4f} eps_B={eps:.4f} E_edge={E:.3e} "
              f"(max_in {Emax:.3e}) E/eps^4={E/eps**4:.3f} E/eps^3={E/eps**3:.4f}")

VAC = {"LPQA": "vacuum", "QAlp": "vacuum", "QAreac": "vacuum", "QHreac": "vacuum", "QHb5": "beta 5%",
       "HSX": "vacuum", "NCSX": "finite beta", "LSP53": "vacuum (near-axis)", "QAasym": "vacuum",
       "LS54": "vacuum (near-axis, B2)"}
print("\n| config | field | nfp | N | iota0 | w0 | A | eps_B(edge) | E axis | E min (s) | E edge | E_edge/eps_B^4 |"
      " E_edge/eps_B^3 |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for block in txt.split("## ")[1:]:
    head, *rows = block.strip().splitlines()
    name = head.split(":")[0]
    if "FAILED" in head:
        print(f"| {name} | FAILED |")
        continue
    g = lambda k: re.search(k + r"=([+-]?[0-9.e+-]+)", head).group(1)
    nfp, N, A, io0, w0 = int(g("nfp")), int(g("N")), float(g("A")), float(g(r"iota\(s0\)")), float(g(r"w0=iota0-N"))
    srows = [r for r in rows if r.strip().startswith("s=")]
    last = srows[-1]
    s_last = float(re.search(r"s=([0-9.]+)", last).group(1))
    b1r = float(re.search(r"b1/r=([0-9.]+)", last).group(1))
    eps = b1r  # b1/r at r ~ 1 equals b1 at the edge (b1 ~ linear in r)
    summ = [r for r in rows if r.strip().startswith("E:")][0]
    Efirst = float(re.search(r"first ([0-9.e+-]+)", summ).group(1))
    Emin = float(re.search(r"min ([0-9.e+-]+)", summ).group(1))
    smin = float(re.search(r"at s=([0-9.]+)", summ).group(1))
    Elast = float(re.search(r"last ([0-9.e+-]+)", summ).group(1))
    print(f"| {name} | {VAC.get(name, '?')} | {nfp} | {N:+d} | {io0:+.3f} | {w0:+.3f} | {A:.1f} | {eps:.3f} | "
          f"{Efirst:.1e} | {Emin:.1e} ({smin:.2f}) | {Elast:.1e} | {Elast/eps**4:.2g} | {Elast/eps**3:.2g} |")
