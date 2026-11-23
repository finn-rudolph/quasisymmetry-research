"""Last updated 2026-11-23 18:18 by M84 (Claude Opus 5.5)

F4 progress of msolve -v 2 logs against elapsed time, for comparing runs that have not ended (the pair-cap check).
Reads the round lines "deg sel pairs rows x cols density new zero time_real | time_cpu" and prints, for each log and
each time mark, the state at that cumulative wall time (sum of the rounds' real times): rounds done, degree of the
last round, pairs in the list, new basis elements and zero reductions so far, the largest matrix so far, CPU/real.
Usage: python swarm/M84/f4trend.py [--at 600,3600,...] <log> [<log> ...]
"""
import re
import sys

ROW = re.compile(r"^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+) x (\d+)\s+([\d.]+)%\s+(\d+) new\s+(\d+) zero\s+([\d.]+) \|\s*([\d.]+)")


def rounds(path):
    out = []
    with open(path, errors="replace") as f:
        for line in f:
            m = ROW.match(line)
            if m:
                d, sel, pairs, r, c, dens, new, zero, treal, tcpu = m.groups()
                out.append((int(d), int(sel), int(pairs), int(r), int(c), float(dens), int(new), int(zero),
                            float(treal), float(tcpu)))
    return out


def state(rs, upto):
    t = cpu = 0.0
    new = zero = sel = 0
    big = (0, 0, 0.0)
    last = None
    n = 0
    for x in rs:
        if t + x[8] > upto:
            break
        t += x[8]
        cpu += x[9]
        new += x[6]
        zero += x[7]
        sel += x[1]
        if x[3] * x[4] * x[5] > big[0] * big[1] * big[2]:
            big = (x[3], x[4], x[5])
        last = x
        n += 1
    if last is None:
        return "no complete round"
    nnz = big[0] * big[1] * big[2] / 100
    return ("t=%.0fs rounds %d, last deg %d, pairs in list %d, selected %d, new %d, zero %d (%.0f %%), largest matrix "
            "%d x %d at %.2f %% (%.1e nnz), cpu/real %.2f"
            % (t, n, last[0], last[2], sel, new, zero, 100.0 * zero / max(new + zero, 1), big[0], big[1], big[2],
               nnz, cpu / max(t, 1e-9)))


def main(argv):
    marks = [600, 1800, 3600, 7200, 10800, 14400, 21600, 43200, 86400, 1e12]
    if argv and argv[0] == "--at":
        marks = [float(x) for x in argv[1].split(",")] + [1e12]
        argv = argv[2:]
    for path in argv:
        rs = rounds(path)
        total = sum(x[8] for x in rs)
        print("%s: %d rounds, %.0f s of round time" % (path.split("/")[-1], len(rs), total))
        for m in marks:
            if m >= 1e12:
                print("  end: " + state(rs, m))
            elif m <= total:
                print("  at %6.0f s: %s" % (m, state(rs, m)))


if __name__ == "__main__":
    main(sys.argv[1:])
