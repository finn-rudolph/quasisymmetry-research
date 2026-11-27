# Last updated 2026-11-27 00:22 by X47
"""Set up K65 for D(s)g² on the line h=3 without a Rabinowitsch variable."""
import argparse
import json
import sys
from pathlib import Path
from supp import data_a
sys.path.insert(0,'swarm/M55')
import cert_line as cl

def main(a):
    a.out.mkdir(parents=True,exist_ok=True)
    names,rows,rhs=data_a(a.core,2)
    src=str(a.out/'system.json')
    sha=cl.write_system(src,'s',names,rows,[str(i) for i in range(len(rows))],{'core':cl.sha256_file(a.core),'h':'3'},rhs={rhs:1})
    sp=a.out/'support.json';sp.write_text(json.dumps({'system_sha256':sha,'support':json.loads(a.support.read_text())}))
    print('exact system',sha,flush=True)
    cl.struct(src,str(sp),str(a.out/'struct.json'),order='degasc_rev')
    if a.series:
        cl.series(src,str(a.out/'struct.json'),str(a.out/'price'),0,1,a.series)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');ap.add_argument('support',type=Path);ap.add_argument('out',type=Path);ap.add_argument('--series',type=int,default=0)
    main(ap.parse_args())
