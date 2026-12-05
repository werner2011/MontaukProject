# Exploratory benchmark results

Default seed 42, 128 cycles, 24 disorder/product-state realizations per grid cell, 64 synthetic neural realizations. Full exact values are in `results/summary.json`.

## A. Affective contrast and recurrence

| Condition | Mean L, held-out model realizations |
| --- | ---: |
| Neutral | 0.277756 |
| Reward | 0.426367 |
| Affiliation | 0.653132 |
| Threat | 0.252246 |
| Permuted affiliation | 0.527240 |

Full network affiliation-minus-permutation = 0.125893, paired bootstrap 95% interval [0.109268, 0.141278]. At gain zero it is 0.072980 [0.063859, 0.081440]. Difference of contrasts = 0.052913 [0.044610, 0.060761]. Thus a substantial part of the contrast survives without the network. The remainder is a recurrence-dependent effect of this specified model, not an estimate of a biological mechanism. The training PCA captures 93.25% of variance in three components; held-out reconstruction fraction is 93.32%.

## B. Local/global diagnostic disagreement

At epsilon=0.08, J=1.2 compared with J=0:

| N | Interacting local Q2 | J=0 local Q2 | Interacting global Q2 | Paired interaction effect (95% interval) |
| ---: | ---: | ---: | ---: | --- |
| 4 | 0.62084 | 0.10583 | 0.26393 | 0.51501 [0.42133, 0.60387] |
| 6 | 0.79857 | 0.06871 | 0.34008 | 0.72985 [0.66140, 0.79099] |
| 8 | 0.81731 | 0.07749 | 0.26793 | 0.73982 [0.69659, 0.78336] |

Five balanced N=8 initial states give mean local Q2=0.83635 and global Q2=0.06623. Small subgroup, descriptive only. The N=8 independent-seed check gives 0.77371 vs 0.05963 (difference 0.71408, interval [0.65689, 0.77239]). Maximum state-vector norm error across the main grid is approximately 1.15e-13. A perfect pulse yields local Q2=1 even without interactions, so high Q2 alone is insufficient to identify a time-crystalline phase.

## C. Classical mechanism control

At epsilon=0.08: neither pinning nor coupling 0.01039; coupling only 0.06627; pinning only 0.99941; both 0.99939. Explicit twofold pinning almost entirely explains the robust response in this toy map. This is a useful negative control against assigning quantum or collective significance to a subharmonic peak alone.

## Interpretation

Local correlations and the ambiguity of subharmonics are well-known physics. We do not claim priority, new matter phases, biological time crystals, discovery of a love dimension, evidence of supernatural phenomena or a validated model of consciousness. This release's contribution is an integrated numerical demonstration with matched controls, a held-out projection and a reusable visualization/reporting workflow. See METHODS for assumptions and further work.
