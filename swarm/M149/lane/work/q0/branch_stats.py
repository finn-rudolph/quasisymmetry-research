"""summary of the continuation logs work/q0/branch3_*.log:   python3 work/q0/branch_stats.py"""
import glob, re
for f in sorted(glob.glob("work/q0/branch3_*.log")):
    pts = []
    for line in open(f):
        m = re.match(r"q=([-+0-9.]+)i t=([-0-9.]+) omF=([-0-9.]+) lGG=([-0-9.]+) mFGG=([-0-9.]+) nu=([-0-9.]+) \| hF=([-0-9.]+).*smin/smax=([-0-9.e]+) s2/smax=([0-9.]+)", line)
        if m:
            pts.append([float(x) for x in m.groups()])
    good = [p for p in pts if p[5] > 1e-3 and p[6] < 0]
    end = "finished" if "done" in open(f).read() else ("time limit" if "exit 124" in open(f).read() else "running")
    if good:
        print(f"{f}: {len(pts)} accepted points, {len(good)} with nu > 1e-3 and hF < 0; |q_I| up to {max(abs(p[0]) for p in good):.4f}; "
              f"t in [{min(p[1] for p in good):.3f}, {max(p[1] for p in good):.3f}], nu in [{min(p[5] for p in good):.3f}, {max(p[5] for p in good):.3f}], "
              f"hF in [{min(p[6] for p in good):.3f}, {max(p[6] for p in good):.3f}]; max smin/smax {max(p[7] for p in good):.1e}, min s2/smax {min(p[8] for p in good):.2f}; {end}")
    else:
        print(f"{f}: {len(pts)} accepted points, none with nu > 1e-3 and hF < 0; {end}")
