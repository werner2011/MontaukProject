"""Synthetic rate network; matched-drive null and held-out projection."""
import numpy as np
from scipy.special import expit
from .metrics import pca_fit
REGIONS=('VTA','NAcc','Pallidum','Amygdala','mPFC','Insula','ACC','PCC','Hippocampus','TPJ')
EDGES=[(0,1,.95),(0,2,.65),(0,4,.45),(1,2,.85),(1,3,.50),(1,4,.65),(2,4,.60),(2,5,.35),(2,6,.45),(3,4,.65),(3,5,.75),(3,8,.65),(4,5,.60),(4,6,.80),(4,7,.75),(4,9,.70),(5,6,.80),(6,7,.65),(6,9,.55),(7,8,.75),(7,9,.80),(8,9,.40)]
NAMES=('neutral','reward','affiliation','threat','permuted affiliation')
DRIVES=np.array([[0]*10,[1.6,1.6,.3,.1,.1,.2,.1,.1,.1,.1],[1.05,1.25,1.45,-.75,1.15,.85,1.10,.65,.90,1.15],[.15,.1,-.25,1.8,-.25,.95,.45,.1,.45,.2]])
TAU=np.array([.8,1.,1.4,.7,1.6,1.2,1.5,2.,2.2,1.7])


def connectome(path=None):
    if path is None:
        sc=np.zeros((10,10))
        for i,j,w in EDGES: sc[i,j]=sc[j,i]=w
    else: sc=np.loadtxt(path,delimiter=',',ndmin=2)
    if sc.shape!=(10,10) or not np.isfinite(sc).all() or (sc<0).any() or not np.allclose(sc,sc.T) or not np.allclose(np.diag(sc),0) or not sc.any():
        raise ValueError('Expected symmetric nonnegative 10x10 CSV, zero diagonal, at least one edge')
    return sc


def coordinates(x):
    return np.stack((x[...,[0,1,2]].mean(-1),x[...,[2,4,6,7,8,9]].mean(-1),.5*(1-x[...,3])+.25*x[...,4]+.25*x[...,6]),axis=-1)


def simulate(sc, reps=32, seed=42, duration=60., dt=.1, gain=3., intensity=1.):
    if reps<4 or not 0<dt<=.2 or not 10<=duration<=600 or not 0<=gain<=12 or not 0<=intensity<=4: raise ValueError('Invalid neural parameters')
    rng=np.random.default_rng(seed); n=10
    # Seed is an independent synthetic network realization, shared across conditions.
    scale=rng.lognormal(0,.15,(reps,n,n)); scale=(scale+scale.transpose(0,2,1))/2
    w=sc[None,:,:]*scale
    for i,j in [(1,3),(2,3),(4,3),(3,4),(3,6)]: w[:,i,j]*=-.75
    w/=np.maximum(np.abs(w).sum(-1).max(-1),1e-12)[:,None,None]
    bias=-1.7+rng.normal(0,.12,(reps,n)); phases=rng.uniform(0,2*np.pi,(reps,n)); tau=TAU[None,:]*rng.lognormal(0,.1,(reps,n))
    drive=np.broadcast_to(DRIVES[:,None,:],(4,reps,n)).copy(); perm=np.stack([rng.permutation(DRIVES[2]) for _ in range(reps)])
    drive=np.concatenate((drive,perm[None,:,:]),axis=0)
    t=np.linspace(0,duration,round(duration/dt)+1); dt=t[1]-t[0]
    x=np.broadcast_to(expit(bias),(5,reps,n)).copy(); states=np.empty((5,reps,len(t),n)); states[:,:,0]=x
    def envelope(s): return expit((s/duration-.2)*65)*expit((.65-s/duration)*65)
    def rhs(s,x):
        noise=.07*np.sin(2*np.pi*.17*s+phases)
        return (expit(bias+gain*np.einsum('rij,crj->cri',w,x)+intensity*envelope(s)*drive+noise)-x)/tau
    for k in range(1,len(t)):
        s=t[k-1]; a=rhs(s,x); b=rhs(s+dt/2,x+dt*a/2); c=rhs(s+dt/2,x+dt*b/2); d=rhs(s+dt,x+dt*c); x=x+dt*(a+2*b+2*c+d)/6; states[:,:,k]=x
    if not np.isfinite(states).all() or states.min()<-1e-8 or states.max()>1+1e-8: raise RuntimeError('Invalid integration')
    coord=coordinates(states); index=np.cbrt(np.prod(coord,axis=-1)); active=(t>=.4*duration)&(t<=.6*duration)
    # Train projection on first half of model realizations, transform the rest untouched.
    split=reps//2; center,v,var=pca_fit(states[:,:split].reshape(-1,n)); proj=(states-center)@v[:3].T
    # No affect-to-coupling feedback: the only synchrony statistic below is rate correlation.
    return dict(t=t,states=states,coord=coord,index=index,active=active,drive=drive,projection=proj,pca_variance=var,split=split,sc=sc,dt=dt)
