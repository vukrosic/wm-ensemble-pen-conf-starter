"""All numbers in the paper from runs/new.jsonl. Each setting is run on two disjoint sets of 96 report episodes (tags without and with -s1); numbers are the mean over the 192 episodes.

    python3 analysis/summary.py
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = {}
for l in open(os.path.join(ROOT, "runs", "new.jsonl")):
    r = json.loads(l)
    if r["wall_s"] <= 10: R[r["tag"]] = r
MIX = [("expert", 0.0), ("r25", 0.25), ("base", 0.5), ("r75", 0.75), ("rand", 1.0)]
BAND = ["e5p03", "e5p05", "e5p1"]


def v(t, k="success"):
    return (R[t][k] + R[t + "-s1"][k]) / 2


def e5(task, rn):
    return f"{task}-{rn}-" + ("e5" if f"{task}-{rn}-e5" in R else "e5diag")


def gain(task, rn):
    t = f"{task}-{rn}"; band = sum(v(t + "-" + c) for c in BAND) / 3
    return band, max(v(t + "-e1"), v(e5(task, rn))), band - max(v(t + "-e1"), v(e5(task, rn)))


if __name__ == "__main__":
    print(f"{len(R)} runs kept, slowest {max(r['wall_s'] for r in R.values()):.2f} s")
    print("\nTable 1 (success, 192 episodes)")
    rows = [("1 single model", "e1"), ("2 ensemble mean", "E5"), ("3 random member", "e5rand"), ("4 worst member", "e5worst"),
            ("5 penalty 0.5", "e5p05"), ("penalty 0.3", "e5p03"), ("penalty 1", "e5p1"), ("penalty 3", "e5p3"), ("2 members, penalty 0.5", "e2p05")]
    cols = [(t, rn) for t in ["push", "wind"] for rn in ["expert", "smallexp", "base", "rand"]]
    print(" " * 24 + " ".join(f"{t[:4]}-{rn:8}" for t, rn in cols))
    for name, c in rows:
        cells = []
        for t, rn in cols:
            tag = e5(t, rn) if c == "E5" else f"{t}-{rn}-{c}"
            cells.append(f"{v(tag):13.3f}" if tag in R and tag + "-s1" in R else " " * 13)
        print(f"{name:24}" + " ".join(cells))
    print("\nPenalty gain by random share: mean of penalties 0.3/0.5/1 minus the better of single model and plain ensemble")
    for t in ["push", "wind"]:
        for rn, rf in MIX:
            b, best, g = gain(t, rn)
            print(f"{t} random share {rf:.2f}: penalty {b:.3f} best plain {best:.3f} gain {g:+.3f}  spread-error corr {v(e5(t, rn) if 'diag' in e5(t, rn) else f'{t}-{rn}-e5diag', 'spread_err_corr'):.3f}")
    for t in ["push", "wind"]:
        b, best, g = gain(t, "smallexp"); print(f"{t} 60 expert trajectories: penalty {b:.3f} best plain {best:.3f} gain {g:+.3f}")
        b, best, g = gain(t, "small"); print(f"{t} 60 mixed trajectories: penalty {b:.3f} best plain {best:.3f} gain {g:+.3f}")
    print("\nExploitation gap (true minus predicted cost of the chosen plan) by penalty, 5 members")
    for t in ["push", "wind"]:
        for rn in ["expert", "smallexp", "base", "small"]:
            print(t, rn, " ".join(f"{c}:{v(f'{t}-{rn}-{c}', 'true_cost') - v(f'{t}-{rn}-{c}', 'pred_cost'):.3f}/{v(f'{t}-{rn}-{c}'):.3f}" for c in ["e5", "e5p01", "e5p03", "e5p05", "e5p1", "e5p2", "e5p3"]))
    print("\nSearch size, 2 members, push: success without -> with penalty 0.5")
    for rn in ["base", "expert", "smallexp"]:
        print(rn, " ".join(f"K{k} {v(f'push-{rn}-e2K{k}p0'):.3f}->{v(f'push-{rn}-e2K{k}p0.5'):.3f}" for k in [64, 256, 1024]))
    print("\nEnsemble size at penalty 0.5")
    for t in ["push", "wind"]:
        for rn in ["expert", "smallexp", "base", "small"]:
            print(t, rn, " ".join(f"{c}:{v(f'{t}-{rn}-{c}'):.3f}" for c in ["e2p05", "e3p05", "e5p05"]))
