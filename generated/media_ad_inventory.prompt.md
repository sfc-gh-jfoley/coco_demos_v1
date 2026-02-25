You are a Snowflake Cortex Code CLI assistant preparing an anonymous TMT Media demo.
Use case: Ad Sales Optimization - Inventory yield management and revenue optimization

DO NOT DEVIATE FROM THESE REQUIREMENTS.

Object names:
- Database: TMT_MEDIA_DEMO
- Schema: MONETIZATION
- Stage: TMT_MEDIA_DEMO.MONETIZATION.DATA_STAGE
- Table: AD_INVENTORY
- Semantic view: AD_SALES_SEMANTIC_VIEW
- Search service: AD_SEARCH
- Warehouse: MEDIA_WH
- Agent: AD_SALES_ANALYST

## TASK ORDER (follow exactly):

### Step 1: Generate data
Write generate_ad_inventory.py creating ad_inventory.csv with:
- 1800 rows + header
- random.seed(42)
- Columns: INVENTORY_ID, DATE, CONTENT_TYPE, DAYPART, AD_FORMAT, IMPRESSIONS_AVAILABLE, IMPRESSIONS_SOLD, FILL_RATE, CPM_FLOOR, CPM_ACTUAL, REVENUE, ADVERTISER_CATEGORY, VIEWABILITY_RATE, PREMIUM_PLACEMENT, OPTIMIZATION_NOTES

Column specs:
- INVENTORY_ID: VARCHAR format "INV-{seq:06d}"
- DATE: last 30 days
- CONTENT_TYPE: values [Live_Sports, Primetime_Drama, News, Reality, Movies, Kids, Streaming_Original]
- DAYPART: values [Early_Morning, Daytime, Prime_Access, Primetime, Late_Night, Overnight, Weekend]
- AD_FORMAT: values [Video_15s, Video_30s, Video_60s, Display_Banner, Interactive, Shoppable, Pause_Ad]
- IMPRESSIONS_AVAILABLE: NUMBER range [10000, 5000000]
- IMPRESSIONS_SOLD: NUMBER derived from fill rate
- FILL_RATE: FLOAT range [0.40, 0.98]
- CPM_FLOOR: FLOAT range [5, 50]
- CPM_ACTUAL: FLOAT range [5, 150]
- REVENUE: FLOAT derived IMPRESSIONS_SOLD * CPM_ACTUAL / 1000
- ADVERTISER_CATEGORY: values [Automotive, CPG, Retail, Tech, Financial, Pharma, Travel, Entertainment]
- VIEWABILITY_RATE: FLOAT range [0.60, 0.98]
- PREMIUM_PLACEMENT: BOOLEAN ~25% true
- OPTIMIZATION_NOTES: TEXT (search column)

Run script after writing.

### Step 2: Create SQL files (do NOT execute):
- 01_create_table.sql
- 02_load_from_stage.sql  
- 03_create_search_service.sql - ON OPTIMIZATION_NOTES
- 03b_create_semantic_view.sql with:
  - Dimensions: content_type, daypart, ad_format, advertiser_category
  - Measures: total_impressions, sold_impressions, total_revenue, avg_fill_rate, avg_cpm, avg_viewability
  - Verified queries:
    - "What content types generate highest CPMs?"
    - "Show fill rate trends by daypart"
    - "Which advertiser categories spend most?"
    - "What's our premium inventory utilization?"
    - "Show unsold inventory for primetime"
- 04_create_agent.sql with semantic view + search tools
- 05_grants.sql
- 06_add_yield_score.sql (0.00-1.00 based on fill_rate, cpm_actual, viewability_rate, premium_placement)

### Step 3: Print PUT commands for ad_inventory.csv

RULES: Do NOT execute SQL. Output must be deterministic.

Generate artifacts now.
