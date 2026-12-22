"""Reproduce the numerical examples in Creator Desk using saved data only."""
from decimal import Decimal, ROUND_CEILING
from statistics import median


def break_even(fee, rights, margin, views):
    fee, rights, margin, views = map(lambda x: Decimal(str(x)), (fee, rights, margin, views))
    if not all(x.is_finite() for x in (fee, rights, margin, views)) or min(fee, rights) < 0 or min(margin, views) <= 0:
        raise ValueError('Use nonnegative costs and positive contribution and views')
    count = ((fee + rights) / margin).to_integral_value(rounding=ROUND_CEILING)
    return int(count), f'{count/views:.2%}'


def overlap(left, right):
    a, b = set(left), set(right)
    if not all(isinstance(i, str) and i.strip() for i in a | b):
        raise ValueError('Use text IDs')
    return sorted(b - a), (len(a & b) / len(a | b) if a or b else None)


def pitch(clips):
    seen = {}
    for clip, author, views in clips:
        if not clip or not author or type(views) is not int or views < 0:
            raise ValueError('Use one observation per clip with a known view count')
        if seen.setdefault(clip, (author, views)) != (author, views):
            raise ValueError('Conflicting snapshot')
    rows = sorted(seen.values(), key=lambda row: row[1])[:-1]
    return len({author for author, _ in rows}), median([v for _, v in rows]) if rows else None


def revisions(before, after):
    return {'renamed': sorted(k for k in before.keys() & after.keys() if before[k] != after[k]),
            'new': sorted(after.keys() - before.keys()), 'unseen': sorted(before.keys() - after.keys())}


def timing(segments, duration_ms):
    end = 0
    for i, (a, b) in enumerate(segments, start=1):
        if a is None or b is None or a < 0 or b <= a:
            yield i, 'review', None
            continue
        if a < end:
            yield i, 'overlap', min(end, b) - a
        if b > duration_ms:
            yield i, 'past end', b - duration_ms
        end = max(end, b)


if __name__ == '__main__':
    print('Orders and conversion required', break_even(2400, 300, 41, 11000))
    print('New video IDs and overlap', overlap(['01','02','02'], ['02','03','04']))
    print('Authors and median excluding top clip', pitch([('1','a',100),('2','a',9000),('3','b',120)]))
    print('Article changes', revisions({'A':'Spring','B':'List'}, {'A':'Spring II','C':'List'}))
    print('Caption flags in ms', list(timing([(0,2500),(2300,6100)],6000)))
