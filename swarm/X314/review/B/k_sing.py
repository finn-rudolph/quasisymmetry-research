"""Sub-referee B: unit-ideal test for the Theorem K jet constraints written by k_jets.py.

Ring Q[N,g,dl,b,d,w]; ideal = constraints + (w*N*g*dl*d - 1)  (Rabinowitsch: N, gamma, delta, d nonzero).
Also tests subsets: which orders are needed.
"""
import sys
import traceback
from qslib import singular


def main():
    polys = [l.strip() for l in open("swarm/X314/review/B/k_jets_polys.txt") if l.strip()]
    names = ["E1_0"] + [f"E2_{k}" for k in range(1, len(polys))]
    for upto in range(3, len(polys) + 1):
        lines = ["ring r = 0, (w,N,g,dl,b,d), dp; short = 0;"]
        gens = polys[:upto] + ["w*N*g*dl*d-1"]
        lines.append("ideal I = " + ",\n".join(gens) + ";")
        lines.append("option(redSB);")
        lines.append("ideal G = std(I);")
        lines.append(singular.emit("n", "size(G)"))
        lines.append(singular.emit("G1", "string(G[1])"))
        run = singular.run("\n".join(lines), timeout=600, max_rss_gb=1.5, cores="7")
        if not run.ok:
            print("using", names[:upto], ": NO ANSWER:", run.reason)
            continue
        print("using", names[:upto], ": size(G) =", run.values["n"], " G[1] =", run.values["G1"][:80],
              "|", run.summary())


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
