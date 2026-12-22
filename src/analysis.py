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

def run_numpy_block(rows: list[dict]) -> dict:
    bills = np.array([r['total_bill'] for r in rows], dtype=float)
    tips = np.array([r['tip'] for r in rows], dtype=float)
    print('NumPy bills.shape:', bills.shape)
    print('NumPy mean / max:', bills.mean(), bills.max())
    above_average = bills[bills > bills.mean()]
    print('Above average count:', len(above_average))
    table = np.column_stack((bills, tips))
    print('NumPy table.shape:', table.shape)
    print('NumPy table[:3, :2]:\n', table[:3, :2])
    return {
        'shape': bills.shape,
        'mean': float(bills.mean()),
        'max': float(bills.max()),
        'above_avg_count': int(len(above_average)),
        'table_shape': table.shape,
    }

def make_charts(rows: list[dict], charts_dir: Path) -> None:
    charts_dir.mkdir(parents=True, exist_ok=True)
    by_day = group_sum(rows, 'day', 'total_bill')
    days = [d for d in DAY_ORDER if d in by_day] or sorted(by_day.keys())
    day_values = [by_day[d] for d in days]
    fig, ax = plt.subplots()
    ax.plot(days, day_values, marker='o')
    ax.set_ylim(bottom=0)
    ax.set_title('Сумма счетов по дням недели')
    ax.set_xlabel('День недели')
    ax.set_ylabel('Сумма счетов, $')
    fig.savefig(charts_dir / 'by_month.png', dpi=160, bbox_inches='tight')
    plt.close(fig)
    categories = sorted(by_day.keys(), key=lambda k: by_day[k], reverse=True)
    cat_values = [by_day[c] for c in categories]
    fig, ax = plt.subplots()
    ax.bar(categories, cat_values)
    ax.set_ylim(bottom=0)
    ax.set_title('Сумма счетов по дням')
    ax.set_xlabel('День')
    ax.set_ylabel('Сумма счетов, $')
    plt.xticks(rotation=25, ha='right')
    fig.savefig(charts_dir / 'by_category.png', dpi=160, bbox_inches='tight')
    plt.close(fig)
    bills = [r['total_bill'] for r in rows]
    fig, ax = plt.subplots()
    ax.hist(bills, bins=20)
    ax.set_title('Распределение суммы счёта')
    ax.set_xlabel('Сумма счёта, $')
    ax.set_ylabel('Количество строк')
    fig.savefig(charts_dir / 'histogram.png', dpi=160, bbox_inches='tight')
    plt.close(fig)
    tips = [r['tip'] for r in rows]
    fig, ax = plt.subplots()
    ax.scatter(bills, tips, alpha=0.6)
    ax.set_title('Зависимость чаевых от суммы счёта')
    ax.set_xlabel('Сумма счёта, $')
    ax.set_ylabel('Чаевые, $')
    fig.savefig(charts_dir / 'scatter.png', dpi=160, bbox_inches='tight')
    plt.close(fig)

def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    data_path = base_dir / 'data' / 'source.csv'
    results_dir = base_dir / 'results'
    charts_dir = base_dir / 'charts'
    results_dir.mkdir(parents=True, exist_ok=True)
    rows = load_tips_csv(data_path)
    total_bills = calc_total(rows, 'total_bill')
    avg_bill = calc_average(rows, 'total_bill')
    avg_tip_pct = calc_average(rows, 'tip_pct')
    by_day = group_sum(rows, 'day', 'total_bill')
    best_day, best_day_val = top_category(by_day)
    dinner_total, lunch_total = compare_two_groups(rows, 'time', 'Dinner', 'Lunch', 'total_bill')
    np_stats = run_numpy_block(rows)
    make_charts(rows, charts_dir)
    day_lines = '\n'.join(
        f'  - {d}: {val:,.2f} $'.replace(',', ' ')
        for d, val in sorted(by_day.items())
    )
    report_text = (
        f'Строк в файле: {len(rows)}\n'
        f'Сумма всех счетов: {total_bills:,.2f} $\n'
        f'День с наибольшей суммой счетов: {best_day} ({best_day_val:,.2f} $)\n'
        f'Средний счёт: {avg_bill:,.2f} $\n'
        f'Средняя доля чаевых: {avg_tip_pct:.2f}%\n'
        f'Сравнение времени: Dinner = {dinner_total:,.2f} $, Lunch = {lunch_total:,.2f} $\n'
        f'По дням:\n{day_lines}\n'
        f'NumPy: shape={np_stats["shape"]}, mean={np_stats["mean"]:,.2f}, '
        f'max={np_stats["max"]:,.2f}, выше среднего={np_stats["above_avg_count"]}\n'
    ).replace(',', ' ')
    print('\n' + report_text)
    (results_dir / 'answers.txt').write_text(report_text, encoding='utf-8')

if __name__ == '__main__':
    main()
