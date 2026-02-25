You are a Snowflake Cortex Code CLI assistant preparing an anonymous TMT Media demo.
Use case: Subscriber Analytics - Churn prediction and retention optimization

DO NOT DEVIATE FROM THESE REQUIREMENTS.

Object names:
- Database: TMT_MEDIA_DEMO
- Schema: AUDIENCE
- Stage: TMT_MEDIA_DEMO.AUDIENCE.DATA_STAGE
- Table: SUBSCRIBER_ANALYTICS
- Semantic view: SUBSCRIBER_SEMANTIC_VIEW
- Search service: SUBSCRIBER_SEARCH
- Warehouse: MEDIA_WH
- Agent: SUBSCRIBER_ANALYST

## TASK ORDER (follow exactly):

### Step 1: Generate data
Write generate_subscriber_analytics.py creating subscriber_analytics.csv with:
- 1500 rows + header
- random.seed(42)
- Columns: SUBSCRIBER_ID, SNAPSHOT_DATE, SUBSCRIPTION_TYPE, SUBSCRIPTION_TIER, TENURE_MONTHS, MONTHLY_PRICE, LIFETIME_VALUE, LAST_LOGIN_DAYS_AGO, MONTHLY_WATCH_HOURS, CHURN_RISK_SCORE, ENGAGEMENT_TREND, RETENTION_OFFER_ELIGIBLE, SUBSCRIBER_NOTES

Column specs:
- SUBSCRIBER_ID: VARCHAR format "SUB-{seq:06d}"
- SNAPSHOT_DATE: current date
- SUBSCRIPTION_TYPE: values [Monthly, Annual, Free_Trial, Student, Family, Premium]
- SUBSCRIPTION_TIER: values [Basic, Standard, Premium, Ad_Supported]
- TENURE_MONTHS: NUMBER range [1, 84]
- MONTHLY_PRICE: FLOAT range [0, 25]
- LIFETIME_VALUE: FLOAT derived MONTHLY_PRICE * TENURE_MONTHS
- LAST_LOGIN_DAYS_AGO: NUMBER range [0, 90]
- MONTHLY_WATCH_HOURS: NUMBER range [0, 200]
- CHURN_RISK_SCORE: FLOAT range [0.00, 1.00]
- ENGAGEMENT_TREND: values [Increasing, Stable, Declining, Dormant]
- RETENTION_OFFER_ELIGIBLE: BOOLEAN ~30% true
- SUBSCRIBER_NOTES: TEXT (search column)

Run script after writing.

### Step 2: Create SQL files (do NOT execute):
- 01_create_table.sql
- 02_load_from_stage.sql  
- 03_create_search_service.sql - ON SUBSCRIBER_NOTES
- 03b_create_semantic_view.sql with:
  - Dimensions: subscription_type, subscription_tier, engagement_trend
  - Measures: total_subscribers, avg_tenure, total_ltv, avg_watch_hours, at_risk_count
  - Verified queries:
    - "Show high-value subscribers at risk of churning"
    - "What's the average tenure by subscription tier?"
    - "Show subscribers with declining engagement"
    - "What's the churn risk distribution?"
    - "How many subscribers are retention offer eligible?"
- 04_create_agent.sql with semantic view + search tools
- 05_grants.sql
- 06_add_retention_priority_score.sql (0.00-1.00 based on lifetime_value, churn_risk_score, engagement_trend, tenure_months)

### Step 3: Print PUT commands for subscriber_analytics.csv

RULES: Do NOT execute SQL. Output must be deterministic.

Generate artifacts now.
