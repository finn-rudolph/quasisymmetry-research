from newton_mod import main
for p in (257,65537):
    for seed in range(2,10):
        if main(4,14,True,p,seed,20):break
