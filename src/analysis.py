from collections import defaultdict
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

from load_data import DAY_ORDER, load_tips_csv

def calc_total(rows: list[dict], field: str = 'total_bill') -> float:
    return sum(row[field] for row in rows)

def calc_average(rows: list[dict], field: str = 'total_bill') -> float:
    if not rows:
        return 0.0
    return calc_total(rows, field) / len(rows)

def group_sum(rows: list[dict], key: str, field: str = 'total_bill') -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for row in rows:
        totals[row[key]] += row[field]
    return dict(totals)

def top_category(by_category: dict[str, float]) -> tuple[str, float]:
    return max(by_category.items(), key=lambda item: item[1])

def compare_two_groups(
    rows: list[dict], key: str, group_a: str, group_b: str, field: str = 'total_bill'
) -> tuple[float, float]:
    grouped = group_sum(rows, key, field)
    return grouped.get(group_a, 0.0), grouped.get(group_b, 0.0)

def main() -> None:
    pass

if __name__ == '__main__':
    main()
