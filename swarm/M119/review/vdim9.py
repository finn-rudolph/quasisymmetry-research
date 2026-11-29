"""Number of complex stage-9 points (vdim, with multiplicity) at a parameter point, mod a prime, from M119's five
stage-9 residuals and from the referee's direct remainders (direct_engine.py --python-linear, L = 9).
usage: python vdim9.py M119_RESIDUALS DIRECT_L9_SING [prime]"""
import sys
from pathlib import Path
from qslib import singular
m119 = Path(sys.argv[1]).read_text().splitlines()[0]
direct = Path(sys.argv[2]).read_text().split('ideal E2=\n', 1)[1].split(';\n', 1)[0]
p = sys.argv[3] if len(sys.argv) > 3 else '32003'
for name, body in (('M119', m119), ('direct', direct)):
    script = (f'ring r=({p}),(a4k0,a4k1,a4k2,a3k0,a3k1),wp(4,3,2,2,1); option(redSB); ideal I={body};\n'
              'ideal S=std(I); "dim"; dim(S); "vdim"; vdim(S);\n')

    r = singular.run(script, timeout=1200)
    out = [l for l in r.output.splitlines() if l.strip() and not l.startswith('QSLIB_END')]
    print(f'{name}: ok={r.ok} {r.seconds:.1f} s ->', ' '.join(out))
