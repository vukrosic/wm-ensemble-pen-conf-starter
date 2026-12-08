# Open questions

Each run takes 2-9 s on one CPU thread. Base command: `python3 testbed/wm.py --task push --rand_frac 0 --ens 5 --pen 0.5 --tag NAME --out runs/ideas.jsonl` (add `--ep_set 1` for the second episode set).

1. **Why random logs fail.** Log the share of chosen plans whose disk moves at all with `--pen 0.5` on `--rand_frac 1`; if the penalty forbids contact, the failure is about rare goal-reaching pushes.
2. **Penalty on the path.** Penalise the mean spread over all 5 predicted blocks instead of the final state only (edit `predict()`), and compare the best weight band.
3. **Other planners.** `--planner cem --K 64 --iters 4` and `--planner mppi`: iterative planners search harder and may need a larger weight.
4. **Adaptive weight.** Set the weight so that the chosen plan's spread stays at the median spread of the training data; does one rule work on every log?
5. **Ensemble diversity.** Train members on bootstrap resamples of the log; does more diversity move the best weight?
6. **Bigger search.** `--ens 2 --K 2048 --episodes 48` on expert logs: does the penalty gain finally grow with search size?
