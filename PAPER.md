# A Disagreement Penalty Helps World-Model Planning Only on Expert-Only Data

## Abstract

Offline model-based methods such as MOPP (Zhan et al. 2021) and MOPO penalise plans on which an ensemble of world models disagrees. We ask when it pays off for model predictive control from logged data, in 324 runs (under 9 s each) on two small pushing tasks. With logs from a noisy expert only, a penalty weight between 0.3 and 1 raises planning success by 0.07 on push and 0.11 on wind over the better of a single model and a plain ensemble, and by 0.12 on push with only 60 expert trajectories. Once a quarter or more of the log comes from random actions, the gain disappears (−0.05 to −0.01), and with random-action logs alone the penalty drops push success from 0.27 to 0.02. Two ensemble members do about as well as five. The penalty always shrinks the gap between the true and predicted cost of the chosen plan, by up to four times, but success peaks while the gap is still 40-90% of its unpenalised size, so closing the gap is not the goal.

![](figs/fig1_main.png)

**Figure 1.** (a) Success gain from the disagreement penalty (mean over weights 0.3, 0.5 and 1, five members) over the better of a single model and the plain five-member ensemble, against the share of random-action trajectories in the 300-trajectory log. (b) Success on push against the penalty weight for three logs; the dash-dot line is a single model on the expert-only log. 192 test episodes per point.

## 1 Introduction

A world model learned from logged data is accurate where the log has data and wrong elsewhere. A planner that searches over many action sequences inside the model will find sequences that look good only because the model is wrong there. Offline model-based methods counter this with pessimism: train an ensemble of models and add their disagreement to the cost, so plans that leave the data are avoided (Yu et al. 2020; Kidambi et al. 2020; Zhan et al. 2021). Lu et al. (2021) showed that the penalty weight and ensemble size interact strongly in such methods and that tuned values differ from the published defaults.

We study the plainest form of the question with model predictive control, where the penalty acts directly on the plan cost: how many members and how strong a penalty does planning from logs need, and on which logs? Our tasks are small enough to sweep the penalty weight, the ensemble size, the share of random actions in the log, the log size and the search size in 324 runs of under 9 s each.

Contributions. (1) The penalty helps only when the log comes from a narrow, competent policy: it adds 0.06 to 0.12 success on expert-only logs and nothing or less from a 25% random share on. (2) Its best weight band (0.3 to 1) is the same on both tasks, and two members are enough. (3) The penalty steadily shrinks the exploitation gap between the predicted and true cost of the chosen plan, but the best success comes while 40-90% of the unpenalised gap remains; stronger penalties close the gap and lose success.

## 2 Setup

Tasks (`testbed/world.py`). push: a dot pushes a disk to a goal on a unit table. wind: the same, but the disk also drifts around the table's centre. The state has 4 numbers. An action is 2 numbers held for 5 environment steps (one block). An episode lasts 14 blocks and succeeds if the disk ends within 0.06 of the goal.

Logs. 300 trajectories of 24 blocks (60 in the small logs). A share of them, the random share, uses smooth random actions; the rest comes from a scripted expert with action noise 0.3 heading to random targets. Random shares: 0, 0.25, 0.5, 0.75 and 1.

World models (`testbed/wm.py`). An ensemble of E MLPs (2 hidden layers of width 128) predicts the normalised change of the state over one block. Members differ only in their initialisation and their minibatches; each trains for 1,500 Adam steps of batch 256 with a cosine schedule.

Planner. Random shooting: K = 256 random plans of 5 blocks, run through every member. A plan's cost is the true task cost of the ensemble-mean final state plus half the mean cost along the path, plus the penalty weight times the disagreement: the members' standard deviation of the final predicted state, in units of the training data's per-dimension change scale. The first block of the cheapest plan is run, and the search repeats every block.

