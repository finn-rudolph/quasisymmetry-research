"""Weighted homogeneous mixed sectors. Look for powers of X in the initial ideal."""
from P_reduce import *
from qslib import singular as sg
def ring(vs,wt,char=0):
    return 'ring r='+str(char)+',('+','.join(vs)+'),wp('+','.join(map(str,wt))+');\n'
def runH(G,case=1,char=0,tm=30):
    pol=transformed(G,case)
    vs=['B','A','d','Y','X'] if case==1 else ['B','A','V','d','Y','X']
    wt=[1,2,3,1,1] if case==1 else [1,2,2,2,1,1]
    for f in pol:
        if f:assert len(group(G,f,**dict(zip(vs,wt))))==1
    script=ring(vs,wt,char)+'option(redSB);\n'
    script+='ideal II='+',\n'.join(str(f) for f in pol if f)+';\n'
    script+='ideal GG=std(II);\n'
    script+=sg.emit('dim','dim(GG)')+sg.emit('size','size(GG)')+sg.emit('lead','lead(GG)')
    script+='poly pp=1;int j;for (j=1;j<=45;j++){pp=reduce(pp*X,GG);if(pp==0){break;}}'
    script+=sg.emit('Xpow','j')
    script+='pp=1;for (j=1;j<=32;j++){pp=reduce(pp*X*Y'+('*V' if case==2 else '')+',GG);if(pp==0){break;}}'
    script+=sg.emit('satpow','j')
    print('case',case,'char',char,'term counts',list(map(len,pol)),flush=True)
    res=sg.run(script,timeout=tm,max_rss_gb=1.4)
    print('Singular',res.ok,res.reason,round(res.seconds,2),res.peak_rss_kb,res.script_sha256,flush=True)
    if not res.ok:print(res.errors[-255:],res.output[-255:]);raise SystemExit(3)
    for j,f in res.values.items():print(j,f[:540],flush=True)
    return res.values
if __name__=='__main__':
 n,case,char,tm=map(int,sys.argv[1:])
 G=remove(generate(n));runH(G,case,char,tm)
