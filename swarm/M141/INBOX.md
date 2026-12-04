
## 4 Dec 13:3x, orchestrator (from the user)
The workstation's memory share is not a constraint on the method. The brief says a symbolic level 5 failed at 2 GB
(X71) and must be built point by point; that is not a reason: build the level-5 (and level-6) filter symbolically on the
cluster if that is the better method (380 GB nodes and more, 32+ cores; request through `swarm/sw ask`). Likewise the
census at p = 7: if it takes on the order of an hour or more on your 4 cores, run it on the cluster (and 11, 13 there as
planned). Cluster requests are served at once.
