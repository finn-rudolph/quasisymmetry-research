"""Independent exact specialization check of parametric versus fixed coefficients."""
import pickle,sympy as s,json
nu,P=s.symbols('nu P')
for ep in (1,2):
    par=pickle.load(open(f'swarm/X28/runs/circular_parametric_nuP_e{ep}_n4.pkl','rb'))
    fixed=pickle.load(open(f'swarm/X28/runs/circular_reduced_e{ep}.pkl','rb'))
    assert fixed['eta']==-1
    sub={nu:fixed['nu'],P:fixed['P']}
    p=dict(par['constraints']);f=dict(fixed['constraints']);count=0
    for n in p:
        for key in set(p[n])|set(f[n]):
            a=p[n].get(key,s.S.Zero).subs(sub)
            b=f[n].get(key,s.S.Zero)
            assert s.expand(a-b)==0,(ep,n,key,a-b)
            count+=1
    print('epsilon degree',ep,'parameters',sub,'exactly matching coefficient polynomials',count)
print('PASS: every fixed-slice raw coefficient reproduced exactly by symbolic-parameter family.')
