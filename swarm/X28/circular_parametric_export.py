"""Export exact coefficient checkpoints to tracked JSON text, no computation."""
import glob,pickle,json
for path in sorted(glob.glob('swarm/X28/runs/circular_parametric_nuP_e*_n*.pkl')):
    data=pickle.load(open(path,'rb'))
    obj={key:str(data[key]) for key in ('eta','nu','P')}
    obj['constraints']=[{'order':n,'rows':[{'key':list(k),'coefficient':str(c)} for k,c in sorted(rr.items())]} for n,rr in data['constraints']]
    txt=json.dumps(obj,indent=2)
    assert len(txt)<2000000,(path,len(txt))
    target=path[:-4]+'.json'
    with open(target,'w') as fp:fp.write(txt)
    print(target,len(txt))