Measurements. Success over 192 report episodes (two disjoint sets of 96; the binomial standard deviation near 0.5 is 0.036). The exploitation gap is the true cost of the chosen plan, rolled out in the real task, minus its predicted cost, averaged over all decisions. Runs over 10 s would be dropped; the slowest took 8.4 s.

## 3 Results

| Planner | push expert | push 60 expert | push half random | push random | wind expert | wind 60 expert | wind half random | wind random |
|---|---|---|---|---|---|---|---|---|
| 1. single model (Nagabandi et al. 2018) | 0.599 | 0.396 | **0.672** | **0.266** | 0.339 | 0.255 | 0.359 | **0.094** |
| 2. ensemble mean (Chua et al. 2018) | 0.672 | 0.385 | 0.578 | 0.161 | 0.370 | 0.339 | 0.281 | **0.104** |
| 3. random member per plan (Chua et al. 2018) | 0.562 | 0.240 | 0.604 | | 0.302 | 0.255 | 0.375 | |
| 4. worst member (Kidambi et al. 2020) | 0.734 | 0.443 | 0.625 | | 0.396 | **0.411** | **0.401** | |
| 5. disagreement penalty 0.5 (Zhan et al. 2021) | **0.760** | 0.500 | 0.630 | 0.010 | 0.469 | 0.385 | 0.375 | 0.078 |
| penalty 0.3 | **0.755** | **0.516** | **0.688** | 0.036 | 0.474 | 0.391 | 0.312 | 0.073 |
| penalty 1 | 0.714 | **0.536** | 0.609 | 0.000 | **0.495** | **0.406** | 0.354 | 0.083 |
| penalty 3 | 0.547 | 0.354 | 0.328 | | 0.286 | 0.292 | 0.276 | |

**Table 1.** Planning success (192 episodes) of the five baselines and of other penalty weights, all with five members except row 1. Columns are the logs: 300 expert trajectories, 60 expert trajectories, 300 trajectories with half random actions, 300 random-action trajectories. Bold marks the best value and those within 0.02 of it.

### 3.1 The penalty pays only on expert-only logs

On the push expert-only log every penalty weight from 0.1 to 1 beats both the single model and the plain ensemble (Figure 1b). Averaged over weights 0.3, 0.5 and 1, the gain over the better plain planner is +0.071 on push (0.743 against 0.672), +0.109 on wind (0.479 against 0.370), +0.122 with 60 expert trajectories on push (0.517 against 0.396) and +0.056 on wind (0.394 against 0.339). With a random share of 0.25 the gain is −0.007 on push and −0.031 on wind; at 0.5 it is −0.030 and −0.012; at 0.75, −0.052 and −0.038 (Figure 1a). On random-action logs alone the penalty removes almost all success on push: 0.016 against 0.266 for the single model.

A quarter of random-action data does about as much as the penalty: a single model trained on the 25% random log reaches 0.729 on push and 0.448 on wind, close to the penalised ensemble on the expert-only log (0.743 and 0.479). The penalty is a substitute for coverage, not an addition to it.

### 3.2 Weight band and ensemble size

The useful weights are the same on both tasks: 0.3 to 1 in units of the change scale. A weight of 2 already loses on half-random logs (push 0.484 against 0.672 for a single model), and 3 loses everywhere. At weight 0.5, two members do about as well as five: 2, 3 and 5 members score 0.714, 0.734 and 0.760 on push expert and 0.464, 0.448 and 0.469 on wind expert. Over all eight logs of Table 1's sweep, 2 and 5 members differ by at most 0.11, and the largest difference favours 2 members (push half random, 0.740 against 0.630). The plain five-member mean without a penalty is no better than a single model and is worse on half-random push (0.578 against 0.672). Planning against the worst member, a penalty with no weight to tune, recovers part of the expert-log gain (0.734 on push, 0.396 on wind).

### 3.3 Closing the exploitation gap is not the goal

