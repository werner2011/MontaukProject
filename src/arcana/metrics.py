"""Shared diagnostics; no metric here is a consciousness or love measurement."""
import numpy as np


def order2(signal, start=0):
    """Absolute signed projection at half the drive frequency; last axis is cycle index."""
    x = np.asarray(signal, float)
    if start < 0 or start >= x.shape[-1] or (x.shape[-1]-start) % 2:
        raise ValueError('Use a nonempty even-length observation window')
    return np.abs(np.mean(x[..., start:] * (-1.)**np.arange(start, x.shape[-1]), axis=-1))


def paired_summary(a, b, seed=902, draws=4000):
    """Paired Monte Carlo units, not time points. Percentile bootstrap, descriptive only."""
    a,b=np.asarray(a,float),np.asarray(b,float)
    if a.shape != b.shape or a.ndim != 1 or len(a)<2 or not np.isfinite(a-b).all():
        raise ValueError('Need equally sized finite paired vectors')
    d=a-b; rng=np.random.default_rng(seed)
    boot=d[rng.integers(0,len(d),(draws,len(d)))].mean(axis=1)
    return {'n':len(d),'mean_a':float(a.mean()),'mean_b':float(b.mean()),'difference':float(d.mean()),'ci95':np.quantile(boot,[.025,.975]).tolist()}


def pca_fit(x):
    center=x.mean(axis=0); _,s,v=np.linalg.svd(x-center,full_matrices=False)
    return center,v,s*s/max(np.sum(s*s),1e-30)
