# Telecom: Revenue Assurance Demo

**Estimated Build Time: ~2 minutes**

## Business Use Case
AI-powered revenue leakage detection and billing integrity analysis for telecom operators.

## What Gets Built

| Object | Name | Purpose |
|--------|------|---------|
| Database | `TMT_TELCO_DEMO` | Demo container |
| Schema | `BUSINESS_OPS` | Business operations domain |
| Table | `BILLING_RECORDS` | 5,000 billing records |
| Table | `LEAKAGE_ALERTS` | Detected anomalies |
| Semantic View | `REVENUE_SEMANTIC_VIEW` | Natural language analytics |
| Agent | `REVENUE_ANALYST` | AI analyst for revenue assurance |

## Data Model

### Table: BILLING_RECORDS
| Column | Type | Description |
|--------|------|-------------|
| BILLING_ID | VARCHAR | Unique ID |
| CUSTOMER_ID | VARCHAR | Customer identifier |
| BILLING_DATE | DATE | Billing cycle date |
| SERVICE_TYPE | VARCHAR | Voice, Data, SMS, Roaming |
| USAGE_AMOUNT | NUMBER | Usage quantity |
| BILLED_AMOUNT | DECIMAL | Amount charged |
| EXPECTED_AMOUNT | DECIMAL | Expected charge |
| VARIANCE | DECIMAL | Difference |
| VARIANCE_PCT | FLOAT | Variance percentage |
| FLAG_STATUS | VARCHAR | OK, Warning, Critical |

### Table: LEAKAGE_ALERTS
| Column | Type | Description |
|--------|------|-------------|
| ALERT_ID | VARCHAR | Alert identifier |
| LEAKAGE_TYPE | VARCHAR | Unbilled, Underbilled, Rate_Error |
| AMOUNT_AT_RISK | DECIMAL | Potential revenue loss |
| ROOT_CAUSE | VARCHAR | Identified cause |

## Sample Questions for Agent

**Analytics (Semantic View):**
- "What's the total revenue at risk this month?"
- "Show leakage by service type"
- "Which rate plans have highest variance?"
- "Trend of billing errors over time"

## Key Metrics
- **Records Analyzed**: 5,000 billing records
- **Leakage Rate**: ~2-5% of revenue
- **Top Issue**: Data usage underbilling
- **Alert Volume**: ~150 critical flags

## Run the Demo
```
cat generated/telco_revenue_assurance.prompt.md | cortex
```
