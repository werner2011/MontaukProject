"""Classical kicked phase map: explicit Z2 pinning, not a quantum time crystal."""
import numpy as np
from .metrics import order2


def sweep(n, cycles, reps, eps, pins, seed, noise=.035, coupling=.12):
    if cycles%4 or cycles<8 or n<2 or reps<2: raise ValueError('Invalid dimensions')
    rng=np.random.default_rng(seed); eps=np.asarray(eps,float); pins=np.asarray(pins,float)
    signs=rng.choice([-1.,1.],size=(reps,n))
    theta=np.broadcast_to(np.where(signs>0,0.,np.pi),(len(pins),len(eps),reps,n)).copy()
    offsets=rng.normal(0,.035,(reps,n))
    history=np.empty(theta.shape[:-1]+(cycles,)); glob=np.empty_like(history)
    for k in range(cycles):
        kick=rng.normal(0,noise,(reps,n)) # common random numbers over parameter grid
        theta += np.pi*(1-eps[None,:,None,None])+offsets+kick
        # sin(2theta) pinning & doubled-angle mean field preserve sign sectors.
        z2=np.mean(np.exp(2j*theta),axis=-1,keepdims=True)
        theta -= pins[:,None,None,None]*np.sin(2*theta)
        theta += coupling*np.imag(z2*np.exp(-2j*theta))
        theta=(theta+np.pi)%(2*np.pi)-np.pi
        m=np.cos(theta); history[...,k]=(m*signs).mean(axis=-1); glob[...,k]=m.mean(axis=-1)
    return dict(n=n,cycles=cycles,eps=eps,pins=pins,local=history,global_m=glob,q=order2(history,cycles//2),q_global=order2(glob,cycles//2))
