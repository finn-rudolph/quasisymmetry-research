"""First test for the X312 brief, part 3: three cost measures per part of the proof.

- pages: the overview's length estimate (rounds/R24/Q1_proof_overview/Q1_proof_overview.tex, p. 6
  table, 246 pages at 11 pt; the "Action, extension and disk equations" row covers 1-8 and 17-19).
- Lean: M273's recorded home seconds per companion (swarm/M273/companions.tsv; shared modules
  count for each home companion, so 13 and 20 overlap).
- splits: proof-level case splits in the Lean proof text per home companion (cases.py, same
  double counting).
Prints the shares per part and Spearman rank correlations per companion between splits and Lean
seconds. All three are proxies; none is the mathematical cost the lane is asked to judge.

Run from the repository root: python3 swarm/X312/brief/groups.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sources import m273_seconds, spearman  # noqa: E402

PARTS = [
    ("action, extension, disk (1-8, 17-19)", [1, 2, 3, 4, 5, 6, 7, 8, 17, 18, 19], 12),
    ("singular Hessians (9-16)", [9, 10, 11, 12, 13, 14, 15, 16], 47),
    ("particular algebra and quartic (20-23)", [20, 21, 22, 23], 59),
    ("transport in degrees 1-3 (24-30)", [24, 25, 26, 27, 28, 29, 30], 82),
    ("rotation and continuation (31-40)", [31, 32, 33, 34, 35, 36, 37, 38, 39, 40], 46),
]


def splits():
    out = subprocess.run([sys.executable, os.path.join(HERE, "cases.py")], capture_output=True,
                         text=True, check=True).stdout
    res = {}
    for line in out.splitlines():
        f = line.split()
        if len(f) == 5 and f[0].isdigit():
            res[int(f[0])] = int(f[3])
    if len(res) != 44:
        print("cases.py output not understood")
        sys.exit(3)
    return res


def main():
    sec = m273_seconds()
    spl = splits()
    tp = sum(p for _, _, p in PARTS)
    ts = sum(sec.get(n, 0) for n in range(1, 45))
    tk = sum(spl.values())
    print(f"{'part':42s} {'pages%':>7s} {'Lean%':>7s} {'splits%':>8s}")
    for name, nums, pages in PARTS:
        s = sum(sec.get(n, 0) for n in nums)
        k = sum(spl[n] for n in nums)
        print(f"{name:42s} {100*pages/tp:7.1f} {100*s/ts:7.1f} {100*k/tk:8.1f}")
    nums = list(range(1, 45))
    print(f"\nSpearman(splits, Lean seconds), 44 companions: "
          f"{spearman([spl[n] for n in nums], [sec.get(n, 0) for n in nums]):.2f}")
    print("Companions with >= 3 % of the splits and < 1 % of the Lean seconds:")
    for n in nums:
        if spl[n] >= 0.03 * tk and sec.get(n, 0) < 0.01 * ts:
            print(f"  {n}: splits {100*spl[n]/tk:.1f} %, Lean {100*sec.get(n,0)/ts:.2f} %")
    print("Companions with >= 3 % of the Lean seconds:")
    for n in nums:
        if sec.get(n, 0) >= 0.03 * ts:
            print(f"  {n}: Lean {100*sec[n]/ts:.1f} %, splits {100*spl[n]/tk:.1f} %")


if __name__ == "__main__":
    main()
