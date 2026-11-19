"""M52: eliminant of the LAST variable of a 0-dimensional msolve input, by Singular (std dp, fglm to lp, factorize).
Last updated 2026-11-19 09:17 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/elim_sing.py INPUT.ms [timeout_s]   (Singular reads the strict-format polynomials
       as text; it is a solver independent of msolve, K40)"""
import os, subprocess, sys
src = sys.argv[1]
tmo = int(sys.argv[2]) if len(sys.argv) > 2 else 600
lines = open(src).read().split('\n', 2)
vars_, p, body = lines[0].strip(), int(lines[1]), lines[2].strip().rstrip(',')
sing = src + '.sing'
with open(sing, 'w') as fh:
    fh.write('ring r = %d, (%s), dp;\noption(redSB);\nideal I =\n%s;\n' % (p, vars_, body))
    fh.write('ideal G = std(I);\nprint("VDIM"); print(vdim(G));\n')
    fh.write('ring s = %d, (%s), lp;\nideal J = fglm(r, G);\npoly e = J[1];\n' % (p, vars_))
    fh.write('print("ELIMDEG"); print(deg(e));\nprint("FACTORS");\nlist F = factorize(e);\nint i;\n'
             'for (i = 1; i <= size(F[1]); i++) { print(string(deg(F[1][i])) + " ^" + string(F[2][i]) + "  " + string(F[1][i])[1,60]); }\n'
             'quit;\n')
r = subprocess.run(['timeout', str(tmo), 'Singular', '-q', sing], capture_output=True, text=True)
print(r.stdout[-6000:])
print('rc', r.returncode, r.stderr[-500:])
