"""Independent post hoc sensitivity analysis of archived evidence retention choices.
Usage: python -B -I replay_selection.py INPUT_ZIP_OR_EXTRACTED_ROOT NEW_OUTPUT_DIRECTORY
Python 3.10+. No imports from the artifact. No new clocks, builds, audits or labels.
"""
import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path
from statistics import mean
from collections import Counter
from fractions import Fraction as F
from math import comb
from zipfile import ZipFile
from functools import lru_cache

if not __debug__:
    raise RuntimeError('Remove the -O flag')
if len(sys.argv) != 3:
    raise SystemExit(__doc__)
root, dest = map(Path, sys.argv[1:])
if root.is_file():
    digest = hashlib.sha256()
    with root.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b''):
            digest.update(chunk)
    if digest.hexdigest() != 'c9635f98987b438a14f47dc04ef8526851dc62af7738d32e7392547929ffc381':
        raise ValueError('Expected the v1.2.0 numerical archive (see README.md)')
    archive = ZipFile(root)
    data = archive.read
else:
    data = lambda name: (root / name).read_bytes()
manifest = data('SHA256SUMS')
assert hashlib.sha256(manifest).hexdigest() == 'e6332d1e477f3124d589bc4f6bb48de836694f979068c9bbadcd5def58f2a0fb', 'Use the matching 368-member release inventory.'
dest.mkdir(parents=True, exist_ok=False)
inventory = {row.split('  ', 1)[1]: row.split('  ', 1)[0] for row in manifest.decode().splitlines()}

def read(path):
    """Validate the bytes of each numerical input before decoding it."""
    raw = data(path)
    assert hashlib.sha256(raw).hexdigest() == inventory[path], path
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)

