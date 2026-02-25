# Telecom: Data Clean Room Demo

**Estimated Build Time: ~2 minutes**

## Business Use Case
Privacy-preserving analytics collaboration between telco and advertising partners using Snowflake Data Clean Rooms.

## What Gets Built

| Object | Name | Purpose |
|--------|------|---------|
| Database | `TMT_TELCO_DEMO` | Demo container |
| Schema | `CLEANROOM` | Clean room domain |
| Table | `SUBSCRIBER_SEGMENTS` | Anonymized subscriber data |
| Table | `CAMPAIGN_OVERLAP` | Cross-party match results |
| Semantic View | `CLEANROOM_SEMANTIC_VIEW` | Natural language analytics |
| Agent | `CLEANROOM_ANALYST` | AI analyst for clean room insights |

## Data Model

### Table: SUBSCRIBER_SEGMENTS
| Column | Type | Description |
|--------|------|-------------|
| HASHED_ID | VARCHAR | Privacy-safe identifier |
| AGE_BAND | VARCHAR | 18-24, 25-34, 35-44, etc. |
| REGION | VARCHAR | Geographic region |
| DEVICE_TYPE | VARCHAR | iOS, Android, Feature_Phone |
| DATA_USAGE_TIER | VARCHAR | Low, Medium, High, Ultra |
| TENURE_MONTHS | NUMBER | Customer tenure |
| SEGMENT | VARCHAR | Marketing segment |

### Table: CAMPAIGN_OVERLAP
| Column | Type | Description |
|--------|------|-------------|
| CAMPAIGN_ID | VARCHAR | Partner campaign |
| OVERLAP_COUNT | NUMBER | Matched subscribers |
| MATCH_RATE | FLOAT | Match percentage |
| SEGMENT | VARCHAR | Segment matched |

## Sample Questions for Agent

**Analytics (Semantic View):**
- "What's the match rate by segment?"
- "Show overlap by age band"
- "Which campaigns have highest reach?"
- "Compare iOS vs Android overlap"

## Key Metrics
- **Subscribers**: 10,000 anonymized records
- **Avg Match Rate**: ~15-25%
- **Segments**: 8 marketing segments
- **Privacy**: No PII exposed

## Run the Demo
```
cat generated/telco_cleanroom.prompt.md | cortex
```
