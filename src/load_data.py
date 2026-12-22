from pathlib import Path

DAY_ORDER = ['Thur', 'Fri', 'Sat', 'Sun']

def load_tips_csv(filepath: str | Path) -> list[dict]:
    rows: list[dict] = []
    path = Path(filepath)
    with path.open('r', encoding='utf-8', newline='') as f:
        pass