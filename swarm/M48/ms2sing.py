"""[M48 copy of swarm/M34/ms2sing.py, unchanged]  Convert an msolve input file to a Singular script.  usage: ms2sing.py in.ms out.sing [std|facstd|slimgb] [timeout]"""
import sys
src, dst = sys.argv[1], sys.argv[2]
mode = sys.argv[3] if len(sys.argv) > 3 else 'std'
lines = open(src).read().split('\n')
vs = lines[0].split(','); p = lines[1].strip()
body = ''.join(lines[2:]).strip().rstrip(',')
with open(dst, 'w') as f:
    f.write('ring R = %s, (%s), dp;\n' % (p, ','.join(vs)))
    f.write('option(redSB);\n')
    f.write('ideal I = %s;\n' % body.replace(',', ',\n'))
    if mode == 'facstd':
        f.write('list L = facstd(I);\nprint(size(L));\nint i;\nfor (i = 1; i <= size(L); i++) { print("COMPONENT"); print(L[i]); }\n')
    else:
        f.write('ideal G = %s(I);\nprint("SIZE"); print(size(G));\nprint(G);\n' % mode)
    f.write('quit;\n')
