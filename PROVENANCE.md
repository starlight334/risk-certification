# Provenance

Every number in `README.md` traces to one signed run. The run records the command, the
script hash, the input and output hashes, the exit code and the duration, and is signed
with Ed25519.

## The checks in this repository

| Item | Value |
| --- | --- |
| Script | `verify/v63_paperE.py`, 168 lines, 5948 bytes |
| Script seal | `seal_ed79d28cb951` (sha256 `1af2a220…c3ecad4b`) |
| Run | `run_f5b4b9e47631`, exit 0, 556 ms, 9 checks, 0 failed |
| Output | `verify/out/v63.json`, 1.6 KiB |
| Claim | `claim_158431fc05c8` |

Input shared with the run and under the same seal: `verify/common.py`
(sha256 `21a5670a…eb48ee`).

## Numbers and where they come from

All of the following are literal values in `verify/out/v63.json`:

| Name | Value | Meaning |
| --- | --- | --- |
| `A_pairs` | 361 | (s, N) pairs compared between the two written forms of `F` |
| `A_worst_form_gap` | 0.000000000000000 | largest disagreement between the two forms |
| `B_cases` | 7 | parameter pairs where the fiber regret was maximised numerically |
| `B_worst_value_gap` | 0.000000000000 | largest gap between that maximum and the closed form |
| `C_value` | 0.17316461776530520 | the K = 5, r = 2 value |
| `C_exact` | 0.17316461776530523 | `(11 - 2 sqrt(10))/27` |
| `D_pairs` | 1102 | (s, N) pairs where the pinching inequality was checked |
| `D_min_slack_lower` | 0.000000000000 | smallest slack at the lower end |
| `D_max_excess_upper` | 0.000000000000 | largest excess at the upper end |
| `E_NF_1e3` | 0.945758 | `N F` at N = 1000, s = 50 |
| `E_NF_1e6` | 0.998238 | `N F` at N = 10^6, s = 50 |
| `F_t_star` | 1.638345026792 | positive root of `t^4 + 2 t^3 = 16` |
| `F_G_inf` | 0.208350489537864 | `t*^3/(8(1+t*))`, the N = 2 limit constant |

## Two reports that cannot be used

`run_8098f44317b8` failed with `ModuleNotFoundError: No module named 'common'` before any
check ran, and `run_9fbfe431e464` failed on one check whose threshold was set by hand
rather than derived. Neither supports a number. The thresholds were then derived: the
sloppy check claimed `N F > 0.96` at N = 1000, the actual value is 0.945758, and the
pinching inequality already brackets it correctly.

## The `data/` files

`data/*.json` are derived outputs of the full study, not inputs to the checks above. They
come from earlier runs of the author's pipeline and are included so the experiment is
inspectable. A reader who wants to rely on a number inside them should recompute it.
