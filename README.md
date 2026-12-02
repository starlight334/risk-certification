# Risk certification when the joint law is only partly observed

A report can give you many low-order rates about a joint distribution: each member's
failure rate, each pair's, maybe each triple's. The question here is which risk
functionals those numbers pin down, how much of the last one is still open, and what it
costs in queries and in validation cases to close the gap.

## What is here

| Path | Content |
| --- | --- |
| `paper/文献源_部分可观测下的风险认证.md` | The paper source, in Chinese |
| `verify/v63_paperE.py` | The checks described below |
| `verify/common.py`, `verify/simplex.py` | Report helper and the bundled two-phase simplex |
| `verify/out/v63.json` | The numbers produced by the checks |
| `data/*.json` | Derived result files from the full run, for reference |

## What the checks recompute

The paper states the last-query randomised value in closed form. Rather than trust the
algebra, the script rebuilds it from the definitions:

```
F = (sqrt(N+c) - sqrt(c))^2 / N^2 = 1/(sqrt(N+c)+sqrt(c))^2,
c = 1 - 1/H_s,  s = K - r - 1,  N = r + 1.
```

1. **The two forms agree.** 361 pairs (s, N) with s, N from 2 to 20 give the same number,
   largest difference 0.
2. **The number really is the maximum of the one-parameter fiber regret.**
   `G(lam) = m(lam - m)/lam` with `m = (1 - c lam)/N` is maximised numerically on
   `lam` in (0, 1] for seven parameter pairs; the maximum matches the closed form, and the
   argmax matches `lam* = 1/sqrt(c(N+c))`.
3. **The K = 5, r = 2 instance.** Here s = 2, N = 3, H = 3/2, c = 1/3, and the value is
   0.17316461776530520 against the printed `(11 - 2 sqrt(10))/27 = 0.17316461776530523`.
4. **The pinching inequality.** `(sqrt(N+1)-1)^2/N <= N F <= 1 - 1/N` holds on 1102
   pairs, with zero slack at the lower end and zero excess at the upper end. So the
   growth law and the closed form agree.
5. **`N F` grows to 1.** At `N = 1000` it is 0.945758 and at `N = 10^6` it is 0.998238.
6. **The N = 2 limit constant.** `t*` is the positive root of `t^4 + 2 t^3 = 16`
   (`t* = 1.638345026792`), and `G` at infinity is `t*^3/(8(1+t*)) = 0.208350489537864`,
   which is the number printed in the paper.

What these checks do **not** do: they verify the closed form and the limit constants, not
the minimax theorem itself. The upper-bound certificate and the matching construction are
proved in the paper; a reader who wants those checked has to read the proof, not run this
script.

## Running the checks

```
python verify/v63_paperE.py
```

Writes `verify/out/v63.json` and exits non-zero if a check fails. Needs only `numpy`-free
pure Python.

## Provenance

One signed run backs every number above: `run_f5b4b9e47631`, script
`verify/v63_paperE.py` under seal `seal_ed79d28cb951`, claim `claim_158431fc05c8`.

## Scope

This is a partial-identification and decision-theory paper. It says what a report can
certify and what a validation budget can buy. No clinical data and no deployment claims
are involved. The `data/` files are derived outputs of the larger study and are included
so the experiment is inspectable; they are not inputs to these checks.
