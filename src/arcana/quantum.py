"""Exact finite Floquet chain, disorder and initial-state paired controls."""
import numpy as np
from .metrics import order2


def sweep(n, cycles, reps, eps, couplings, seed):
    if not 2 <= n <= 10 or cycles < 8 or cycles % 4 or reps < 2:
        raise ValueError('n=2..10, cycles multiple of 4 >=8, reps>=2')
    eps=np.asarray(eps,float); couplings=np.asarray(couplings,float)
    rng=np.random.default_rng(seed); dim=2**n
    z=1-2*((np.arange(dim)[:,None]>>np.arange(n))&1)
    bonds=z[:,:-1]*z[:,1:]
    h=rng.uniform(-np.pi,np.pi,(reps,n)); j=rng.uniform(.7,1.3,(reps,n-1))
    # Random product states, not selected for large initial magnetization.
    initial=rng.integers(dim,size=reps); signs=z[initial]
    phase=np.exp(-1j*(h@z.T)[None,:,:]-1j*couplings[:,None,None]*(j@bonds.T)[None,:,:])[:,None,:,:]
    shape=(len(couplings),len(eps),reps,dim)
    psi=np.broadcast_to(np.eye(1,dim,0,dtype=complex),(len(couplings),len(eps),reps,dim)).copy(); psi[:]=0
    np.put_along_axis(psi,np.broadcast_to(initial[None,None,:,None],shape[:-1]+(1,)),1,axis=-1)
    c=np.cos(np.pi*(1-eps)/2)[None,:,None,None]; s=-1j*np.sin(np.pi*(1-eps)/2)[None,:,None,None]
    local=np.empty(shape[:-1]+(cycles,)); glob=np.empty_like(local); site=np.empty(shape[:-1]+(cycles,n))
    norm_error=0.; partners=[np.arange(dim)^(1<<i) for i in range(n)]
    for t in range(cycles):
        for p in partners: psi=c*psi+s*psi[...,p]
        psi*=phase; prob=np.abs(psi)**2
        norm_error=max(norm_error,float(np.max(np.abs(prob.sum(axis=-1)-1))))
        m=prob@z; site[...,t,:]=m
        local[...,t]=(m*signs).mean(axis=-1); glob[...,t]=m.mean(axis=-1)
    if norm_error>1e-9: raise RuntimeError(f'Norm error {norm_error}')
    # t index zero denotes cycle 1; absolute projection unaffected by sign offset.
    q=order2(local,cycles//2); qg=order2(glob,cycles//2)
    siteq=order2(np.moveaxis(site,-1,-2),cycles//2)
    # Bipartite entropy at final cycle, in bits; pure state across contiguous cut.
    singular=np.linalg.svd(psi.reshape(shape[:-1]+(2**(n//2),2**(n-n//2))),compute_uv=False)
    p=singular**2; entropy=-np.sum(p*np.log2(np.maximum(p,1e-300)),axis=-1)
    return dict(n=n,cycles=cycles,eps=eps,couplings=couplings,initial=initial,signs=signs,local=local,global_m=glob,site_q=siteq,q=q,q_global=qg,entropy=entropy,norm_error=norm_error)
