from P_hom import *
def minimal(G,case=2,char=65521,tm=35,bound=17):
    pol=transformed(G,case)
    vs=['B','A','d','Y','X'] if case==1 else ['B','A','V','d','Y','X']
    wt=[1,2,3,1,1] if case==1 else [1,2,2,2,1,1]
    script=ring(vs,wt,char)+'degBound='+str(bound)+';\n'
    script+='ideal II='+',\n'.join(str(f) for f in pol if f)+';\n'
    script+='ideal GG=std(II);\ndegBound=0;\n'
    script+=sg.emit('size','size(GG)')
    # Search X^a Y^b V^c in the ideal.
    script+='int j,u,vv; poly hh; ideal good; int nd=0;\n'
    for r in range(5,bound+1):
        limit=r//2 if case==2 else 0
        script+=f'if(nd==0){{for(vv=0;vv<={limit};vv++){{for(j=0;j<={r}-2*vv;j++){{u={r}-j-2*vv;hh=X^j*Y^u'+('*V^vv' if case==2 else '')+';if(reduce(hh,GG)==0){nd=nd+1;good[nd]=hh;}}}}\n'
    script+=sg.emit('minimal','good')
    res=sg.run(script,timeout=tm,max_rss_gb=1.4)
    print('Singular',res.ok,res.reason,round(res.seconds,2),res.peak_rss_kb,res.script_sha256,flush=True)
    if not res.ok:print(res.errors[-255:],res.output[-255:]);raise SystemExit(3)
    for j,f in res.values.items():print(j,f[:540],flush=True)
    return res.values
if __name__=='__main__':
 n,*args=map(int,sys.argv[1:])
 G=remove(generate(n));minimal(G,*args)
