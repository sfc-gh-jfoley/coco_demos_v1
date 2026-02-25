You are a Snowflake Cortex Code CLI assistant preparing an anonymous TMT Telecom demo.
Use case: Contact Center AI - Next best action and experience optimization

DO NOT DEVIATE FROM THESE REQUIREMENTS.

Object names:
- Database: TMT_TELCO_DEMO
- Schema: CUSTOMER_EXP
- Stage: TMT_TELCO_DEMO.CUSTOMER_EXP.DATA_STAGE
- Table: CONTACT_CENTER_INTERACTIONS
- Semantic view: CONTACT_CENTER_SEMANTIC_VIEW
- Search service: INTERACTION_SEARCH
- Warehouse: TELCO_WH
- Agent: CX_ANALYST

## TASK ORDER (follow exactly):

### Step 1: Generate data
Write generate_contact_center.py creating contact_center_interactions.csv with:
- 1500 rows + header
- random.seed(42)
- Columns: INTERACTION_ID, TIMESTAMP, CUSTOMER_ID, AGENT_ID, CHANNEL, CONTACT_REASON, SENTIMENT_REALTIME, HANDLE_TIME_SECONDS, WAIT_TIME_SECONDS, FIRST_CONTACT_RESOLUTION, CSAT_SCORE, NEXT_BEST_ACTION_SUGGESTED, NBA_ACCEPTED, UPSELL_CONVERTED, RESOLUTION_NOTES

Column specs:
- INTERACTION_ID: VARCHAR format "CCI-{seq:06d}"
- TIMESTAMP: last 30 days
- CUSTOMER_ID: VARCHAR format "CUST-{random:8}"
- AGENT_ID: VARCHAR format "AGT-{random:3}"
- CHANNEL: values [Voice, Chat, Email, Social, Video, SMS, Self_Service]
- CONTACT_REASON: values [Billing_Question, Technical_Support, Plan_Change, Complaint, Cancel_Request, New_Service, Status_Check]
- SENTIMENT_REALTIME: values [Very_Negative, Negative, Neutral, Positive, Very_Positive]
- HANDLE_TIME_SECONDS: NUMBER range [60, 1800]
- WAIT_TIME_SECONDS: NUMBER range [0, 600]
- FIRST_CONTACT_RESOLUTION: BOOLEAN ~72% true
- CSAT_SCORE: NUMBER range [1, 5] ~30% NULL
- NEXT_BEST_ACTION_SUGGESTED: VARCHAR specific actions
- NBA_ACCEPTED: BOOLEAN ~65% true
- UPSELL_CONVERTED: BOOLEAN ~12% true
- RESOLUTION_NOTES: TEXT (search column)

Run script after writing.

### Step 2: Create SQL files (do NOT execute):
- 01_create_table.sql
- 02_load_from_stage.sql  
- 03_create_search_service.sql - ON RESOLUTION_NOTES
- 03b_create_semantic_view.sql with:
  - Dimensions: channel, contact_reason, sentiment_realtime, agent_id
  - Measures: total_interactions, avg_handle_time, avg_wait_time, fcr_rate, avg_csat, nba_acceptance_rate
  - Verified queries:
    - "What's our first contact resolution rate by channel?"
    - "Show agents with highest CSAT scores"
    - "Which contact reasons have longest handle times?"
    - "What's the NBA acceptance rate by agent?"
    - "Show sentiment trends over time"
- 04_create_agent.sql with semantic view + search tools
- 05_grants.sql
- 06_add_experience_score.sql (0.00-1.00 based on first_contact_resolution, sentiment_realtime, handle_time_seconds, csat_score)

### Step 3: Print PUT commands for contact_center_interactions.csv

RULES: Do NOT execute SQL. Output must be deterministic.

Generate artifacts now.
