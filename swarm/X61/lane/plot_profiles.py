"""Plot the verified profiles (system Python has Matplotlib)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

if __name__=='__main__':
    data=np.load('runs/profiles.npz')
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
                         'axes.spines.right':False,'pdf.fonttype':42})
    fig=plt.figure(figsize=(9,6.5),layout='constrained')
    fig.suptitle("Closed returns of the reduced equations",fontsize=15,fontweight="semibold")
    grids=fig.add_gridspec(2,2,height_ratios=[1.35,1])
    for j,case in enumerate(['A','B']):
        ax=fig.add_subplot(grids[0,j],projection='3d',proj_type='ortho')
        X=data['xyz'+case];n=len(X)//4
        X=np.vstack([X,X[0]])
        for k in range(1,4):
            ax.plot(*X[n*k:n*(k+1)+1].T,color='#8a9299',lw=1.3)
        ax.plot(*X[:n+1].T,color='#006b76',lw=2.15)
        lo=X.min(axis=0);hi=X.max(axis=0);mid=(hi+lo)/2;r=max(hi-lo)/2
        ax.set(xlim=(mid[0]-r,mid[0]+r),ylim=(mid[1]-r,mid[1]+r),zlim=(mid[2]-r,mid[2]+r))
        ax.set_box_aspect([1,1,1],zoom=1.14);ax.view_init(elev=22,azim=-56)
        ax.set_axis_off()
        ax.set_title('A. Symmetric return' if j==0 else 'B. Asymmetric return',fontsize=13,loc='left')
        bot=fig.add_subplot(grids[1,j])
        z=data['res'+case];t=np.linspace(0,1,len(z))
        bot.axhline(0,color='#868a8e',lw=.75)
        bot.plot(t,z,color='#006b76',lw=1.6)
        bot.set(xlim=(0,1),xlabel='Fraction of one invariant period',
                ylabel=(r'$\mathrm{Re}\,\hat P/4$' if j==0 else r'$K(s)-K(0)$'))
        bot.set_xticks([0,.25,.5,.75,1]);bot.grid(axis='y',alpha=.15,lw=.7)
    fig.savefig('rejected_returns.pdf',bbox_inches='tight')
