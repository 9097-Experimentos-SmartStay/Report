"""E-02 and E-03 analysis: one-tailed paired t-tests of A vs B (crossover sessions), no SciPy.

Usage:
  python3 analyze_sessions.py e-02 e-02-booking-sessions.csv
  python3 analyze_sessions.py e-03 e-03-room-status-sessions.csv

Fill the CSV during the sessions: times in seconds, yes/no columns as 1/0.
"""
import csv, math, statistics as st, sys

TARGETS = {'e-02': 0.30, 'e-03': 0.40}  # Minimum reduction of B vs A (8.2.1).
GUARDRAILS = {'e-02': 'wrong bookings in B not above A', 'e-03': 'wrong or rejected changes in B at or below 5 %'}


def betacf(a, b, x):
    qab, qap, qam = a + b, a + 1, a - 1
    c, d = 1.0, 1 - qab * x / qap
    d = 1 / (d or 1e-300); h = d
    for m in range(1, 300):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 / ((1 + aa * d) or 1e-300); c = (1 + aa / c) or 1e-300; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 / ((1 + aa * d) or 1e-300); c = (1 + aa / c) or 1e-300; de = d * c; h *= de
        if abs(de - 1) < 3e-14: break
    return h


def betainc(a, b, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lbt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    return math.exp(lbt) * betacf(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - math.exp(lbt) * betacf(b, a, 1 - x) / b


def t_sf(t, df):
    p2 = betainc(df / 2, 0.5, df / (df + t * t))
    return p2 / 2 if t > 0 else 1 - p2 / 2


def t_crit(q, df):
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 1 - t_sf(mid, df) < q else (lo, mid)
    return (lo + hi) / 2


def paired(diffs):
    n = len(diffs); m = st.mean(diffs); sd = st.stdev(diffs); se = sd / math.sqrt(n)
    t = m / se if se else float('inf')
    return m, sd, t, n - 1, (t_sf(t, n - 1) if se else 0.0), se


def num(v):
    return float(v) if v.strip() else None


def load(kind, path):
    rows = list(csv.DictReader(open(path, encoding='utf-8')))
    if kind == 'e-02':
        out = []
        for r in rows:
            a, b = num(r['time_a_s']), num(r['time_b_s'])
            if a is None or b is None: continue
            out.append(dict(p=r['participant'], a=a, b=b,
                            extra_a=num(r['knows_total_a']), extra_b=num(r['knows_total_b']),
                            bad_a=num(r['wrong_booking_a']) or 0, bad_b=num(r['wrong_booking_b']) or 0))
        return out
    per = {}
    for r in rows:
        t = num(r['time_s'])
        if t is None: continue
        d = per.setdefault(r['participant'], {'A': [], 'B': [], 'clicks': {'A': [], 'B': []}, 'bad': {'A': [], 'B': []}})
        d[r['version']].append(t)
        if num(r['clicks']) is not None: d['clicks'][r['version']].append(num(r['clicks']))
        d['bad'][r['version']].append(num(r['wrong_or_rejected']) or 0)
    return [dict(p=p, a=st.mean(d['A']), b=st.mean(d['B']),
                 extra_a=st.mean(d['clicks']['A']) if d['clicks']['A'] else None,
                 extra_b=st.mean(d['clicks']['B']) if d['clicks']['B'] else None,
                 bad_a=sum(d['bad']['A']), bad_b=sum(d['bad']['B']), tasks_b=len(d['bad']['B']))
            for p, d in per.items() if d['A'] and d['B']]


kind, path = sys.argv[1], sys.argv[2]
data = load(kind, path)
if len(data) < 2:
    sys.exit(f'{len(data)} complete participant(s) in {path}: fill in at least 2 (planned: 10).')
target = TARGETS[kind]
A, B = [r['a'] for r in data], [r['b'] for r in data]
ma, mb = st.mean(A), st.mean(B)
print(f'{kind}: {len(data)} participants (planned 10)')
print(f'mean time A = {ma:.1f} s, B = {mb:.1f} s, reduction = {(ma - mb) / ma * 100:.1f} % (target {target * 100:.0f} %)')
m, sd, t, df, p, se = paired([a - b for a, b in zip(A, B)])
tc = t_crit(0.975, df)
print(f'H1 B < A: mean d = {m:.1f} s, sd_d = {sd:.1f} s, t = {t:.2f}, df = {df}, one-tailed p = {p:.4g}, CI95 d = [{m - tc * se:.1f}, {m + tc * se:.1f}] s')
m2, _, t2, _, p2, _ = paired([(1 - target) * a - b for a, b in zip(A, B)])
print(f"H1' B < {1 - target:.2f}·A (target): t = {t2:.2f}, one-tailed p = {p2:.4g}")
label = 'knows the total' if kind == 'e-02' else 'mean clicks'
ea, eb = [r['extra_a'] for r in data if r['extra_a'] is not None], [r['extra_b'] for r in data if r['extra_b'] is not None]
if ea and eb: print(f'{label}: A = {st.mean(ea):.2f}, B = {st.mean(eb):.2f}')
if kind == 'e-02':
    ba, bb = sum(r['bad_a'] for r in data), sum(r['bad_b'] for r in data)
    print(f'guardrail ({GUARDRAILS[kind]}): A = {ba:.0f}, B = {bb:.0f} -> {"OK" if bb <= ba else "FAILED"}')
else:
    rate = sum(r['bad_b'] for r in data) / sum(r['tasks_b'] for r in data)
    print(f'guardrail ({GUARDRAILS[kind]}): B = {rate * 100:.1f} % -> {"OK" if rate <= 0.05 else "FAILED"}')
reached = (ma - mb) / ma >= target
print('decision:', 'hypothesis confirmed' if p < 0.05 and p2 < 0.05 and reached else
      'partial improvement (B better than A, target not reached)' if p < 0.05 else 'H0 not rejected')
