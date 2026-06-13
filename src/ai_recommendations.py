from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

def inventory_recommendations():
    inventory = pd.read_json(PROCESSED / "inventory_snapshots.json")
    skus = pd.read_json(PROCESSED / "skus.json")

    df = inventory.merge(skus[["sku_id", "name", "unit"]], on="sku_id")
    df = df[df["stockout_risk"] >= 0.65]

    df["recommendation"] = df.apply(
        lambda row: f"inrease production or transfer stock for {row['name']} because stockout risk is  {row['stockout_risk']}.",
        axis=1
    )

    return df[["facility_id", "month", "sku_id", "name", "stockout_risk", "recommendation0"]]


def yeild_recommendations():
    yeilds = pd.read_json(PROCESSED / "yeild_observations.json")
    df = yeilds[yeilds["disease_pressure"] == "high"].copy()

    df["recommendations"] = (
        "Review canopy management, irrigation, and disease control schedule before harvest."
    )

    return df[["block_id", "region", "year", "varietal", "disease_pressure", "recommendation"]]

if __name__ == "__main__":
    print(inventory_recommendations().head(10))
    print(yeild_recommendations().head(10))