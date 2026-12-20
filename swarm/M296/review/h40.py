from swarm.X157.disk import Disk
from swarm.X312.metric import rankone
d=Disk('V',4,bc=1); E=d.run()
r,m=rankone('V'); Mr=m.run()
for name,rows,ring in (('embedded',E,d),('metric',Mr,r)):
    R=rows[3,0]; g=ring.diff(R,'H40')
    print(name,'dR30/dH40 =',g, '; R30 linear in H40:', ring.diff(g,'H40')==0)
