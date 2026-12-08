# Closest published work

Closest paper: Zhan et al. 2021, arXiv id: 2105.07351 (MOPP: model-based offline planning with trajectory pruning): MPC from offline data that prunes sampled trajectories whose ensemble uncertainty is high; evaluated on D4RL with fixed pruning settings.

Gap this starter takes: Zhan et al. and Lu et al. 2021 (arXiv 2110.04135, penalty choices and hyperparameters in offline model-based RL) tune or compare penalties per dataset; nobody sweeps the penalty weight against the share of expert versus random data in the log for MPC and reports where the penalty helps, where it hurts, and how the exploitation gap moves. Also close: Yu et al. 2020 (arXiv 2005.13239, MOPO), Kidambi et al. 2020 (arXiv 2005.05951, MOReL), Argenson and Dulac-Arnold 2020 (arXiv 2008.05556, MBOP), arXiv 2604.08958 (WOMBET, ensemble-penalised MPC), arXiv 2506.06261 (Reflect-then-Plan).

Verdict: PARTLY KNOWN. Disagreement penalties for offline planning are known; the data-mix dependence (helps only on expert-only logs, hurts on random logs) and the gap-versus-success trade-off are not measured.
