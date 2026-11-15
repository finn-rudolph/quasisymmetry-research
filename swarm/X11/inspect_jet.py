"""Inspect unit-chart jets, including explicitly labeled infeasible targets."""
from unit_chart import *
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('tag');a=p.parse_args()
S=unit_mk(11,.3);St=Stage(S);Bk=Blocks(St);Bk.ranks=dict(lo=197,m10=572,f=233)
y=load_vec(a.source);D=structure(Bk,y,base_dim=8,ranks=Bk.ranks)
D['fiber_residual']=float(np.linalg.norm(D['Uf'].T@D['f']))
rec=unit_metrics(Bk,y,D)
rec['constraint']=float(np.linalg.norm(D['F'][St.lv<=10]))
rec['stage9']=float(np.linalg.norm(D['F'][St.lv<=9]))
rec['source']=a.source;rec['stage10_feasible']=bool(rec['constraint']<1e-10)
(OUT/(a.tag+'.json')).write_text(json.dumps(rec,indent=2))
print(json.dumps(rec),flush=True)
