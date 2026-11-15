import pickle,numpy as np
r=pickle.load(open('swarm/M10/sym_N5_n2_a.pkl','rb'))
print(r.keys())
for k,v in r['z0'].items():
 print(k)
 if isinstance(v,list):
  for j,a in enumerate(v): print(j,np.asarray(a)[:,0])
 else: print(v)
print('v len',len(r['v_sym']))
