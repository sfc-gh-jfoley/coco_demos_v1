You are a Snowflake Cortex Code CLI assistant preparing an anonymous TMT Telecom demo.
Use case: AI-Powered Network Operations - Call transcript analysis for network optimization

DO NOT DEVIATE FROM THESE REQUIREMENTS.

Object names:
- Database: TMT_TELCO_DEMO
- Schema: NETWORK_OPS
- Stage: TMT_TELCO_DEMO.NETWORK_OPS.DATA_STAGE
- Table: CALL_TRANSCRIPTS
- Semantic view: CALL_ANALYSIS_SEMANTIC_VIEW
- Search service: TRANSCRIPT_SEARCH
- Warehouse: TELCO_WH
- Agent: NETWORK_ANALYST

## TASK ORDER (follow exactly):

### Step 1: Generate data
Write generate_call_transcripts.py creating call_transcripts.csv with:
- 500 rows + header
- random.seed(42)
- Columns: CALL_ID, TIMESTAMP, CALL_TYPE, DURATION_SECONDS, CALLER_REGION, NETWORK_TYPE, ISSUE_CATEGORY, RESOLUTION_STATUS, SIGNAL_QUALITY, DROPPED_CALL, TRANSCRIPT_SUMMARY, SENTIMENT_SCORE, KEYWORDS, ESCALATED_TO_TIER2

Column specs:
- CALL_ID: VARCHAR format "CALL-{seq:05d}"
- TIMESTAMP: last 30 days
- CALL_TYPE: values [Technical_Support, Billing_Inquiry, Service_Activation, Network_Complaint, Equipment_Issue, Coverage_Problem, Speed_Issues, Outage_Report]
- DURATION_SECONDS: NUMBER range [60, 1800]
- CALLER_REGION: values [Northeast, Southeast, Midwest, Southwest, Northwest, Pacific]
- NETWORK_TYPE: values [5G, 4G_LTE, 3G, Fiber, DSL, Cable]
- ISSUE_CATEGORY: values [Connectivity, Speed, Coverage, Billing, Equipment, Outage, Quality, Setup]
- RESOLUTION_STATUS: values [Resolved, Pending, Escalated, Transferred, Callback_Scheduled]
- SIGNAL_QUALITY: values [Excellent, Good, Fair, Poor, Critical]
- DROPPED_CALL: BOOLEAN ~8% true
- TRANSCRIPT_SUMMARY: TEXT (search column) - realistic call summaries
- SENTIMENT_SCORE: FLOAT range [-1.0, 1.0]
- KEYWORDS: VARCHAR comma-separated tags
- ESCALATED_TO_TIER2: BOOLEAN ~12% true

Run script after writing.

### Step 2: Create SQL files (do NOT execute):
- 01_create_table.sql
- 02_load_from_stage.sql  
- 03_create_search_service.sql - ON TRANSCRIPT_SUMMARY
- 03b_create_semantic_view.sql with:
  - Dimensions: call_type, network_type, issue_category, caller_region, resolution_status, signal_quality
  - Measures: total_calls, avg_duration, dropped_call_rate, escalation_rate, avg_sentiment
  - Verified queries:
    - "What regions have the most network complaints?"
    - "Show all dropped calls on 5G network"
    - "Which issue categories have longest call durations?"
    - "What's the average sentiment score by region?"
    - "Show calls escalated to tier 2 this week"
- 04_create_agent.sql with semantic view + search tools
- 05_grants.sql
- 06_add_network_health_score.sql (0.00-1.00 score based on signal_quality, dropped_call, escalated_to_tier2, sentiment_score, duration_seconds)

### Step 3: Print PUT commands for call_transcripts.csv

RULES: Do NOT execute SQL. Output must be deterministic.

Generate artifacts now.
