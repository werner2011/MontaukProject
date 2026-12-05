# Methods and assumptions

All quantities are dimensionless model units unless explicitly noted. The models are independent; using the same diagnostic in different systems is not a physical identification.

## 1. Synthetic affective network

The region order is `VTA, NAcc, Pallidum, Amygdala, mPFC, Insula, ACC, PCC, Hippocampus, TPJ`. Region labels are mnemonic, not a validated atlas or a biophysical parcellation. The structural graph is authored. Each realization multiplies the symmetric graph by a symmetrized lognormal weight factor, introduces a few authored negative effective edges, then normalizes by its maximum absolute row sum. Bias, time constants and periodic fluctuations vary across realizations. No neurotransmitter levels or empirical imaging signals are modeled.

For condition c, realization r and node i:

```
tau_i dx_i/dt = -x_i + sigmoid(b_i + g sum_j W_ij x_j + a e(t) I_ci + eta_i(t))
e(t) = sigmoid(65(t/D - 0.20)) sigmoid(65(0.65 - t/D))
```

The default parameters are D=60, dt=0.1, gain g=3, intensity a=1; classical fourth-order Runge–Kutta integrates all realizations in parallel. The five conditions are neutral, nonsocial reward, affiliation, threat and a per-realization permutation of affiliation. The permuted condition preserves the exact multiset, L1/L2 norms and total signed drive, but not region assignments. Every condition uses the same underlying network, bias, initial state and fluctuations within each replicate. Gain zero removes recurrent network coupling while preserving all other inputs.

Authored readout:

```
R = mean(x[VTA, NAcc, Pallidum])
B = mean(x[Pallidum, mPFC, ACC, PCC, Hippocampus, TPJ])
S = .5(1 - x[Amygdala]) + .25 x[mPFC] + .25 x[ACC]
L = (R B S)^(1/3)
```

This is not a validated love scale, a measurement of emotional intensity, or a latent psychological construct. The region assignments and drive profiles favor the affiliation condition by design. The gain-zero contrast makes that confound explicit. The difference of contrasts measures how recurrence modifies that authored contrast, not the causal contribution of real neural circuits.

Scores are averaged over 40–60% of the simulation duration. The first 32 realizations fit a three-component PCA by SVD, without labels. The remainder are projected using the training mean and basis. The reported held-out reconstruction fraction is 1 minus squared reconstruction error divided by total squared deviation from the training mean; it is not the usual in-sample explained variance ratio. The contrast is computed on held-out realizations but does not depend on PCA.

## 2. Exact finite Floquet chain

N=4,6,8 spin-1/2 sites; open boundary conditions; normalized initial computational-basis product states sampled uniformly. The period is the time unit and hbar=1. Each cycle applies

```
U = exp[-i (sum_i J_i Z_i Z_(i+1) + sum_i h_i Z_i)]
    exp[-i pi(1-epsilon)/2 sum_i X_i]
J_i = J * uniform(0.7,1.3)
h_i ~ uniform(-pi,pi)
```

The bitwise update applies each single-qubit X rotation exactly as a pairwise amplitude rotation and then the diagonal phase. No Trotter approximation is made to this defined split-step Floquet operator. The choice of drive is itself a model approximation. Random fields, bond multipliers and initial states are held fixed over the J and epsilon grid for each realization. N-specific seeds differ; estimates across sizes are not paired. The late window is cycles 65–128 of the default run. Norm conservation is checked at every step. Tests compare all time points against a dense SciPy matrix exponential for N=3.

For each state, let s_i be its initial Z eigenvalue, m_i(k) its evolving Z expectation. Two observables:

```
C(k) = (1/N) sum_i s_i m_i(k)  # initial-state-aligned local memory
M(k) = (1/N) sum_i m_i(k)      # global magnetization
Q2[A] = abs(mean_{k in late window} ((-1)^k A(k)))
```

