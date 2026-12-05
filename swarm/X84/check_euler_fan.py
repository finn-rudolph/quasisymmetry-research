"""Check the two affine weight regions of the differentiated symmetric row."""
from fractions import Fraction as F
from jet_combinations import parts
from extra_faces import ev
from irregular_jets import R

def main():
    for o4 in (True,False):
        pp=parts('euler',o4)
        # Coordinates p and delta=p-m, allow m<0. For the comparison at delta>1 
        # the p coefficient must stay nonnegative.
        print('o4',o4,'max total',max(a+j for i,a,j in pp),flush=True)
        target={(1,1,5),(2,0,6)}
        for lo,hi in [(0 if o4 else F(1,2),1),(1,None)]:
            bad=[]
            for k in pp:
                i,a,j=k
                slope=6-a-j
                def diff(p,delta):
                    return i+slope*p+a*delta-(1+delta if hi else 2)
                if slope<0 or diff(1,lo)<0 or (hi and diff(1,hi)<0) or (not hi and a<0):
                    bad.append((k, str(pp[k])[:120]))
                elif k not in target and (slope==0 and (diff(1,lo)==0 or hi and diff(1,hi)==0)):
                    bad.append((k,'edge only '+str(pp[k])[:70]))
            print('interval',lo,hi,'exceptions',bad,flush=True)
    print('complete')
if __name__=='__main__':main()