def save(name, rows):
    with (dest / name).open('w', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def var(i):
    """SQLite varint width for this experiment's nonnegative values below 2**56."""
    assert 0 <= i < 2 ** 56
    return max(1, (i.bit_length() + 6) // 7)

def bounds(keys, sizes):
    """Recompute three bounds for the paper's rowid tables, 4096-byte pages."""
    assert max(keys) < 800 and len(keys) < 32768
    # Payload, overflow and leaf accounting follow the fixed writer contract.
    idx = used = overflow = aggregate = 0
    leaves = 1
    for i, (k, v) in enumerate(zip(keys, sizes, strict=True), 1):
        header = 1 + var(13 + 2 * k) + var(12 + 2 * v)
        assert header < 128
        p = header + k + v
        local = p if p <= 4061 else 489 + (p - 489) % 4092
        if local > 4061:
            local = 489
        overflow += (p - local + 4091) // 4092
        unit = 2 + var(p) + 1 + local + 4 * (p > local)
        aggregate += unit
        ordered = unit + var(i) - 1
        assert 0 < ordered <= 4088
        if used + ordered > 4088:
            leaves += 1
            used = 0
        used += ordered
        idx += 5 + var(13 + 2 * k) + k + (i > 1) + (i > 127)
    ac = (aggregate + 4087) // 4088
    return dict(payload=(sum(sizes) + 4095) // 4096,
        capacity=4 + ac + overflow + (ac > 1),
        ordered=3 + (idx + 4087) // 4088 + overflow + leaves + (leaves > 1))

@lru_cache(None)
def interval(M, n, r):
    """Invert equal tails with a total count error budget of 1/200."""
    admissible = []
    for p in range(r, M - n + r + 1):
        denom = comb(M, n)
        probs = [comb(p, t) * comb(M - p, n - t) for t in range(n + 1)]
        if 400 * min(sum(probs[:r + 1]), sum(probs[r:])) > denom:
            admissible.append(p)
    assert admissible == list(range(min(admissible), max(admissible) + 1))
    return (min(admissible), max(admissible))

def verify_half(cell, menu, plans, seals, key):
    """Rebuild risk, structural qualification and oracle prices at half depth."""
    # Statistical path decisions are inputs. Use the complete labels only for evaluation.
    records = read(f'numeric/legacy/{cell}/facts.gz')
    active = {int(i): F(v) for i, v in records['x'].items()}
    orders = read(f'numeric/legacy/frozen/data/{cell[:-2]}.json.gz')['orders']
    roles = read(f'results/{cell}.roles.gz')
    role = {(t['n'], t['i']): t['W'] for t in roles}
    M, P = (menu['M'], len(active))
    supports = {j: set(map(int, s)) for j, s in menu['states'].items()}
    for j, h in read(f'02_MATCHED/{cell}.asks.gz').items():
        assert supports.setdefault(j, set(h)) == set(h)

    @lru_cache(None)
    def losses(j):
        override = records['y'].get(j)
        return {k: v for k in supports[j] & active.keys() if (v := (F(override[str(k)]) if override is not None else active[k]))}

    @lru_cache(None)
    def evaluate(j):
        d = sum(losses(j).values(), F()) / P
        severe = {k for k, v in losses(j).items() if v * 2 >= 1}
        return (d, severe)

    def safe(j):
        d, severe = evaluate(j)
        return 10 * d <= 1 and 20 * len(severe) <= P

    def best(options):
        return min(options, key=key)
    original = set(menu['static'])
    safe_fixed = {j for j in original if safe(j)}
    o0 = best(safe_fixed)
    harm = Counter()
    rows = []
    for p, w in zip(plans, seals, strict=True):
        n, i = (p['n'], p['i'])
        if 2 * n != M:
            continue
        seen = set(orders['s' + str(i)][:n])
        r = len(seen & active.keys())
        lo, hi = interval(M, n, r)
        assert n == len(seen) and r == p['r'] and ([lo, hi] == p['I'])

        def passes(j):
            h = len(supports[j] - seen)
            'The maximum of either loss ratio occurs at the feasible count nearest r + h.'
            peak = min(hi, max(lo, r + h, 1))
            extra = min(h, peak - r)
            if 20 * extra > peak:
                return False
            values = [v for k, v in losses(j).items() if k in seen]
            return 10 * (sum(values, F()) + extra) <= peak and 20 * (sum((2 * v >= 1 for v in values)) + extra) <= peak
        additions = set(p['quotes']['Shared'])
        assert len(additions) <= 3 and all((passes(j) for j in additions))
        pool = {j for j in original if passes(j)}
        assert pool == set(p['domains']['Wstruct'])
        a = role[n, i]
        assert a['O0'] == o0 and a['O1'] == best(safe_fixed | {j for j in additions if safe(j)})
        assert a['Path4'] == w['win']['LTT4'] and a['Path4plus'] == w['win']['Path+W']
        assert a['Splus'] == best(pool | additions)
        prior = a['Path4']
        now = a['Path4plus']
        delta = key(prior)[0] - key(now)[0]
        new = evaluate(now)[1] - evaluate(prior)[1]
        if delta > 0:
            harm.update(new)
        row = dict(cell=cell,
            order=i,
            eligible=P,
            count_lo=lo,
            count_hi=hi,
            strict_gain_bytes=delta,
            better_than_safe_fixed_by=key(o0)[0] - key(now)[0],
            new_severe=len(new),
            same_without_stat_tests=int(now == a['Splus']))
        for name in ('Full', 'Core', 'NoK', 'SalOnly', 'Path4', 'Path4plus', 'Splus', 'W05@3', 'O0', 'O1'):
            j = a[name]
            d, sev = evaluate(j)
            row.update({name + '_B': key(j)[0], name + '_D': float(d), name + '_severe': len(sev), name + '_breach': int(not safe(j))})
        rows.append(row)
    assert len(rows) == 128 and {item['order'] for item in rows} == set(range(128))
    print(cell, 'strict savings', sum((v['strict_gain_bytes'] > 0 for v in rows)), 'new severe occurrences on strict gains', sum(harm.values()), 'distinct', len(harm), 'max recurrence', max(harm.values(), default=0))
    return rows
risk = []

def experiment(cell):
    """Replay pricing on each archived domain and compare against recorded builds."""
    menu = read(f'numeric/legacy/{cell}/menu.gz')
    sizes = read(f'numeric/{cell}/lengths.gz')
    assert sizes['page'] == 4096
    full = menu['labels']['Full']
    prices = read(f'numeric/legacy/{cell}/price.gz')['z'] | read(f'numeric/{cell}/other.gz') | read(f'02_MATCHED/{cell}.paid.gz')

    def key(j):
        return (prices[j][0], j)

    @lru_cache(None)
    def get(j):
        lens = sizes['full'].copy()
        for x in menu['states'][j]:
            lens[int(x)] = sizes['alternate'].get(j, {}).get(x, sizes['core'][int(x)])
        b = bounds(sizes['key'], lens)
        assert all((p * 4096 <= key(j)[0] for p in b.values()))
        return b
    plans = read(f'02_MATCHED/{cell}.plans.gz')
    seals = read(f'02_MATCHED/{cell}.sealed.gz')
    traces = read(f'results/{cell}.measure.gz')
    if cell.endswith('16'):
        risk.extend(verify_half(cell, menu, plans, seals, key))
    metrics = []
    matched = Counter()
    for p, w in zip(plans, seals, strict=True):
        i = p['i']
        assert (i, p['n']) == (w['i'], w['n'])
        fixed = set(p['domains']['LTT4'])
        assert full in fixed
        for arm, policy in [('Path', 'LTT4'), ('Design', 'Path+W')]:
            reservations = [full] + (p['quotes']['Shared'] if arm == 'Design' else [])
            allowed = fixed | set(reservations)
            assert allowed == set(p['domains'][policy])
            truth = min(allowed, key=key)
            assert truth == w['win'][policy]
            row = dict(cell=cell,
                audit_n=p['n'],
                policy={'Design': 'Path-4+3', 'Path': 'Path-4'}[arm],
                order=i,
                eligible_options=len(allowed),
                mandatory=len(set(reservations)),
                winner=truth,
                db_bytes=key(truth)[0])
            # The capacity diagnostic uses its own order. The payload plan shares the ordered schedule.
            for rule in ['payload', 'capacity', 'ordered', 'first']:
                done = set(reservations)
                best = min(done, key=key)
                ordering = 'capacity' if rule == 'capacity' else 'ordered'
                for j in sorted(fixed - done, key=lambda j: (get(j)[ordering], j)):
                    if rule == 'first' or (4096 * get(j)[rule], j) < key(best):
                        done.add(j)
                        best = min(best, j, key=key)
                        if rule == 'first':
                            break
                if rule != 'first':
                    assert best == truth
                    row[rule + '_builds'] = len(done)
                else:
                    row['first_same_key'] = int(best == truth)
                    row['first_extra_bytes'] = key(best)[0] - key(truth)[0]
                method = {'ordered': 'ord', 'payload': 'hint', 'capacity': 'cap', 'first': 'first'}[rule]
                if 2 * p['n'] == menu['M'] and i < 8 and (arm == 'Path' or rule == 'ordered'):
                    native = [t for t in traces if (t['arm'], t['i'], t['method']) == (arm, i, method)]
                    assert len(native) == 3
                    for t in native:
                        assert t['j'] == best and t['db'] == key(best)[0]
                        assert {q[0] for q in t['quotes']} == done, (cell, arm, method, i, len(done), t['builds'])
                        for j, db, sha, b, *_ in t['quotes']:
                            assert (db, sha) == (prices[j][0], prices[j][2])
                            if b and j in fixed:
                                assert [b[0], b[1], b[-1]] == list(get(j).values())
                        matched[arm, method] += 1
            metrics.append(row)
    assert len(metrics) == 768 and len(matched) == 5 and (set(matched.values()) == {24})
    print(cell, 'archive cross-checks', dict(matched))
    return metrics

def main():
    allrows = []
    for catalog in ['SQuAD16', 'QASPER16', 'SQuAD32', 'QASPER32']:
        allrows.extend(experiment(catalog))
    save('risks_half16.csv', risk)
    panels = []
    for cell in ('SQuAD16', 'QASPER16'):
        part = [t for t in risk if t['cell'] == cell]
        for name in ('Full', 'Core', 'NoK', 'SalOnly', 'Path4', 'Splus', 'Path4plus', 'W05@3', 'O0', 'O1'):
            diff = [t[name + '_B'] - t['Path4plus_B'] for t in part]
            panels.append(dict(cell=cell,
                policy=name,
                orders=len(part),
                mean_db_B=mean((t[name + '_B'] for t in part)),
                mean_D=mean((t[name + '_D'] for t in part)),
                mean_K=mean((t[name + '_severe'] / t['eligible'] for t in part)),
                mean_severe=mean((t[name + '_severe'] for t in part)),
                breaches=sum((t[name + '_breach'] for t in part)),
                policy_minus_expanded_B=mean(diff),
                expanded_strictly_smaller=sum((v > 0 for v in diff)),
                equal_price=sum((v == 0 for v in diff)),
                expanded_strictly_larger=sum((v < 0 for v in diff))))
    save('policies.csv', panels)
    save('choices.csv', allrows)
    summary = []
    for cell, audit_n, policy in sorted({(v['cell'], v['audit_n'], v['policy']) for v in allrows}):
        for n in [8, 128]:
            subset = [q for q in allrows if q['order'] < n and q['cell'] == cell and (q['audit_n'] == audit_n) and (q['policy'] == policy)]
            assert len(subset) == n
            report = dict(cell=cell, audit_n=audit_n, policy=policy, orders=n)
            for col in ['db_bytes', 'eligible_options', 'mandatory', 'payload_builds', 'capacity_builds', 'ordered_builds']:
                report['mean_' + col] = mean((v[col] for v in subset))
            report['first_same_key'] = sum((v['first_same_key'] for v in subset))
            report['first_max_extra_bytes'] = max((v['first_extra_bytes'] for v in subset))
            summary.append(report)
    save('summary.csv', summary)
    # This price floor includes every quoted mask, even ones that could fail the risk test.
    u = read('results/conditional.json')['result']
    cost = u['prices']
    assert set(cost) == set(u['sets']['Design'])
    base = cost[u['primary']['Full']]['db']
    minimum = min((x['db'] for x in cost.values()))
    assert len(cost) == len({tuple(v['mask']) for v in cost.values()})
    assert all((u['results'][k][:2] == [u['primary']['Design'], minimum] for k in ('Fixed', 'Design', 'Oracle', 'Graph')))
    print('ConditionalQA', len(cost), 'priced masks, Full', base, 'minimum', minimum, 'tied', sum((v['db'] == minimum for v in cost.values())), 'meet 5%', sum((20 * v['db'] <= 19 * base for v in cost.values())))
    save('conditional.csv', [dict(database_bytes=b,
        design_count=n,
        meets_five_percent=int(20 * b <= 19 * base)) for b, n in sorted(Counter((v['db'] for v in cost.values())).items())])

    # Reference digests cover LF-terminated UTF-8 CSV files.
    expected = {
        "choices.csv": "d95eb3f17174fa735a648b35eba3f92bf86d2a870e2ef58a758fc1b063a873d4",
        "conditional.csv": "42ba68d59d33a64a54f566754fcd651da10c8afc99c5d27340d5c6ba4173da3d",
        "policies.csv": "f27264b31c96ed79aa1c76f4e50d36f2f12d7bf1115cb77f1cb248fd1fd4ada2",
        "risks_half16.csv": "9054e062529a6fe81d30200234e86bb57452baec6903286cdbaa9e640f0a9088",
        "summary.csv": "8f76dbf6c6901772de437f5760c5a3038974f012ded9bb50c035bad7b0be34bc",
    }
    for name, digest in expected.items():
        if hashlib.sha256((dest / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Reference mismatch in {name}")
    print("PASS: all five CSVs match the published reference digests.")


if __name__ == "__main__":
    main()
