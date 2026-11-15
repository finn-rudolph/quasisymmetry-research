import flint
m=flint.nmod_mat(2,3,[1,2,3,2,4,6],67108859)
print('rref',m.rref());print('nullspace',m.nullspace()); print('tolist',m.tolist())
