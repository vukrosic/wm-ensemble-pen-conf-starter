# Baselines: 5 ways to plan with one or several world models

All use `testbed/wm.py` with random shooting (256 plans of 5 blocks, replanning every block) and the same plan cost; rows 2-5 use 5 members. Success over 192 episodes (Table 1 of the paper):

| # | Baseline | Flags | Source | push expert | push half random | wind expert | wind half random |
|---|---|---|---|---|---|---|---|
| 1 | Single model | `--ens 1` | Nagabandi et al. 2018, arXiv:1708.02596 | 0.599 | 0.672 | 0.339 | 0.359 |
| 2 | Ensemble mean | `--ens 5` | Chua et al. 2018, arXiv:1805.12114 | 0.672 | 0.578 | 0.370 | 0.281 |
| 3 | Random member per plan (PETS-style sampling) | `--ens 5 --ens_use rand` | Chua et al. 2018, arXiv:1805.12114 | 0.562 | 0.604 | 0.302 | 0.375 |
| 4 | Worst member (pessimistic) | `--ens 5 --ens_use worst` | Kidambi et al. 2020, arXiv:2005.05951 | 0.734 | 0.625 | 0.396 | 0.401 |
| 5 | Disagreement penalty, weight 0.5 | `--ens 5 --pen 0.5` | Zhan et al. 2021, arXiv:2105.07351 | 0.760 | 0.630 | 0.469 | 0.375 |

Logs: 300 trajectories; "expert" = noisy expert only (`--rand_frac 0`), "half random" = `--rand_frac 0.5`.
