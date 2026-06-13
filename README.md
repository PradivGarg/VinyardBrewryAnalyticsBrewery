  Brewery & Vineyard Analytics Platform
Project Overview
The Brewery & Vineyard Analytics Platform is a portfolio project for an Industry-Specific Analytics Consultant working with breweries, wineries, and vineyard operators.
The project combines real open-source reference data with realistic synthetic operating data to simulate a complete analytics solution for production planning, vineyard yield optimization, inventory management, sales forecasting, and AI-assisted business recommendations.
Business Problem
Brewery and vineyard operators often manage production, inventory, sales, and harvest planning across disconnected spreadsheets. This creates poor visibility into:
Which products should be produced next
Which vineyard blocks are at yield or quality risk
Which SKUs may run out of stock
Which sales channels are most profitable
Which actions leadership should prioritize
This project solves that problem by creating a unified analytics platform using Python, MongoDB, and Power BI.
Consulting Skill Demonstrated
Industry-Specific Analytics Consultant
This project demonstrates the ability to understand a specialized industry, design a realistic data model, build analytics pipelines, and turn operational data into executive recommendations.
Key Features
Production forecasting
Vineyard yield optimization
Inventory risk monitoring
Sales forecasting
Executive Power BI dashboard
AI-style recommendation engine
MongoDB document database design
Tech Stack
Python
Pandas
NumPy
Requests
PyMongo
MongoDB
Power BI
DAX
Data Sources
This project uses a mix of real open data and synthetic business data.
Real Open-Source Data
Open Brewery DB
Website: https://www.openbrewerydb.org/
Used for real brewery metadata such as brewery name, type, city, state, country, latitude, longitude, and website.

Open-Meteo Historical Weather API
Website: https://open-meteo.com/
Used for real historical weather data for vineyard regions, including temperature and rainfall.

Synthetic Data
The following data is synthetic:
Production batches
Planned and actual production volume
Batch yield percentage
Fermentation days
Labor hours
Energy usage
Inventory snapshots
Reorder points
Stockout risk
Sales orders
Revenue
COGS
Forecasts
AI recommendations
Synthetic operating data is used because real breweries and vineyards do not usually publish private batch-level production, sales, inventory, and cost data.
Portfolio Honesty Statement
This project uses real open-source brewery and weather data, enriched with realistic synthetic production, inventory, sales, and recommendation data because internal operating records are not publicly available.
Project Structure
brewery-vineyard-analytics-platform/
  README.md
  requirements.txt
  .env.example
  .gitignore
  data/
    raw/
    processed/
    csv/
  src/
    fetch_open_data.py
    generate_synthetic_data.py
    export_json_to_csv.py
    load_mongodb.py
    ai_recommendations.py
  powerbi/
    dashboard_spec.md
    measures.dax
MongoDB Collections
The project creates the following MongoDB collections:
facilities
skus
production_batches
sales_orders
inventory_snapshots
yield_observations
forecasts
ai_recommendations
Setup Instructions
1. Clone Or Create The Project Folder
mkdir brewery-vineyard-analytics-platform
cd brewery-vineyard-analytics-platform
2. Create A Virtual Environment
Windows:
python -m venv venv
venv\Scripts\activate
Mac/Linux:
python3 -m venv venv
source venv/bin/activate
3. Install Dependencies
pip install -r requirements.txt
4. Fetch Open-Source Data
python src/fetch_open_data.py
This creates files in:
data/raw/
5. Generate Synthetic Operating Data
python src/generate_synthetic_data.py
This creates files in:
data/processed/
6. Load Data Into MongoDB
Start MongoDB locally, then run:
python src/load_mongodb.py --uri "mongodb://localhost:27017" --db brewery_vineyard_analytics
Check the data in mongosh:
use brewery_vineyard_analytics
show collections
db.sales_orders.findOne()
db.sales_orders.countDocuments()
7. Export CSV Files For Power BI
python src/export_json_to_csv.py
This creates files in:
data/csv/
Power BI Dashboard Pages
Page 1: Executive Overview
Recommended visuals:
KPI cards for revenue, gross margin, units sold, batch yield, stockout risk, and high-priority recommendations
Revenue trend by month
Revenue by channel
Gross margin by SKU
AI recommendations table
Page 2: Production Forecasting
Recommended visuals:
Planned vs actual production
Plan attainment gauge
Batch yield by SKU
Quality hold status by facility
Fermentation days vs yield scatter plot
Page 3: Inventory Management
Recommended visuals:
Stockout risk heatmap by facility and SKU
On-hand units vs reorder point
Inventory aging by SKU
At-risk inventory table
Page 4: Vineyard Yield Optimization
Recommended visuals:
Tons per acre by vineyard block
Growing degree days vs tons per acre
Brix at harvest by varietal
Disease pressure by region
Page 5: Sales Forecasting
Recommended visuals:
Forecast units by month
Revenue by channel
Units sold by SKU
Discount percentage vs gross margin
Forecast confidence table
Core DAX Measures
Total Revenue = SUM('sales_orders'[revenue])

Total COGS = SUM('sales_orders'[cogs])

Gross Margin = [Total Revenue] - [Total COGS]

Gross Margin % = DIVIDE([Gross Margin], [Total Revenue])

Units Sold = SUM('sales_orders'[units_sold])

Forecast Units = SUM('forecasts'[forecast_units])

Production Volume = SUM('production_batches'[actual_volume])

Planned Production Volume = SUM('production_batches'[planned_volume])

Plan Attainment % = DIVIDE([Production Volume], [Planned Production Volume])

Average Batch Yield % = AVERAGE('production_batches'[yield_pct])

Average Stockout Risk = AVERAGE('inventory_snapshots'[stockout_risk])

At Risk Inventory Positions =
CALCULATE(
    COUNTROWS('inventory_snapshots'),
    'inventory_snapshots'[stockout_risk] >= 0.65
)

Average Tons Per Acre = AVERAGE('yield_observations'[tons_per_acre])

Average Brix = AVERAGE('yield_observations'[brix_at_harvest])

High Priority Recommendations =
CALCULATE(
    COUNTROWS('ai_recommendations'),
    'ai_recommendations'[priority] = "high"
)
Recommended Power BI Relationships
Create these relationships in Model View:
facilities[facility_id] -> sales_orders[facility_id]
facilities[facility_id] -> production_batches[facility_id]
facilities[facility_id] -> inventory_snapshots[facility_id]

skus[sku_id] -> sales_orders[sku_id]
skus[sku_id] -> production_batches[sku_id]
skus[sku_id] -> inventory_snapshots[sku_id]
skus[sku_id] -> forecasts[sku_id]
Use one-to-many relationships with single-direction filtering.
Example Business Questions
This project can answer:
Which SKUs generate the most revenue and margin?
Which facilities are at risk of stockouts?
Which products are underproduced against plan?
Which vineyard blocks have higher yield risk?
How does disease pressure affect vineyard performance?
Which recommendations should leadership prioritize?
AI Recommendations Logic
The recommendation engine identifies:
Inventory items with high stockout risk
Vineyard blocks with high disease pressure
Production or transfer actions needed to protect revenue
Yield optimization actions needed before harvest
Example recommendation:
Increase production or transfer stock for West Coast IPA because stockout risk is above the operating threshold.
Portfolio Summary
This project shows how a data consultant can build an industry-specific analytics solution from raw data collection to executive decision support. It demonstrates data engineering, synthetic data generation, MongoDB modeling, Power BI dashboarding, DAX, forecasting, and recommendation design.
