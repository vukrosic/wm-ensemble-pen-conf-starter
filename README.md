<!-- starter-top:start -->
# A Disagreement Penalty Helps World-Model Planning Only on Expert-Only Data

**Paper starter** · World models for planning · no GPU needed · reproduce check: 12 runs of about 10 s each on a laptop CPU

![Main result](figs/fig1_main.png)

**Question:** How many ensemble members and how strong a disagreement penalty does model-based planning from logged data need?

**Result:** A penalty weight of 0.3-1 with two or more members adds 0.06-0.12 success on expert-only logs and nothing or less once a quarter of the log is random actions; on random-only logs it destroys success.

[Read the paper (PDF)](PAPER.pdf) · [Next experiments](direction/IDEAS.md) · [Closest papers](direction/LITERATURE.md) · [Baselines](baselines/README.md)

## Take this starter

Click **Fork** at the top right. The copy is yours to run, change and write up. [See who else is working on it](https://github.com/vukrosic/wm-ensemble-pen-conf-starter/forks).

## Start in 60 seconds

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/vukrosic/wm-ensemble-pen-conf-starter?quickstart=1)

This opens the repo in your browser with everything installed. Then run `./reproduce.sh` in the terminal.

On your own computer:

```bash
git clone https://github.com/vukrosic/wm-ensemble-pen-conf-starter
cd wm-ensemble-pen-conf-starter
pip install -r requirements.txt
./reproduce.sh
```

## Your first experiment

Each run takes 2-9 s on one CPU thread. Base command: `python3 testbed/wm.py --task push --rand_frac 0 --ens 5 --pen 0.5 --tag NAME --out runs/ideas.jsonl` (add `--ep_set 1` for the second episode set).

**Why random logs fail.** Log the share of chosen plans whose disk moves at all with `--pen 0.5` on `--rand_frac 1`; if the penalty forbids contact, the failure is about rare goal-reaching pushes.

Write down which result you expect before you run it. More questions: [direction/IDEAS.md](direction/IDEAS.md).

## Paste this into your AI

```text
I am working on the research starter in this repo: "A Disagreement Penalty Helps World-Model Planning Only on Expert-Only Data".
1. Read README.md, PAPER.md, direction/DIRECTION.md and direction/IDEAS.md.
2. Run ./reproduce.sh and check that every run matches its expected result. If one does not, stop and tell me.
3. Explain the main result to me in 3 plain sentences and show the main table.
4. Take question 1 from direction/IDEAS.md. Before running anything, write down which result would support it and which would reject it.
5. Run it on CPU, each run 10 seconds or less. Save the rows to runs/ideas.jsonl. Do not change the settings that grid.jsonl uses.
6. Show me the new numbers next to the paper's numbers in one table, and tell me in one sentence what we learned.
```

## About this starter

<!-- starter-top:end -->
Planning from logged data with an ensemble of world models and a penalty on member disagreement raises success by 0.06-0.12 when the log comes from a noisy expert only. Once a quarter or more of the log is random actions the gain is gone, and with random-action logs alone the penalty drops push success from 0.27 to 0.02. Weights 0.3-1 work on both tasks, and two members do about as well as five. Paper: `PAPER.pdf` (source `PAPER.md`).

Simple one sentence explanation: punishing plans where your world models disagree helps when your data came only from a good driver, but if your data already covers random behaviour it just makes the planner timid.

| Path | What it is |
|---|---|
| `testbed/world.py` | Small 2D control tasks in numpy (push and wind are used here), scripted experts, test episodes. |
| `testbed/wm.py` | Ensemble world model (MLPs predicting the state change per 5-step action block), training, random-shooting MPC with `--pen` (disagreement penalty), `--ens_use` (mean, random member, worst member), `--ep_set` (which 96 test episodes), `--diag` (spread-error rank correlation); one JSON row per run with success, exploitation gap terms (`pred_cost`, `true_cost`) and timings. |
| `runs/new.jsonl` | All 324 runs (1.5-8.4 s each). `runs/jobs1.jsonl`-`jobs6.jsonl` list them: main grid, second episode set, more weights and ensemble sizes, random-only logs and diagnostics, search size, 25% and 75% random shares. |
| `analysis/` | `run_many.py` (runs a job list), `summary.py` (every number in the paper), `figs.py` (Figures 1-2), `make_grid.py`, `check_repro.py`. |
| `baselines/README.md` | The 5 baselines and their scores. |
| `direction/` | `DIRECTION.md`, `IDEAS.md` (next runs with commands), `LITERATURE.md` (closest papers). |
| `reproduce.sh` | Reruns the 12 runs of `grid.jsonl` and checks each success rate. |

```bash
pip install -r requirements.txt
./reproduce.sh                                    # 12 runs, about 40 s
for i in 1 2 3 4 5 6; do python3 analysis/run_many.py runs/jobs$i.jsonl runs/new.jsonl; done   # all 324 runs, about 18 min
python3 analysis/summary.py && python3 analysis/figs.py
python3 paper/build_pdf.py "$PWD"                 # PAPER.md -> PAPER.pdf
```

Small scale: MLP members of 18k parameters, 4-number states, 192 test episodes per setting, one CPU thread per run.

<!-- starter-footer:start -->

## Talk to others working on it

- Free AI researcher Discord: https://discord.gg/6AbXGpKTwN
- AI Research School on Skool: https://www.skool.com/become-ai-researcher-2669

<!-- starter-footer:end -->
