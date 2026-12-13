"""Low weighted degree derivations on a mixed sector. Divide explicitly by X."""
from P_hom import *
def certify(G,case=2,char=0,tm=100,bound=10,passes=7):
    pol=transformed(G,case)
    vs=['B','A','d','Y','X'] if case==1 else ['B','A','V','d','Y','X']
    wt=[1,2,3,1,1] if case==1 else [1,2,2,2,1,1]
    for f in pol:
        if f:assert len(group(G,f,**dict(zip(vs,wt))))==1
    script=ring(vs,wt,char)+'option(redSB);\n'
    script+='ideal II='+',\n'.join(str(f) for f in pol if f)+';\n'
    script+='degBound='+str(bound)+';ideal GG; poly f; int i,k; int prev=0;int changed=1;int check=0;int fail=0;intvec sizes;\n'
    # A degree-limited basis suffices. Every member belongs to the ideal,
    # and after exact division is still zero wherever the guards hold.
    script+=f'for (k=1;k<={passes};k++)'+'{\n'
    script+='GG=std(II);sizes[k]=size(GG);changed=0;\n'
    script+='for (i=1;i<=size(GG);i++){f=GG[i];if(f==0){continue;}\n'
    for v in (['X','Y'] if case==1 else ['X','Y','V']):
        script+=f'while(subst(f,{v},0)==0)'+'{'+f'if((f/{v})*{v}!=f)'+'{fail=1;break;}'+f'f=f/{v};'+'}\n'
    script+='if(deg(f)==0){check=1;break;}\n'
    script+='if(f!=GG[i]){II=II,f;changed++;}}\n'
    script+='if(check==1 || changed==0){break;}}\n'
    script+=sg.emit('sizes','sizes')+sg.emit('changes','changed')+sg.emit('fail','fail')+sg.emit('check','check')
    print('sector',case,'char',char,'bound',bound,'terms',list(map(len,pol)),flush=True)
    res=sg.run(script,timeout=tm,max_rss_gb=1.4)
    print('Singular',res.ok,res.reason,round(res.seconds,2),res.peak_rss_kb,res.script_sha256,flush=True)
    if not res.ok:print(res.errors[-255:],res.output[-255:]);raise SystemExit(3)
    for j,f in res.values.items():print(j,f[:540],flush=True)
    assert res.values['fail']=='0'
    return res.values
if __name__=='__main__':
 n,*args=map(int,sys.argv[1:])
 G=remove(generate(n));certify(G,*args)