Without a penalty the chosen plan's true cost exceeds its predicted cost by 0.072 to 0.139, largest for the 60-trajectory logs. Each step up in penalty weight shrinks this gap, down to 0.024 to 0.032 at weight 3 (Figure 2a). Success, however, peaks at weights 0.1 to 1, where the gap is still 0.05 to 0.09, 40% to 90% of its unpenalised value. Beyond that success falls while the gap keeps shrinking. The penalty also helps at every search size we tried with two members (Figure 2b): +0.02 to +0.10 at 64, 256 and 1,024 plans per decision on the expert logs, with no clear growth with search size, although the unpenalised gap grows slightly with search size (0.064 to 0.096 on half-random push).

Disagreement does track model error: the rank correlation between a plan's member spread and the model's error on that plan's cost is 0.16 to 0.33 on expert-only logs and 0.46 on the push random-action log, the highest of all logs. The penalty fails on random logs even though disagreement flags errors best there.

## 4 Related work

Pessimism through ensemble disagreement is the core of MOPO (Yu et al. 2020), MOReL (Kidambi et al. 2020) and, for offline planning, MOPP (Zhan et al. 2021); MBOP (Argenson and Dulac-Arnold 2020) plans from logs with an ensemble but without a penalty. Lu et al. (2021) compared penalty types and showed that the penalty weight, ensemble size and rollout length interact and should be tuned. PETS (Chua et al. 2018) introduced ensembles with sampled members for planning, and Nagabandi et al. (2018) the random-shooting MPC we use. We found no published sweep of the penalty against the share of expert data in the log; our tasks are far smaller than D4RL, and we plan with MPC rather than train a policy inside the model.

## 5 Limits and open questions

Two 4-number-state tasks, MLP members of 18k parameters, random shooting, 192 episodes per setting, CPU only. Differences under 0.05 are within about 1.4 standard deviations. With two members the penalty also lifted the half-random push log at 256 plans (0.625 to 0.740), so the null result on mixed logs is less firm than the expert-log gain. We do not yet know why the penalty fails on random logs while disagreement tracks error best there; one guess is that goal-reaching pushes are rare in random data, so the penalty forbids exactly the plans that succeed. `direction/IDEAS.md` lists next runs: penalties on the path rather than the final state, CEM and MPPI, and an adaptive weight.

## References

- Zhan, X., Zhu, X., and Xu, H. Model-based offline planning with trajectory pruning. arXiv:2105.07351, 2021.
- Yu, T., Thomas, G., Yu, L., Ermon, S., Zou, J., Levine, S., Finn, C., and Ma, T. MOPO: Model-based offline policy optimization. arXiv:2005.13239, 2020.
- Kidambi, R., Rajeswaran, A., Netrapalli, P., and Joachims, T. MOReL: Model-based offline reinforcement learning. arXiv:2005.05951, 2020.
- Lu, C., Ball, P. J., Parker-Holder, J., Osborne, M. A., and Roberts, S. J. Revisiting design choices in offline model-based reinforcement learning. arXiv:2110.04135, 2021.
- Chua, K., Calandra, R., McAllister, R., and Levine, S. Deep reinforcement learning in a handful of trials using probabilistic dynamics models. arXiv:1805.12114, 2018.
- Nagabandi, A., Kahn, G., Fearing, R. S., and Levine, S. Neural network dynamics for model-based deep reinforcement learning with model-free fine-tuning. arXiv:1708.02596, 2018.
- Argenson, A. and Dulac-Arnold, G. Model-based offline planning. arXiv:2008.05556, 2020.
- Kingma, D. P. and Ba, J. Adam: A method for stochastic optimization. arXiv:1412.6980, 2014.

## Appendix A: Exploitation gap and search size

![](figs/fig2_gap.png)

**Figure 2.** (a) Success against the exploitation gap for penalty weights 0, 0.1, 0.3, 0.5, 1, 2 and 3 (right to left along each line), five members. (b) Gain from penalty 0.5 with two members at 64, 256 and 1,024 random plans per decision on push.
