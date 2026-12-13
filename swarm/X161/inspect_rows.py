"""Exploratory highest terms of X152 reduced equations at k infinity and at large tilt."""
import sys, traceback
sys.path.insert(0,'swarm/X152')
from full import build,group,delta

def main():
    r,F=build()
    for name,f in F.items():
        print(name,len(f))
        first=delta(r,f,'a b')
        for base in [0,1]:
            w={'X':1}
            w.update({s+str(i):i+base for s in 'PT' for i in range(10)})
            for j,chunk in sorted(group(r,first,dict(a=1,b=1)).items()):
                part=group(r,chunk,w)
                print('ab degree',j,'PT',base,'degree',max(part),end=' ')
                print(part[max(part)])
        for t in (0,1,2,4):
            w=dict(k=2,L=-2)
            w.update({'T'+str(i):t for i in range(10)})
            part=group(r,f,w)
            print('T wt',t,'degree',max(part),'terms',len(part[max(part)]))
            if t==0 or t==4 or name in 'QC':
                print(part[max(part)])
if __name__=='__main__':
    try: main()
    except Exception:traceback.print_exc();raise SystemExit(3)
