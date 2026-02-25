You are a Snowflake Cortex Code CLI assistant preparing an anonymous TMT Telecom demo.
Use case: Revenue Assurance - Billing anomaly detection and revenue leakage prevention

DO NOT DEVIATE FROM THESE REQUIREMENTS.

Object names:
- Database: TMT_TELCO_DEMO
- Schema: BUSINESS_OPS
- Stage: TMT_TELCO_DEMO.BUSINESS_OPS.DATA_STAGE
- Table: BILLING_TRANSACTIONS
- Semantic view: REVENUE_ASSURANCE_SEMANTIC_VIEW
- Search service: BILLING_SEARCH
- Warehouse: TELCO_WH
- Agent: REVENUE_ANALYST

## TASK ORDER (follow exactly):

### Step 1: Generate data
Write generate_billing_transactions.py creating billing_transactions.csv with:
- 1500 rows + header
- random.seed(42)
- Columns: TRANSACTION_ID, TIMESTAMP, ACCOUNT_ID, SUBSCRIBER_ID, PRODUCT_TYPE, BILLING_CODE, CHARGED_AMOUNT, EXPECTED_AMOUNT, VARIANCE_AMOUNT, VARIANCE_PCT, ANOMALY_TYPE, REVENUE_LEAKAGE_FLAG, ROOT_CAUSE, CORRECTION_STATUS, REVIEW_PRIORITY, INVESTIGATOR_NOTES

Column specs:
- TRANSACTION_ID: VARCHAR format "TXN-{seq:06d}"
- TIMESTAMP: last 60 days
- ACCOUNT_ID: VARCHAR format "ACC-{random:6}"
- SUBSCRIBER_ID: VARCHAR format "SUB-{random:8}"
- PRODUCT_TYPE: values [Voice_Plan, Data_Plan, Roaming, Premium_Services, Equipment_Lease, Overage_Charges, Promotions, Add_Ons]
- BILLING_CODE: VARCHAR codes like VC001, DP002
- CHARGED_AMOUNT: FLOAT range [0, 500]
- EXPECTED_AMOUNT: FLOAT based on product norms
- VARIANCE_AMOUNT: FLOAT difference
- VARIANCE_PCT: FLOAT percentage
- ANOMALY_TYPE: values [None, Undercharge, Overcharge, Duplicate, Missing, Rate_Mismatch, Usage_Discrepancy, System_Error]
- REVENUE_LEAKAGE_FLAG: BOOLEAN ~18% true
- ROOT_CAUSE: values [System_Integration, Rate_Configuration, Usage_Mediation, Provisioning_Error, Fraud_Suspect, Manual_Override, Unknown]
- CORRECTION_STATUS: values [Not_Required, Pending_Review, Under_Investigation, Corrected, Written_Off]
- REVIEW_PRIORITY: values [Critical, High, Medium, Low]
- INVESTIGATOR_NOTES: TEXT (search column)

Run script after writing.

### Step 2: Create SQL files (do NOT execute):
- 01_create_table.sql
- 02_load_from_stage.sql  
- 03_create_search_service.sql - ON INVESTIGATOR_NOTES
- 03b_create_semantic_view.sql with:
  - Dimensions: product_type, anomaly_type, root_cause, correction_status, review_priority
  - Measures: total_transactions, total_charged, total_expected, total_variance, leakage_count, leakage_rate
  - Verified queries:
    - "What's the total revenue leakage this month?"
    - "Show all critical priority anomalies"
    - "Which product types have highest variance?"
    - "What root causes are most common for undercharges?"
    - "Show duplicate billing patterns"
- 04_create_agent.sql with semantic view + search tools
- 05_grants.sql
- 06_add_leakage_risk_score.sql (0.00-1.00 based on variance_amount, anomaly_type, root_cause, review_priority)

### Step 3: Print PUT commands for billing_transactions.csv

RULES: Do NOT execute SQL. Output must be deterministic.

Generate artifacts now.
