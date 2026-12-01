"""Symmetric B closed-subsystem shooting, starting with A returns at a=0."""
import argparse,json,glob
from pathlib import Path
import numpy as np
from closure import solve,summarize,orbit,closure_tests
from shooting import defects

def run(i,row,fp):
    v=np.array(row['v'])
    P=np.r_[v[0:2],v[5],v[3:5],0.]
    z,p,h,Y=orbit(P)
    if Y is None:return
    dot,dr=closure_tests(Y)
    rturn=np.arccos(np.clip(abs(dot),0,1))/np.pi
    targets=[1/5,1/4,2/7,1/3,3/8,2/5,3/7,4/9,1/2]
    order=np.argsort(abs(np.array(targets)-rturn))
    for j in order[:3]:
        turn=targets[j]
        sgn=np.sign(dot) or 1
        try:
            Q,err=solve(P,sgn*np.cos(np.pi*turn),a=0.,n=512)
            if err<1e-6:Q,err=solve(Q,sgn*np.cos(np.pi*turn),a=0.,n=2048)
            rec=dict(seed=i,turn=turn,err=err,initialturn=rturn,initialtriple=dr,
                     p=Q.tolist())
            if err<2e-6:
                rec.update(summarize(Q,turn,sgn,[i,int(j)]))
                z,p,h,_=orbit(Q)
                from closure import ref
                data=ref(z,p,h)
                rec['Kspread']=np.ptp(defects(data[:,:6],p)[:,2])
            fp.write(json.dumps(rec)+'\n');fp.flush()
        except (ValueError,np.linalg.LinAlgError) as e:
            fp.write(json.dumps(dict(seed=i,error=str(e)))+'\n')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    args=ap.parse_args()
    rows=[json.loads(l) for l in open('runs/ac_0.jsonl')]
    rows=[r for r in rows if r.get('scaled_gap',10)<1e-6 and abs(r['par'][0])<1e-12]
    with open(f'runs/bclosure_{args.shard}.jsonl','w') as fp:
        for i in range(args.shard,len(rows),args.shards):run(i,rows[i],fp)
