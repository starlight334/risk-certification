"""Checks for the risk-certification paper (paper 04).

The paper's last-query value is stated in closed form.  These checks recompute
it from the definitions rather than trusting the algebra:

  A. the two forms of the value agree:  (sqrt(N+c)-sqrt(c))^2/N^2  equals
     1/(sqrt(N+c)+sqrt(c))^2, for a grid of (s, N);
  B. the value is the maximum of the one-parameter fiber regret
     G(lam) = m(lam - m)/lam with m = (1 - c lam)/N, found by search, and the
     stated argmax lam* reproduces it;
  C. the K=5, r=2 instance equals (11 - 2 sqrt(10))/27;
  D. the pinching inequality (sqrt(N+1)-1)^2/N <= N F <= 1 - 1/N holds on the
     grid, so the N-growth law is consistent with the closed form;
  E. N F tends to 1;
  F. the N=2 limit constant G_inf = t*^3/(8(1+t*)) with t* the positive root of
     t^4 + 2 t^3 = 16.
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from common import Report   # noqa: E402


def harmonic(n):
    return sum(1.0 / i for i in range(1, n + 1))


def value_from_def(s, N):
    """F = (sqrt(N+c) - sqrt(c))^2 / N^2 with c = 1 - 1/H_s."""
    c = 1.0 - 1.0 / harmonic(s)
    return (math.sqrt(N + c) - math.sqrt(c)) ** 2 / N ** 2


def value_closed(s, N):
    c = 1.0 - 1.0 / harmonic(s)
    return 1.0 / (math.sqrt(N + c) + math.sqrt(c)) ** 2


def fiber_regret(lam, s, N):
    """G(lam) = m(lam - m)/lam with m = (1 - c lam)/N."""
    c = 1.0 - 1.0 / harmonic(s)
    m = (1.0 - c * lam) / N
    if lam <= 0.0:
        return 0.0
    return m * (lam - m) / lam


def golden_max(f, lo, hi, tol=1e-13):
    """Golden-section maximisation on [lo, hi] for a unimodal function."""
    g = (math.sqrt(5.0) - 1.0) / 2.0
    a, b = lo, hi
    x1 = b - g * (b - a)
    x2 = a + g * (b - a)
    f1, f2 = f(x1), f(x2)
    while b - a > tol:
        if f1 < f2:
            a, x1, f1 = x1, x2, f2
            x2 = a + g * (b - a)
            f2 = f(x2)
        else:
            b, x2, f2 = x2, x1, f1
            x1 = b - g * (b - a)
            f1 = f(x1)
    return 0.5 * (a + b), max(f1, f2)


def main():
    rep = Report("v63_paperE")

    # ---- A. the two forms agree ---------------------------------------
    worst_form = 0.0
    n_pairs = 0
    for s in range(2, 21):
        for N in range(2, 21):
            a = value_from_def(s, N)
            b = value_closed(s, N)
            worst_form = max(worst_form, abs(a - b))
            n_pairs += 1
    rep.close("A_pairs", float(n_pairs))
    rep.close("A_worst_form_gap", worst_form, nd=15)
    rep.check("A_two_forms_agree", worst_form < 1e-15)

    # ---- B. the value is the fiber maximum ----------------------------
    worst_fiber = 0.0
    worst_lam = 0.0
    n_fiber = 0
    for s, N in ((2, 3), (2, 5), (3, 3), (3, 4), (4, 5), (5, 6), (6, 8)):
        c = 1.0 - 1.0 / harmonic(s)
        lam_star = 1.0 / math.sqrt(c * (N + c))
        lam_num, val_num = golden_max(lambda t: fiber_regret(t, s, N), 1e-9, 1.0)
        worst_fiber = max(worst_fiber, abs(val_num - value_closed(s, N)))
        worst_lam = max(worst_lam, abs(lam_num - lam_star))
        n_fiber += 1
    rep.close("B_cases", float(n_fiber))
    rep.close("B_worst_value_gap", worst_fiber, nd=12)
    rep.close("B_worst_argmax_gap", worst_lam, nd=6)
    rep.check("B_fiber_max_matches_value", worst_fiber < 1e-12)
    rep.check("B_argmax_matches_formula", worst_lam < 1e-6)

    # ---- C. the K=5, r=2 instance -------------------------------------
    # K=5, r=2 -> s = K-r-1 = 2, N = r+1 = 3, H_2 = 3/2, c = 1/3
    v = value_closed(2, 3)
    exact = (11.0 - 2.0 * math.sqrt(10.0)) / 27.0
    rep.close("C_value", v, nd=17)
    rep.close("C_exact", exact, nd=17)
    rep.close("C_gap", abs(v - exact), nd=17)
    rep.check("C_matches_closed_form", abs(v - exact) < 1e-15)

    # ---- D. the pinching inequality -----------------------------------
    worst_low = 0.0
    worst_high = 0.0
    n_pinch = 0
    for s in range(2, 31):
        for N in range(3, 41):
            F = value_closed(s, N)
            lo = (math.sqrt(N + 1.0) - 1.0) ** 2 / N
            hi = 1.0 - 1.0 / N
            worst_low = min(worst_low, N * F - lo)
            worst_high = max(worst_high, N * F - hi)
            n_pinch += 1
    rep.close("D_pairs", float(n_pinch))
    rep.close("D_min_slack_lower", worst_low, nd=12)
    rep.close("D_max_excess_upper", worst_high, nd=12)
    rep.check("D_lower_holds", worst_low > -1e-12)
    rep.check("D_upper_holds", worst_high < 1e-12)

    # ---- E. N F tends to one ------------------------------------------
    nf_small = 1000.0 * value_closed(50, 1000)
    nf_large = 1e6 * value_closed(50, 1000000)
    rep.close("E_NF_1e3", nf_small, nd=6)
    rep.close("E_NF_1e6", nf_large, nd=6)
    rep.check("E_growth_towards_one", nf_large > nf_small > 0.9)
    rep.check("E_consistent_with_pinching",
              (math.sqrt(1001.0) - 1.0) ** 2 / 1000.0 <= nf_small
              and nf_small <= 1.0 - 1.0 / 1000.0)

    # ---- F. the N = 2 limit constant ----------------------------------
    # t^4 + 2 t^3 - 16 = 0 has one positive root, in (1, 2)
    lo, hi = 1.0, 2.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if mid ** 4 + 2.0 * mid ** 3 - 16.0 < 0.0:
            lo = mid
        else:
            hi = mid
    t_star = 0.5 * (lo + hi)
    g_inf = t_star ** 3 / (8.0 * (1.0 + t_star))
    rep.close("F_t_star", t_star, nd=12)
    rep.close("F_G_inf", g_inf, nd=15)
    rep.check("F_root_satisfies_poly",
              abs(t_star ** 4 + 2.0 * t_star ** 3 - 16.0) < 1e-10)
    rep.check("F_matches_paper", abs(g_inf - 0.208350489537864) < 1e-12)

    out = os.path.join(HERE, "out", "v63.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    rep.write(out)
    bad = sum(1 for x in rep.checks if not x["pass_"])
    print("v63: %d checks, %d failed" % (len(rep.checks), bad))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
