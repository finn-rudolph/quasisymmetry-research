"""Continue finite cusp-jet fits. Check higher jets and global return on the resulting data."""
import json
import numpy as np
from scipy.optimize import least_squares
from cusp_local import phi,coefficients
from cusp_b import arc

def main():
    with open('runs/cuspcontinue.jsonl','w') as fp:
        for sgnh in [-1,1]:
            for sgnP in [-1,1]:
                x=np.zeros(2)
                for mag in np.geomspace(.015,40,301):
                    h=sgnh*mag;P=phi(h,sgnP)
                    def F(x):return coefficients(h,P,*x)[2:4]
                    scale=np.maximum(abs(F(np.zeros(2))),1e-30)
                    fit=least_squares(lambda v:F(v)/scale,x,method='lm',max_nfev=60,
                                      ftol=2e-14,gtol=2e-14,xtol=2e-14)
                    x=fit.x;K=coefficients(h,P,*x);param=np.r_[h,P,x]
                    rec=dict(v=param.tolist(),fit=max(abs(fit.fun)),K4=K[4],K5=K[5])
                    # Event matching in the interval covered by the direct launch survey.
                    if .1<mag<8 and max(abs(x))<150:
                        for counts in [(1,1),(1,2)]:
                            ok1,Y=arc(param,1,counts[0],.003)
                            ok2,Z=arc(param,-1,counts[1],.003)
                            if ok1 and ok2 and min(Y[0],Z[0])>.1 and max(Y[1],Z[1])<3.98:
                                cols=[2,4,5,6]
                                scaleY=np.maximum([.35,.18,.35,.20],np.maximum(abs(Y[cols]),abs(Z[cols])))
                                rec['gap'+str(counts[1])]=max(abs((Y[cols]-Z[cols])/scaleY))
                    fp.write(json.dumps(rec)+'\n')
if __name__=='__main__':main()
