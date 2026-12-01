"""Sparse multiple shooting for the eight long-period, pure-d shape seeds."""
import argparse,glob,json,warnings
import numpy as np
from scipy.sparse import csr_matrix
from shooting import Shoot
from geoshot import make
from survey import report

class Sparse(Shoot):
    def pieces(self,v,need_jac):
        out=super().pieces(v,need_jac)
        return csr_matrix(out) if need_jac else out
def main():
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();warnings.filterwarnings('ignore',category=RuntimeWarning)
    rows=[r for f in sorted(glob.glob('runs/pured_*.jsonl')) for l in open(f) if (r:=json.loads(l)).get('N')==14]
    ids=sorted(r['i'] for f in glob.glob('runs/geoshot_*.jsonl') for l in open(f) if 'error' in (r:=json.loads(l)))
    with open(f'runs/longB_{a.shard}.jsonl','w') as fp:
        for i in ids[a.shard::a.shards]:
            try:
                _,_,h=make(rows[i],28,.12)
                M=max(48,int(np.ceil(h/2)))
                s=Sparse('B',make(rows[i],M,.12,exact_radius=True),steps=40)
                for anchor in [0,2]:
                    v,r=s.solve(freeze=[anchor,3],bounds={1:(np.log(.25),np.log(max(1000.,2*h)))},
                                maxeval=100,tol=1e-10)
                    report(fp,'long-pure-d',i,s,v,r,False,[h,anchor])
            except (ValueError,np.linalg.LinAlgError) as e:fp.write(json.dumps(dict(i=i,error=str(e)))+'\n')
if __name__=='__main__':main()
