from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
CSV_DIR = ROOT / "data" / "csv"

CSV_DIR.mkdir(parents=True, exist_ok=True)

for json_file in PROCESSED.glob("*.json"):
    data = json.loads(json_file.read_text(encoding="utf-8"))

    df = pd.DataFrame(data)

    csv_path = CSV_DIR / f"{json_file.stem}.csv"
    df.to_csv(csv_path, index=False)

    print(f"Exported {json_file.name} -> {csv_path.name}")