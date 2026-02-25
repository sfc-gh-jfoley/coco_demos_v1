You are a Snowflake Cortex Code CLI assistant preparing an anonymous TMT Telecom demo.
Use case: Data Clean Room Monetization - AdTech/MarTech privacy-preserving data collaboration

DO NOT DEVIATE FROM THESE REQUIREMENTS.

Object names:
- Database: TMT_TELCO_DEMO
- Schema: SERVICES
- Stage: TMT_TELCO_DEMO.SERVICES.DATA_STAGE
- Table: CLEANROOM_INSIGHTS
- Semantic view: CLEANROOM_SEMANTIC_VIEW
- Search service: INSIGHT_SEARCH
- Warehouse: TELCO_WH
- Agent: CLEANROOM_ANALYST

## TASK ORDER (follow exactly):

### Step 1: Generate data
Write generate_cleanroom_insights.py creating cleanroom_insights.csv with:
- 1000 rows + header
- random.seed(42)
- Columns: QUERY_ID, TIMESTAMP, PARTNER_ID, PARTNER_TYPE, AUDIENCE_SEGMENT, QUERY_TYPE, MATCH_RATE, MATCHED_RECORDS, PRIVACY_THRESHOLD_MET, DIFFERENTIAL_PRIVACY_APPLIED, AGGREGATION_LEVEL, INSIGHT_VALUE, REVENUE_GENERATED, QUERY_COST, MARGIN_PCT, COMPLIANCE_STATUS, ANALYSIS_NOTES

Column specs:
- QUERY_ID: VARCHAR format "QRY-{seq:06d}"
- TIMESTAMP: last 30 days
- PARTNER_ID: VARCHAR format "PRT-{random:3}"
- PARTNER_TYPE: values [Advertiser, Agency, DSP, Publisher, Retailer, CPG_Brand, Financial_Services]
- AUDIENCE_SEGMENT: values [High_Value_Shoppers, Cord_Cutters, Sports_Enthusiasts, Tech_Early_Adopters, Family_Households, Business_Travelers, Young_Professionals]
- QUERY_TYPE: values [Audience_Overlap, Lookalike_Modeling, Attribution_Analysis, Reach_Frequency, Conversion_Lift, Brand_Safety, Cross_Device]
- MATCH_RATE: FLOAT range [0.15, 0.85]
- MATCHED_RECORDS: NUMBER range [10000, 5000000]
- PRIVACY_THRESHOLD_MET: BOOLEAN ~95% true
- DIFFERENTIAL_PRIVACY_APPLIED: BOOLEAN ~70% true
- AGGREGATION_LEVEL: values [Zip_Code, DMA, State, National]
- INSIGHT_VALUE: FLOAT numeric result
- REVENUE_GENERATED: FLOAT range [500, 50000]
- QUERY_COST: FLOAT range [100, 5000]
- MARGIN_PCT: FLOAT range [40, 75] targeting 50%+ profit margins
- COMPLIANCE_STATUS: values [Compliant, Under_Review, Restricted, Blocked]
- ANALYSIS_NOTES: TEXT (search column)

Run script after writing.

### Step 2: Create SQL files (do NOT execute):
- 01_create_table.sql
- 02_load_from_stage.sql  
- 03_create_search_service.sql - ON ANALYSIS_NOTES
- 03b_create_semantic_view.sql with:
  - Dimensions: partner_type, audience_segment, query_type, aggregation_level, compliance_status
  - Measures: total_queries, total_revenue, total_cost, avg_margin, avg_match_rate, compliance_rate
  - Verified queries:
    - "What partners generate highest revenue?"
    - "Show average margins by query type"
    - "Which audience segments have best match rates?"
    - "What's our compliance rate this month?"
    - "Which queries generate highest profit margins?"
- 04_create_agent.sql with semantic view + search tools
- 05_grants.sql
- 06_add_partner_value_score.sql (0.00-1.00 based on revenue, margin, query frequency, compliance)

### Step 3: Print PUT commands for cleanroom_insights.csv

RULES: Do NOT execute SQL. Output must be deterministic.

Generate artifacts now.
