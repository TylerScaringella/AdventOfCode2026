import os
from pathlib import Path

def load_data(date: int) -> list[int]:
    dirname = os.path.join(Path(__file__).parent, 'data', f"day{str(date)}.txt")

    with open(dirname, "r") as f:
        return f.read().splitlines()

    return None