"""M141 brief: the same census conditions N_0, N_2 on Fix (sizes_p.py) on the vacuum slice I2 = pp = I4 = 0, for a
like-for-like comparison of sizes with pressure in the same chart (M23's variables)."""
import sys, io, contextlib
sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()):
    import sizes_p as Z
for nm, p in (('N_0', Z.N0), ('N_2', Z.N2), ('X Xi-hat (full)', Z.X1)):
    v = Z.setzero(p, ['I2', 'pp', 'I4'])
    print('%s: %d terms with pressure, %d on the vacuum slice (ratio %.1f)' % (nm, len(p), len(v), len(p) / len(v)))
print('X(P3) on Fix is zero (parity): %s' % Z.XP3_fix.is_zero())
