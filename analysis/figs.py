"""Figures 1-2 from runs/new.jsonl.

    python3 analysis/figs.py
"""
import os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from summary import v, gain, e5, MIX, ROOT

F = os.path.join(ROOT, "figs"); os.makedirs(F, exist_ok=True)
C = {"push": "#1f5fa8", "wind": "#c2410c"}
PEN = [("e5", 0), ("e5p01", 0.1), ("e5p03", 0.3), ("e5p05", 0.5), ("e5p1", 1), ("e5p2", 2), ("e5p3", 3)]

fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.7))
for t in ["push", "wind"]:
    xs = [rf for _, rf in MIX]; ys = [gain(t, rn)[2] for rn, _ in MIX]
    ax[0].plot(xs, ys, "o-", color=C[t], label=t)
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlabel("share of random-action trajectories in the log"); ax[0].set_ylabel("success gain from penalty")
ax[0].set_title("(a) penalty gain vs data mix", fontsize=9); ax[0].legend(fontsize=8, frameon=False)
for rn, lab, ls in [("expert", "expert only", "-"), ("base", "half random", "--"), ("small", "60 traj, half random", ":")]:
    ax[1].plot([p for _, p in PEN], [v(f"push-{rn}-{c}") for c, _ in PEN], ls, marker="o", ms=3, color="#1f5fa8", label=lab)
ax[1].axhline(v("push-expert-e1"), color="grey", lw=0.8, ls="-.", label="expert only, single model")
ax[1].set_xscale("symlog", linthresh=0.1); ax[1].set_xlim(-0.02, 3.3); ax[1].set_xticks([0, 0.1, 0.3, 1, 3]); ax[1].set_xticklabels(["0", "0.1", "0.3", "1", "3"])
ax[1].set_xlabel("disagreement penalty weight (5 members)"); ax[1].set_ylabel("success (push)")
ax[1].set_title("(b) success vs penalty, push", fontsize=9); ax[1].set_ylim(-0.12, 0.82); ax[1].legend(fontsize=6.5, frameon=False, ncol=2, loc="lower left")
fig.tight_layout(); fig.savefig(os.path.join(F, "fig1_main.png"), dpi=150); plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.7))
for t in ["push", "wind"]:
    for rn, mk in [("expert", "o"), ("smallexp", "s"), ("base", "^"), ("small", "v")]:
        g = [v(f"{t}-{rn}-{c}", "true_cost") - v(f"{t}-{rn}-{c}", "pred_cost") for c, _ in PEN]
        s = [v(f"{t}-{rn}-{c}") for c, _ in PEN]
        ax[0].plot(g, s, "-", marker=mk, ms=3, color=C[t], alpha=0.8, label=f"{t} {rn}")
ax[0].set_xlabel("exploitation gap (true minus predicted plan cost)"); ax[0].set_ylabel("success")
ax[0].set_title("(a) penalty 0 (right) to 3 (left)", fontsize=9); ax[0].legend(fontsize=5.5, frameon=False, ncol=2)
import numpy as np
w = 0.38; x = np.arange(3)
for i, rn in enumerate(["base", "expert", "smallexp"]):
    off = (i - 1) * 0.27
    a0 = [v(f"push-{rn}-e2K{k}p0") for k in [64, 256, 1024]]; a1 = [v(f"push-{rn}-e2K{k}p0.5") for k in [64, 256, 1024]]
    ax[1].bar(x + off, np.array(a1) - np.array(a0), 0.25, label={"base": "half random", "expert": "expert only", "smallexp": "60 expert traj"}[rn])
ax[1].axhline(0, color="k", lw=0.8); ax[1].set_xticks(x); ax[1].set_xticklabels(["64", "256", "1024"])
ax[1].set_xlabel("plans per decision (2 members, push)"); ax[1].set_ylabel("gain from penalty 0.5")
ax[1].set_title("(b) gain vs search size", fontsize=9); ax[1].legend(fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(F, "fig2_gap.png"), dpi=150); plt.close(fig)
print("figs written")
