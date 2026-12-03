"""X69 referee: independent count of Macaulay sizes (columns, rows) by power-series multiplication, for the
three-parameter stage-11 core (weights s1v 3, nr2 2, nr3 4, ni2 3, ni3 5; t, u, v, kappa 1) and the dense block per
parity at 32 bits, rows-limited (the block is (rows - pivots) x (cols - pivots) in probe_core.py / dixon_abcd.c)."""
import re, sys
tops = [int(x) for x in re.search(r'top degrees \[([0-9, ]+)\]', open('swarm/X69/brief/sizes_all_kummerw.txt').read()).group(1).split(',')]
N = 46
ser = [1] + [0] * N
for wt in (3, 2, 4, 3, 5, 1, 1, 1, 1):
    for d in range(wt, N + 1):
        ser[d] += ser[d - wt]
for D in (34, 35, 36, 37, 38, 39):
    cols = ser[D]; rows = sum(ser[D - t] for t in tops if t <= D)
    blk = (min(rows, cols) / 2) * (cols / 2) * 4 / 1e12
    sq = (cols / 2) ** 2 * 4 / 1e12
    print('D %d: columns %d rows %d rows/cols %.2f | per parity at 4 B: rows-limited %.2f TB, (cols/2)^2 %.2f TB'
          % (D, cols, rows, rows / cols, blk, sq))
