# Referee of X41 (Claude Opus 5.5), 2026-11-23: Singular (not msolve) vdim of X41's ten norm equations P_0..P_9 in
# (r, z) (runs/constructed_norm_integer_l<j>.part000, 'primitive_quotient') modulo a prime, before and after
# saturation by r (r+6)(r-2) z. X41: length 828 at 65521 and 65519 (msolve), 806 generic + 22 boundary.
# usage: norm_vdim.py p out.sing   (then: Singular -q out.sing)
import gzip, json, sys
p, out = int(sys.argv[1]), sys.argv[2]
polys = [json.loads(gzip.open('swarm/X41/runs/constructed_norm_integer_l%d.part000' % j).read())['primitive_quotient'] for j in range(10)]
with open(out, 'w') as fh:
    fh.write('ring R=%d,(r,z),dp; option(redSB);\n' % p)
    fh.write('ideal I=\n' + ',\n'.join(polys) + ';\n')
    fh.write('ideal G=std(I); "vdim(P_0..P_9) =", vdim(G);\n')
    fh.write('LIB "elim.lib"; ideal S=sat(I, r*(r+6)*(r-2)*z)[1]; S=std(S); "vdim after saturation by r(r+6)(r-2)z =", vdim(S);\n')
    fh.write('ideal Rd=std(radical(S)); "vdim of the radical of the saturation (distinct points) =", vdim(Rd);\n')
    fh.write('ideal B=std(I+ideal(r*(r+6)*(r-2)*z)); "boundary: vdim(I + r(r+6)(r-2)z) =", vdim(B);\nquit;\n')
