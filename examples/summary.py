"""Independent fictional retail aggregation example."""
from collections import defaultdict


def summarize(rows):
    totals = defaultdict(int)
    seen = set()
    for record_id, category, units in rows:
        if not record_id or not category or type(units) is not int or units < 0:
            raise ValueError("Invalid observation")
        if record_id in seen:
            raise ValueError("Duplicate observation")
        seen.add(record_id)
        totals[category] += units
    return dict(sorted(totals.items()))


if __name__ == "__main__":
    print(summarize([("a", "Stationery", 12), ("b", "Books", 8),
                     ("c", "Stationery", 4)]))
