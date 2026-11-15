"""Exact modular rank control at regular screw-axis base points."""
import json,time
from pathlib import Path
from screw_axis import seed
from profile_scan import diagnostic
from gaussian_certificate import cert
from vj import Stage

def main():
    p=32003;out=[]
    for L in [9,10]:
        S=Stage(L,p)
        for q in ['1/2','1','2','-1']:
            for b in [0,1]:
                t=time.time();_,X=seed(L,q=q,cos=(1,1,b),sin=(0,1,1),stage=S,p=p)
                rec=dict(L=L,q=q,cubic_cos=b,prime=p,**diagnostic(S,X))
                if rec['status']=='maximal_Q':rec['certificate']=cert(S.jacobian(X),p)
                rec['seconds']=time.time()-t;out.append(rec)
                print(json.dumps({k:v for k,v in rec.items() if k!='certificate'}),flush=True)
                Path('swarm/X17/runs/screw_scan.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
