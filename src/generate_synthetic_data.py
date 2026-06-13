from pathlib import Path
import json
import random
import math
from datetime import datetime


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data"/ "Raw"
PROCESSED = ROOT / "data" /"Processed"
PROCESSED.mkdir(parents=True, exist_ok=True)

random.seed(42)


def save_json(filename, data):
    path = PROCESSED / filename
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def months():
    result = []
    for year in [2024, 2025]:
        for month in range(1, 13):
            result.append(f"{year}-{month:02d}")

    return result



def build_facilities():
    brewries = load_json(RAW / "open_brewry_db_us_brewries.json")

    selected = []

    for i, brewery in enumerate(brewries[:18], start=1):
        selected.append({
            "facility_id": f"BR-{i:03d}",
            "source_id": brewery.get("id"),
            "name": brewery.get("name"),
            "type": brewery.get("brewery_type"),
            "city": brewery.get("city"),
            "state": brewery.get("state"),
            "country": brewery.get("country"),
            "latitude": brewery.get("latitude"),
            "longitude": brewery.get("longitude"),
            "website_url": brewery.get("website_url"),
            "annual_capacity_bbl": random.randint(3000, 250000)
        })

    return selected


def build_skus():
    return [
        {"sku_id": "SKU-BEER-IPA", "name": "West Coast IPA", "category": "beer", "unit": "bbl", "avg_price": 245, "unit_cost": 138},
        {"sku_id": "SKU-BEER-HAZY", "name": "Hazy IPA", "category": "beer", "unit": "bbl", "avg_price": 268, "unit_cost": 151},
        {"sku_id": "SKU-BEER-LAGER", "name": "Craft Lager", "category": "beer", "unit": "bbl", "avg_price": 198, "unit_cost": 104},
        {"sku_id": "SKU-BEER-STOUT", "name": "Oatmeal Stout", "category": "beer", "unit": "bbl", "avg_price": 235, "unit_cost": 132},
        {"sku_id": "SKU-WINE-CAB", "name": "Estate Cabernet Sauvignon", "category": "wine", "unit": "case", "avg_price": 312, "unit_cost": 172},
        {"sku_id": "SKU-WINE-PINOT", "name": "Pinot Noir", "category": "wine", "unit": "case", "avg_price": 288, "unit_cost": 158}
    ]


def build_production_sales_inventory(facilities, skus):
    production_batches = []
    sales_orders = []
    inventory_snapshots = []

    for facility in facilities[:10]:
        for month in months():
            month_number = int(month[-2:])

            for sku in skus:
                if sku["category"] != "beer":
                    continue

                seasonal_factor = 1 + 0.25 * math.sin((month_number / 12) * 2 * math.pi)
                planned_volume = int(random.randint(180, 900) * seasonal_factor)
                actual_volume = int(planned_volume * random.uniform(0.88, 1.05))
                yeild_pct = round(random.uniform(0.91, 0.99), 4)

                production_batches.append({
                    "batch_id": f"PB-{facility['facility_id']}-{month}-{sku['sku_id']}",
                    "facility_id": facility["facility_id"],
                    "month": month,
                    "sku_id": sku["sku_id"],
                    "planned_volume": planned_volume,
                    "actual_volume": actual_volume,
                    "yeild_pct": yeild_pct,
                    "fermentation_days": random.randint(10, 24),
                    "labor_hours": round(actual_volume * random.uniform(0.13, 0.21), 1),
                    "energy_kwh": int(actual_volume * random.uniform(40, 62)),
                    "status": random.choice(["released", "released", "released", "quality_hold"])
                })

                units_sold = int(actual_volume * random.uniform(0.65, 1.20))
                price = sku["avg_price"] * random.uniform(0.92, 1.08)

                sales_orders.append({
                    "order_is": f"SO-{facility['facility_id']}-{month}-{sku['sku_id']}",
                    "facility_id": facility["facility_id"],
                    "month": month,
                    "sku_id": sku["sku_id"],
                    "channel": random.choice(["taproom", "distributor", "direct_to_retail"]),
                    "units_sold": units_sold,
                    "revenue": round(units_sold * price, 2),
                    "cogs": round(units_sold * sku["unit_cost"], 2),
                    "discount_pct": round(random.uniform(0.00, 0.12), 3)
                })

                inventory_snapshots.append({
                    "snapshot_id": f"INV-{facility['facility_id']}-{month}-{sku['sku_id']}",
                    "facility_id": facility["facility_id"],
                    "month": month,
                    "sku_id": sku["sku_id"],
                    "on_hand_units":  random.randint(50, 700),
                    "reorder_point": random.randint(120, 420),
                    "aging_days_avg": random.randint(7, 60),
                    "stockout_risk": round(random.uniform(0.05, 0.80), 3)
                })

    return production_batches, sales_orders, inventory_snapshots



