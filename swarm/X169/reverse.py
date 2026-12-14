"""Constant-slope mixed edge, double precision exploratory only."""
import numpy as np
from scipy.linalg import solve_sylvester
def D(i,l):
    return np.array([[-i,-l],[i*(i+1),i-l]],float)
def source(l):
    return np.array([[28,8-3*l,12-4*l,l],[272,64,144,24*l]],float)/9
def particular(l):
    M=np.array([[-8,1],[-48,8-l]],float)
    F=np.kron(D(1,l),np.eye(2))+np.kron(np.eye(2),D(3,l))-2*np.eye(4)
    X=solve_sylvester(-M,F,source(l))
    return X
if __name__=='__main__':
    for l in np.arange(.34,.61,.01):
        z=1/(8-l/2+np.sqrt(16-8*l+l*l/4))
        r=-l/(3-l/2+np.sqrt(9-15*l+l*l/4))
        X=particular(l)
        Y0=X[1,0]*r+X[1,1]
        print("lambda=%5.3f z=%6.4f r=%7.4f Y0=%10.6f"%(l,z,r,Y0),np.round(X[1,:],4))

