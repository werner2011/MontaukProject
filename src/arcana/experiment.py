"""Reproducible exploratory experiments."""
from pathlib import Path
import csv,json,platform
import numpy as np
import scipy,networkx,plotly
from . import __version__, neural, quantum, classical
from .metrics import paired_summary,pca_fit


def run(out, seed=42, quick=False, matrix=None):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    reps=8 if quick else 24; cycles=64 if quick else 128
    sizes=[4,6] if quick else [4,6,8]; eps=np.linspace(0,.24,7 if quick else 13); js=np.linspace(0,1.5,4 if quick else 6)
    sc=neural.connectome(matrix); nr=neural.simulate(sc,reps=16 if quick else 64,seed=seed+11)
    nr0=neural.simulate(sc,reps=16 if quick else 64,seed=seed+11,gain=0.)
    eidx=int(np.argmin(abs(eps-.08))); jidx=int(np.argmin(abs(js-1.2)))
    qs=[]
    for n in sizes:
        q=quantum.sweep(n,cycles,reps,eps,js,seed+100+n); qs.append(q)
        np.savez_compressed(out/f'quantum_n{n}.npz',**q)
    cr=classical.sweep(24,cycles,reps,eps,np.linspace(0,.8,5),seed+202)
    cc=classical.sweep(24,cycles,reps,eps,[0],seed+202,coupling=0.)
    cp=classical.sweep(24,cycles,reps,eps,[.6],seed+202,coupling=0.)
    np.savez_compressed(out/'classical_pin_only.npz',**cp)
    np.savez_compressed(out/'classical.npz',**cr); np.savez_compressed(out/'classical_control.npz',**cc)
    np.savez_compressed(out/'neural.npz',**nr,regions=np.asarray(neural.REGIONS),conditions=np.asarray(neural.NAMES)); np.savetxt(out/'connectome.csv',sc,delimiter=',')
    ind=nr['index'][:,:,nr['active']].mean(-1); split=nr['split']
    nstats=paired_summary(ind[2,split:],ind[4,split:]); nstats['conditions']={k:float(v[split:].mean()) for k,v in zip(neural.NAMES,ind)}
    ind0=nr0['index'][:,:,nr0['active']].mean(-1)
    nstats['gain_zero_contrast']=paired_summary(ind0[2,split:],ind0[4,split:])
    nstats['gain_interaction']=paired_summary(ind[2,split:]-ind[4,split:],ind0[2,split:]-ind0[4,split:])
    np.savez_compressed(out/'neural_gain_zero_scores.npz',index_mean=ind0,split=split)
    nstats['pca_train_variance3']=float(nr['pca_variance'][:3].sum())
    center,v,_=pca_fit(nr['states'][:,:split].reshape(-1,10)); test=nr['states'][:,split:].reshape(-1,10)-center
    nstats['pca_test_reconstruction_fraction']=float(1-np.sum((test-test@v[:3].T@v[:3])**2)/np.sum(test**2))
    qstats={}
    for q in qs:
        n=q['n']; a=q['q'][jidx,eidx]; b=q['q'][0,eidx]; g=q['q_global'][jidx,eidx]; bal=q['signs'].sum(-1)==0
        qstats[str(n)]={'interaction_vs_control':paired_summary(a,b),'local_vs_global':paired_summary(a,g),'balanced_count':int(bal.sum()),'balanced_local_mean':float(a[bal].mean()) if bal.any() else None,'balanced_global_mean':float(g[bal].mean()) if bal.any() else None,'perfect_pulse_q_min':float(q['q'][:,0].min()),'norm_error':q['norm_error']}
    cstats=paired_summary(cr['q'][3,eidx],cc['q'][0,eidx]); cstats['pin']=float(cr['pins'][3]); cstats['coupling']=.12
    cstats['pin_only']=float(cp['q'][0,eidx].mean()); cstats['coupling_only']=float(cr['q'][0,eidx].mean())
    # Independent seed at the fixed target parameters: not a search over a second grid.
    confirm=quantum.sweep(sizes[-1],cycles,reps,[eps[eidx]],[0,js[jidx]],seed+5000)
    confirm_stats=paired_summary(confirm['q'][1,0],confirm['q'][0,0]); np.savez_compressed(out/'quantum_replication.npz',**confirm)
    meta={'version':__version__,'seed':seed,'quick':quick,'cycles':cycles,'quantum_reps':reps,'neural_reps':int(ind.shape[1]),'sizes':sizes,'epsilon':float(eps[eidx]),'J':float(js[jidx]),'environment':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'networkx':networkx.__version__,'plotly':plotly.__version__},'connectome':'synthetic' if matrix is None else 'user supplied (not validated anatomically)','neural':nstats,'quantum':qstats,'classical':cstats,'independent_seed_quantum':confirm_stats}
    (out/'summary.json').write_text(json.dumps(meta,indent=2,allow_nan=False),encoding='utf-8')
    with (out/'quantum_sweep.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['n','J','epsilon','replicate','initial_bitstring','Q_local','Q_global','entropy_bits'])
        for q in qs:
            for i,j in enumerate(js):
                for k,e in enumerate(eps):
                    for r in range(reps): w.writerow([q['n'],j,e,r,int(q['initial'][r]),q['q'][i,k,r],q['q_global'][i,k,r],q['entropy'][i,k,r]])
    with (out/'neural_scores.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['condition','replicate','split','mean_index'])
        for k,name in enumerate(neural.NAMES):
            for r in range(ind.shape[1]):w.writerow([name,r,'train' if r<split else 'test',ind[k,r]])
    from .dashboard import render
    render(out/'index.html',nr,qs,cr,cc,meta)
    return meta
