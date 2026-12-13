"""Angular branch in ell=0, x=0, a=-Y/4."""
from qslib import singular as sg
from end_basis import *
def ideal():
 q=End('u');q.init()
 g=q.g
 v,a,b,s,y=[g[k] for k in 'v a b s y'.split()]
 mp=dict(x=q.zero,a=-y/4)
 F={k:q.map(h,**mp) for k,h in q.ff.items()}
 R=q.map(q.R,**mp)
 assert not F['a']+F['y']/4
 rows=[R]
 for i in range(4):rows.append(q.D(rows[-1],F))
 vs=['s','b','v','y']
 script=sg.ring(0,vs,'dp')+'\nLIB "primdec.lib";\nideal II='+','.join(map(str,rows))+';\n'
 script+='option(redSB); ideal GG=std(II); list PP=minAssGTZ(GG);\n'
 script+=sg.emit("size","size(GG)")+sg.emit("primes","PP")
 res=sg.run(script,timeout=45,max_rss_gb=1.3)
 print(res.ok,res.reason,flush=True)
 if not res.ok:
    print(res.errors[-320:],res.output[-240:]);raise SystemExit(3)
 print(res.values['primes'][:3600],flush=True)
if __name__=='__main__':ideal()
