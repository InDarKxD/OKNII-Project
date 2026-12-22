import csv
from pathlib import Path

DAY_ORDER = ['Thur', 'Fri', 'Sat', 'Sun']

def load_tips_csv(filepath: str | Path) -> list[dict]:
    rows: list[dict] = []
    path = Path(filepath)
    with path.open('r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for raw in reader:
            try:
                total_bill = float(raw['total_bill'])
                tip = float(raw['tip'])
                size = int(raw['size'])
                day = raw['day'].strip()
                time = raw['time'].strip()
                sex = raw['sex'].strip()
                smoker = raw['smoker'].strip()
            except (KeyError, TypeError, ValueError):
                continue
            if total_bill <= 0 or tip < 0 or size <= 0:
                continue
            rows.append(
                {
                    'total_bill': total_bill,
                    'tip': tip,
                    'tip_pct': (tip / total_bill) * 100,
                    'size': size,
                    'day': day,
                    'time': time,
                    'sex': sex,
                    'smoker': smoker,
                }
            )
    return rows
