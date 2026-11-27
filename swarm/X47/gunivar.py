# Last updated 2026-11-27 02:26 by X47
"""Find a univariate eliminant by linear dependence of normal forms of coordinate powers."""
import argparse
from qslib import msolve,singular
from flint import nmod_poly

def run(a):
    r=msolve.read_answer(a.basis,'g2')
    assert r.ok and a.coordinate in r.variables
    sc=[
        singular.ring(r.char,r.variables),
        'ideal G='+',\n'.join(r.basis)+';attrib(G,"isSB",1);',
        f'poly coord={a.coordinate};poly witness=reduce(coord^{a.degree},G);',
        singular.emit('sample_terms','size(witness)'),
        'ideal normal=0; ideal relations=0; intvec marks; int count=0; poly F;poly Q;poly last=0; number c;',
        'int n;int i;int j;poly prev=1;',
        f'for(n=0;n<={a.degree};n++){{',
        '  F=reduce(prev,G); prev=coord*F; Q=coord^n;',
        '  while(F!=0){',
        '     for(i=1;i<=count;i++){ if(leadmonom(F)==leadmonom(normal[i])){break;}}',
        '     if(i>count){break;}',
        '     c=leadcoef(F);F=F-c*normal[i];Q=Q-c*relations[i];',
        '  }',
        '  if(F==0){last=Q;break;}',
        '  c=leadcoef(F);count++;normal[count]=F/c;relations[count]=Q/c;',
        '}',
        'if(last!=0){if(reduce(last,G)!=0){ERROR("univariate residual");}}',
        singular.emit('degree','deg(last)'),singular.emit('poly','string(last)'),singular.emit('basis_count','count')]
    ans=singular.run('\n'.join(sc),timeout=75,max_rss_gb=2.4,cores='4-7')
    print(ans.summary(),ans.values if ans.ok else (ans.raw_values,ans.errors[-500:]),flush=True)
    if ans.ok and int(ans.values['degree'])>=0:
        q=nmod_poly([],r.char)
        for e,v in msolve.parse_polynomial(ans.values['poly'],[a.coordinate]).items():
            q[e[0]]=int(v)%r.char
        print('coefficients',list(map(int,q.coeffs())),'factors',q.factor(),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('basis');p.add_argument('coordinate');p.add_argument('--degree',type=int,default=100)
    run(p.parse_args())
