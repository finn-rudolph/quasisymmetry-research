"""Certify membership of one monomial per sector with exact homogeneous ideals."""
from P_hom import *
def one(G,case=2,char=0,tm=210):
    pol=transformed(G,case)
    vs=['B','A','d','Y','X'] if case==1 else ['B','A','V','d','Y','X']
    wt=[1,2,3,1,1] if case==1 else [1,2,2,2,1,1]
    for f in pol:
        if f:assert len(group(G,f,**dict(zip(vs,wt))))==1
    target='X^7*Y^7' if case==1 else 'X^13*Y^2'
    script=ring(vs,wt,char)+'option(redSB);\n'
    script+='ideal II='+',\n'.join(str(f) for f in pol if f)+';\n'
    script+='degBound=15;ideal GG=std(II);\ndegBound=0;\n'
    script+=sg.emit('size','size(GG)')
    script+=sg.emit('check','reduce('+target+',GG)==0')
    print('sector',case,'char',char,'target',target,'terms',list(map(len,pol)),flush=True)
    res=sg.run(script,timeout=tm,max_rss_gb=1.4)
    print('Singular',res.ok,res.reason,round(res.seconds,2),res.peak_rss_kb,res.script_sha256,flush=True)
    if not res.ok:print(res.errors[-255:],res.output[-255:]);raise SystemExit(3)
    for j,f in res.values.items():print(j,f[:540],flush=True)
    assert res.values['check']=='1'
    return res.values
if __name__=='__main__':
 n,*args=map(int,sys.argv[1:])
 G=remove(generate(n));one(G,*args)
