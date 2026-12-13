from fast_faces import allrows,group,Fr
def test():
    a,F=allrows()
    wt=dict(**{f"P{j}":j-Fr(1,2) for j in range(4)},**{f"T{j}":j-1 for j in range(4)})
    for name in ["Q","C","J"]:
        a0=group(a,F[name],**wt)
        print(name,[(j,len(z)) for j,z in a0.items() if j>0])
        print(a0[max(a0)],flush=True)
if __name__=='__main__':test()
