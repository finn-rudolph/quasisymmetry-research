"""M296: generate the six V rows from X312's flat-metric recurrence (rank one, gauge V) and
save them as strings (pickle in scratch, regenerable).  Row keys (m,j): (2,0),(3,0),(3,2),(4,0),(4,2),(4,3).
Variables: K, r=1/K, X, I, P, P1, A1, d, e, j, H40..H05.., p0.., t0.. (p_i=D^i p, t_i=D^i Y)."""
import sys, pickle, time
from swarm.X312.metric import rankone
t0=time.time()
r,m=rankone("V")
rows=m.run()
out={}
for k,c in rows.items():
    out[k]=str(c)
    print(k,len(c),'terms',flush=True)
names=r.names
pickle.dump(dict(rows=out,names=names),open('scratch/M296_review/vrows.pkl','wb'))
print('names',names)
print('time',time.time()-t0)
print('R20 =',out[2,0])
