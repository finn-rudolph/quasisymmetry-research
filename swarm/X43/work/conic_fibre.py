# Last updated 2026-11-27 06:05 by X43
"""Thin Bs over the function field of the Z2 conic."""
import sys
from pathlib import Path

from qslib import singular
from ebasis import field_rows
from inputs import digest

src=Path(sys.argv[1])
aff,rows=field_rows(src,65521)
code=f'ring r=(65521,h0),({",".join(aff)}),dp;option(redSB);'
code+='poly g0=-(h0^2+7800)/(28080*h0);'
code+=f'ideal J={",".join(rows)};ideal G=std(J);'
code+='print("DIM "+string(dim(G)));print("LENGTH "+string(vdim(G)));print("GB "+string(size(G)));'
r=singular.run(code,timeout=140,max_rss_gb=2.2)
print('BS_CONIC',digest(src),r.ok,r.reason,round(r.seconds,2),r.peak_rss_kb,
      [s for s in r.output.splitlines() if s.startswith(('DIM','LENGTH','GB'))],flush=True)
if not r.ok:
    print(r.output[-300:])
    sys.exit(3)
