from pathlib import Path
import json
import argparse

from pymongo import MongoClient, ASCENDING

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "Processed"

INDEXES = {
    "facilities": ["facility_id", "state", "type"],
    "skus": ["sku_id", "category"],
    "production_batches": ["facility_id", "month", "sku_id"],
    "sales_order": ["facility_id", "month", "sku_id", "channel"],
    "inventory_snapshots": ["facility_id", "month", "sku_id", "stockout_risk"],
    "yeild_observations": ["site_id", "block_id", "year", "varietal"],
    "forecasts": ["month", "sku_id", "category"],
    "ai_recommendations": ["priority", "domain"]
}


def load_collection(db, collection_name):
    path = PROCESSED / f"{collection_name}.json"
    documents = json.loads(path.read_text(encoding="utf-8"))

    collection = db[collection_name]
    collection.delete_many({})

    if documents:
        collection.insert_many(documents)

    for field in INDEXES.get(collection_name, []):
        collection.create_index([(field, ASCENDING)])

    print(f"Loaded {len(documents)} documents into {collection_name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--uri", default="mongodb://localhost:27017")
    parser.add_argument("--db", default="brewery_vineyard_analytics")
    args = parser.parse_args()

    client = MongoClient(args.uri)
    db = client[args.db]

    for file in PROCESSED.glob("*.json"):
        load_collection(db, file.stem)