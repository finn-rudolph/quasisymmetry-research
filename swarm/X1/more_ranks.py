from rank_mod import run
for p in (65537,786433):
    for seed in range(1,6):run(4,False,False,75,p,seed)
    for K in (30,45,46,47):run(4,False,False,K,p,6)
