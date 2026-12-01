"""E-01 analysis: mobile Lighthouse runs of A vs B, Welch t-tests (one-tailed) with no SciPy."""
import json, math, statistics as st, sys
from pathlib import Path


def betacf(a, b, x):
    m_max, eps = 300, 3e-14
    qab, qap, qam = a + b, a + 1, a - 1
    c, d = 1.0, 1 - qab * x / qap
    d = 1 / (d if abs(d) > 1e-300 else 1e-300)
    h = d
    for m in range(1, m_max):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d; d = 1 / (d if abs(d) > 1e-300 else 1e-300)
        c = 1 + aa / c if abs(1 + aa / c) > 1e-300 else 1e-300
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d; d = 1 / (d if abs(d) > 1e-300 else 1e-300)
        c = 1 + aa / c if abs(1 + aa / c) > 1e-300 else 1e-300
        de = d * c; h *= de
        if abs(de - 1) < eps:
            break
    return h


def betainc(a, b, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lbt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    if x < (a + 1) / (a + b + 2):
        return math.exp(lbt) * betacf(a, b, x) / a
    return 1 - math.exp(lbt) * betacf(b, a, 1 - x) / b


def t_sf(t, df):
    """P(T > t) for Student t with df degrees of freedom."""
    p_two = betainc(df / 2, 0.5, df / (df + t * t))
    return p_two / 2 if t > 0 else 1 - p_two / 2


def t_ppf(q, df):
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if 1 - t_sf(mid, df) < q: lo = mid
        else: hi = mid
    return (lo + hi) / 2


def load(folder, v):
    rows = []
    for f in sorted(Path(folder).glob(f"{v}-*.json"), key=lambda p: int(p.stem.split('-')[1])):
        r = json.loads(f.read_text()); a = r['audits']
        rows.append(dict(lcp=a['largest-contentful-paint']['numericValue'] / 1000,
                         fcp=a['first-contentful-paint']['numericValue'] / 1000,
                         tbt=a['total-blocking-time']['numericValue'],
                         cls=a['cumulative-layout-shift']['numericValue'],
                         score=r['categories']['performance']['score'] * 100,
                         kib=a['total-byte-weight']['numericValue'] / 1024))
    return rows


def welch(a, b, ratio=1.0):
    """One-tailed test of H1: mean(b) < ratio * mean(a)."""
    na, nb = len(a), len(b)
    ma, mb, va, vb = st.mean(a), st.mean(b), st.variance(a), st.variance(b)
    se = math.sqrt(ratio ** 2 * va / na + vb / nb)
    t = (ratio * ma - mb) / se
    df = (ratio ** 2 * va / na + vb / nb) ** 2 / ((ratio ** 2 * va / na) ** 2 / (na - 1) + (vb / nb) ** 2 / (nb - 1))
    return t, df, t_sf(t, df), se


def load_csv(path, rnd, v):
    import csv
    return [dict(lcp=float(r['lcp_s']), fcp=float(r['fcp_s']), tbt=float(r['tbt_ms']), cls=float(r['cls']),
                 score=float(r['performance_score']), kib=float(r['total_kib']))
            for r in csv.DictReader(open(path)) if r['round'] == rnd and r['version'] == v]


# Usage: analyze.py <folder with A-n.json and B-n.json>  |  analyze.py lighthouse-runs.csv <round>
src = sys.argv[1]
if src.endswith('.csv'):
    A, B = load_csv(src, sys.argv[2], 'A'), load_csv(src, sys.argv[2], 'B')
else:
    A, B = load(src, 'A'), load(src, 'B')
print(f"runs A={len(A)} B={len(B)}")
for k in ['lcp', 'fcp', 'tbt', 'cls', 'score', 'kib']:
    xa, xb = [r[k] for r in A], [r[k] for r in B]
    ma, mb = st.mean(xa), st.mean(xb)
    red = (ma - mb) / ma * 100 if ma else float('nan')
    print(f"{k:5} A mean={ma:.3f} sd={st.stdev(xa):.3f} med={st.median(xa):.3f} | B mean={mb:.3f} sd={st.stdev(xb):.3f} med={st.median(xb):.3f} | reduction={red:.1f}%")
xa, xb = [r['lcp'] for r in A], [r['lcp'] for r in B]
t, df, p, se = welch(xa, xb)
diff = st.mean(xa) - st.mean(xb); tc = t_ppf(0.975, df)
print(f"LCP Welch H1 B<A: t={t:.2f} df={df:.1f} p={p:.2e} diff={diff:.3f}s CI95=[{diff - tc * se:.3f}, {diff + tc * se:.3f}]")
t2, df2, p2, se2 = welch(xa, xb, ratio=0.7)
print(f"LCP Welch H1 B<0.7A (target 30%): t={t2:.2f} df={df2:.1f} p={p2:.2e}")
lo_red = 1 - (st.mean(xb) + t_ppf(0.95, df) * se) / st.mean(xa)
print(f"LCP one-sided 95% lower bound of reduction (approx): {lo_red * 100:.1f}%")
sd_pool = math.sqrt((st.variance(xa) + st.variance(xb)) / 2)
print(f"pooled sd={sd_pool:.3f}; n for delta=30% of A: {2 * 6.18 * sd_pool ** 2 / (0.3 * st.mean(xa)) ** 2:.2f}")
print("B LCP runs:", [round(x, 3) for x in xb])
print("A LCP runs:", [round(x, 3) for x in xa])
