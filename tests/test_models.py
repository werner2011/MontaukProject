import numpy as np
import pytest
from scipy.linalg import expm
from arcana import neural, quantum, classical
from arcana.metrics import order2, paired_summary, pca_fit


def test_order2_exact():
    assert order2((-1.)**np.arange(20)) == 1
    assert order2(np.ones(20)) == 0
    with pytest.raises(ValueError): order2(np.ones(7))


def test_bootstrap_paired():
    s=paired_summary(np.arange(10)+.25,np.arange(10))
    assert s['difference']==.25 and s['ci95']==[.25,.25]


def test_connectome_validation(tmp_path):
    sc=neural.connectome(); assert np.allclose(sc,sc.T)
    p=tmp_path/'bad.csv'; np.savetxt(p,np.eye(10),delimiter=',')
    with pytest.raises(ValueError): neural.connectome(p)


def test_neural_reproducible_and_matched():
    sc=neural.connectome(); a=neural.simulate(sc,reps=4,seed=5,duration=10,dt=.2); b=neural.simulate(sc,reps=4,seed=5,duration=10,dt=.2)
    assert np.array_equal(a['states'],b['states'])
    assert np.allclose(np.sort(a['drive'][2],axis=-1),np.sort(a['drive'][4],axis=-1))
    assert a['states'].min()>=0 and a['states'].max()<=1
    center,v,_=pca_fit(a['states'][:,:2].reshape(-1,10)); assert np.allclose(a['projection'],(a['states']-center)@v[:3].T)


def test_neural_step_convergence():
    sc=neural.connectome();a=neural.simulate(sc,reps=4,seed=10,duration=10,dt=.1);b=neural.simulate(sc,reps=4,seed=10,duration=10,dt=.05)
    assert np.max(abs(a['states']-b['states'][:,:,::2]))<2e-5


def test_perfect_pulse_and_balanced_states():
    q=quantum.sweep(4,16,24,[0],[0,1.2],9)
    assert np.allclose(q['q'],1,atol=1e-12)
    assert np.allclose(q['q_global'],abs(q['signs'].mean(-1)),atol=1e-12)
    assert np.allclose(q['entropy'],0,atol=1e-10)
    assert q['norm_error']<1e-10


def test_quantum_dense_reference():
    n=3;cycles=12;reps=2;eps=.13;coupling=.91;seed=4
    q=quantum.sweep(n,cycles,reps,[eps],[coupling],seed)
    rng=np.random.default_rng(seed); h=rng.uniform(-np.pi,np.pi,(reps,n)); j=rng.uniform(.7,1.3,(reps,n-1)); initial=rng.integers(2**n,size=reps)
    dim=2**n; z=1-2*((np.arange(dim)[:,None]>>np.arange(n))&1)
    xsum=sum(np.eye(dim)[np.arange(dim)^(1<<i)] for i in range(n)); pulse=expm(-1j*np.pi*(1-eps)/2*xsum)
    for r in range(reps):
        energy=z@h[r]+coupling*(z[:,:-1]*z[:,1:])@j[r]
        u=np.diag(np.exp(-1j*energy))@pulse;psi=np.eye(dim,dtype=complex)[:,initial[r]]
        for k in range(cycles):
            psi=u@psi;mag=abs(psi)**2@z
            assert np.allclose(q['local'][0,0,r,k],np.mean(mag*z[initial[r]]),atol=1e-12)
            assert np.allclose(q['global_m'][0,0,r,k],mag.mean(),atol=1e-12)


def test_classical_perfect_flip():
    # With real model offsets the unpinned oscillator drifts; pinned case is stable here.
    a=classical.sweep(24,64,8,[.08],[.6],3,coupling=0.)
    b=classical.sweep(24,64,8,[.08],[0],3,coupling=0.)
    assert a['q'].mean()>.95 and b['q'].mean()<.2


def test_pipeline(tmp_path):
    from arcana.experiment import run
    import re,json
    m=run(tmp_path,seed=42,quick=True)
    text = (tmp_path / 'index.html').read_text(encoding="utf-8")
    ids = re.findall(r'id="(fig\d+)"', text)
    assert len(ids)==len(set(ids))==16
    assert m['quantum']['6']['norm_error']<1e-9
    assert json.loads((tmp_path/'summary.json').read_text())['quick']
    assert np.load(tmp_path/'quantum_n6.npz',allow_pickle=False)['q'].shape[-1]==8