def build_vinyard_yeilds():
    weather_records = load_json(RAW / "open_meteo_vinyard_weather.json")
    yeild_observations = []

    for record in weather_records:
        site = record["site"]
        daily = record["weather"]["daily"]

        blocks = ["A", "B", "C", "D"]
        varietals = ["Cabernet Sauvingon", "Pinot Noir", "Chardonnay", "Riesling"]

        for block, varietal in zip(blocks, varietals):
            for year in [20024, 2025]:
                growing_degree_days = random.randint(2100, 3900)
                rainfall = round(random.uniform(4, 26), 2)
                tons_per_acre = round(random.uniform(2.1, 6.5), 2)

                yeild_observations.append({
                    "observation_id": f"YLD-{site['site_id']}-{block}-{year}",
                    "site_id": site["site_id"],
                    "block_id": f"{site['site_id']}-{block}",
                    "region": site["region"],
                    "year": year,
                    "varietal": varietal,
                    "acres": random.randint(8, 26),
                    "growing_degree_days": growing_degree_days,
                    "season_rainfall_in": rainfall,
                    "tons_per_acre": tons_per_acre,
                    "brix_at_harvest": round(random.uniform(20.5, 26.5), 1),
                    "disease_pressure": random.choice(["low", "moderate", "moderate", "high"])
                })
    
    return yeild_observations


def build_forecasts(sales_orders, skus):
    forecasts = []

    for sku in skus:
        sku_sales = [s for s in sales_orders if s["sku_id"] == sku["sku_id"]]
        average_units = sum(s["units_sold"] for s in sku_sales) / max(len(sku_sales), 1)

        for month_number in range(1, 7):
            month = f"2026-{month_number:02d}"
            forecast_units = int(average_units * random.uniform(0.98, 1.18))

            forecasts.append({
                "forecast_id": f"FC-{sku['sku_id']}-{month}",
                "month": month,
                "sku_id": sku["sku_id"],
                "category": sku["category"],
                "forecast_units": forecast_units,
                "lower_80": int(forecast_units * 0.84),
                "upper_80": int(forecast_units * 1.18),
                "model": "seasonal_baseline",
                "created_at": datetime.today().strftime("%Y-%m-%d")
            })

    return forecasts


def build_ai_recommendations(inventory_snapshots, yeild_observations):
    recommendations = []

    for item in inventory_snapshots:
        if item["stockout_risk"] >= 0.65:
            recommendations.append({
                "recommendation_id": f"REC-{item['snapshot_id']}",
                "priority": "high",
                "domain": "inventory",
                "facility_id": item["facility_id"],
                "sku_id": item["sku_id"],
                "title": "increase safety stock",
                "rationale": f"stockout risk is {item['stockout_risk']},",
                "action": "Increase next production allocation or transfer inventory from a lower-risk facility",
                "expected_impact": "Protect revenue and reduce emergency production cost."
            })

    for item in yeild_observations:
        if item["disease_pressure"] == "high":
            recommendations.append({
                "recommendation_id": f"REC-{item['observation_id']}",
                "priority": "high",
                "domain": "yeild_optimization",
                "block_id": item["block_id"],
                "title": "Disease-pressure intervention",
                "rationale": "High diease pressure may reduce yeild  and fruit quailty.",
                "action": "Review canopy management, irrigation, and spray, schedule before harvest.",
                "expected_impact": "Reduce yeild loss and improve harvest quailty."
            })

    return recommendations[:25]


if __name__ == "__main__":
    facilities = build_facilities()
    skus = build_skus()

    production_batches, sales_orders, inventory_snapshots = build_production_sales_inventory(facilities, skus)
    yeild_observations = build_vinyard_yeilds()
    forecasts = build_forecasts(sales_orders, skus)
    recommendations = build_ai_recommendations(inventory_snapshots, yeild_observations)

    save_json("facilities.json",facilities)
    save_json("skus.json", skus)
    save_json("production_batches.json", production_batches)
    save_json("sales_orders.json", sales_orders)
    save_json("inventory_snapshots.json", inventory_snapshots)
    save_json("yeild_snapshots.json", yeild_observations)
    save_json("forecasts.json", forecasts)
    save_json("ai_recommendations.json", recommendations)

    print("Synthetic operating dataset created")
    