Q2 is a finite-window projection at half the drive frequency. It does not show spontaneous symmetry breaking by itself. A perfect pulse flips all spins even at J=0 and gives Q2[C]=1. For a balanced initial product state, M can cancel even when C has strong order. The exact ideal-pulse relationship Q2[M]=|M(0)| illustrates the diagnostic blind spot analytically. We use initial-state-aligned local memory, not a connected autocorrelation measured in real time series. Site-specific Q2 values are saved separately.

Entropy at the final cycle is S=-sum p log2(p), with p from squared singular values of the pure-state coefficient matrix across a contiguous bipartition. This is a genuine pure-state entanglement diagnostic, but not a consciousness measure. No environmental decoherence, eigenstate pairing analysis, long-range correlation scaling or thermodynamic-limit extrapolation is included.

## 3. Classical counterexample

A kicked-angle system has n=24 oscillators, initialized at 0 or pi; each has a fixed Gaussian offset and a fresh Gaussian noise per cycle. The update is

```
phi_i = theta_i + pi(1-epsilon) + offset_i + noise_i(k)
z2 = mean(exp(2i phi_i))
theta_i' = wrap(phi_i - p sin(2 phi_i) + K Im(z2 exp(-2i (phi_i - p sin(2 phi_i)))))
```

The pinning step is applied before the coupling step; the mean field uses pre-pinning angles. The twofold symmetry is explicit, not inferred. This is a discrete phenomenological map, not a Hamiltonian quantum system or a physiological neuronal oscillator. We compare neither mechanism, coupling only, pinning only and both at fixed epsilon. The same Q2 diagnostic applies to signed cos(theta) memory; large Q2 here demonstrates lack of quantum specificity of the diagnostic. The noise draws and initial signs are held fixed across matched conditions. Coupling=0.12, noise standard deviation=0.035, offset standard deviation=0.035; target pinning=0.6. The pin-only control shows that strong Q2 in this model does not require collective coupling.

## 4. Inference and reproducibility

The comparison at epsilon=0.08 and J=1.2 is fixed in source for the default grid (quick mode uses nearest grid value). This is an exploratory benchmark, not a preregistered or confirmatory study. The independent-seed replication repeats only the fixed comparison (default seed+5000) rather than searching a second grid. Paired bootstrap percentile intervals use 4,000 resamples of replicate differences with a fixed bootstrap seed. They describe Monte Carlo uncertainty conditional on this toy generator, not population-level uncertainty, biological confidence intervals, or multiplicity-adjusted inference. Time points are not treated as independent replicates. No p-values or claims of universal behavior are made.

Run parameters, software versions, raw arrays and per-replicate summary CSVs are exported. Floating-point results may vary slightly across platforms. The dashboard reflects the default seed's actual results.

## 5. Data interface

- `neural.npz`: `states[condition, realization, time, node]`, `coord[...,3]`, `index[condition, realization, time]`, `projection[...,3]`, `drive`, `active`, `split`, `sc`, `t`, `pca_variance`, `regions`, `conditions`.
- `neural_gain_zero_scores.npz`: `index_mean[condition,realization]`, `split`.
- `quantum_nN.npz`: `local`, `global_m` shape `[J, epsilon, replicate, cycle]`; `q`, `q_global`, `entropy` shape `[J, epsilon, replicate]`; `site_q[...,site]`, `signs[replicate,site]`, `initial`, grid metadata and norm error.
- `classical*.npz`: `local`, `global_m`, `q`, `q_global` with pinning as first axis. `quantum_replication.npz` has two J values and one epsilon.

## 6. Next research steps

Use independent, openly licensed real fMRI/EEG data and participant-level validation, preregistered affective contrasts and nuisance controls before making neuroscience claims. A tractography matrix is not an effective directed network; calibrate mapping and hemodynamic forward models. For temporal-order physics, add eigenphase pi-pairing, eigenstate correlators, long-time scaling, disorder/noise controls and larger systems (tensor networks). To test a cross-domain analogy, define common observables prospectively and construct a validated periodically driven neural population model; this release intentionally does not insert a quantum or emotional coupling by fiat.
