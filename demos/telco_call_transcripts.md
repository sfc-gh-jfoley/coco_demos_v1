# Telecom: Network Call Transcripts Demo

**Estimated Build Time: ~3 minutes**

## Business Use Case
AI-driven network operations center analyzing call transcripts from field technicians and NOC engineers to identify patterns, predict issues, and optimize resolution.

## What Gets Built

| Object | Name | Purpose |
|--------|------|---------|
| Database | `TMT_TELCO_DEMO` | Demo container |
| Schema | `NETWORK_OPS` | Network operations domain |
| Table | `CALL_TRANSCRIPTS` | 500 technician call transcripts |
| Search Service | `TRANSCRIPT_SEARCH` | Semantic search over transcripts |
| Semantic View | `NETWORK_OPS_SEMANTIC_VIEW` | Natural language analytics |
| Agent | `NETWORK_ANALYST` | AI analyst for network operations |

## Data Model

### Table: CALL_TRANSCRIPTS
| Column | Type | Description |
|--------|------|-------------|
| CALL_ID | VARCHAR | Unique ID (CALL-000001) |
| TIMESTAMP | TIMESTAMP | Call datetime |
| TECHNICIAN_ID | VARCHAR | Field tech identifier |
| REGION | VARCHAR | Geographic region |
| CALL_TYPE | VARCHAR | Outage, Maintenance, Install, Escalation |
| ISSUE_CATEGORY | VARCHAR | Fiber, Wireless, Equipment, Software |
| SEVERITY | VARCHAR | Critical, High, Medium, Low |
| DURATION_MINUTES | NUMBER | Call length |
| RESOLUTION_STATUS | VARCHAR | Resolved, Escalated, Pending |
| TRANSCRIPT | TEXT | Full call transcript |
| EQUIPMENT_MENTIONED | VARCHAR | Equipment referenced |
| ROOT_CAUSE | VARCHAR | Identified root cause |

## Sample Questions for Agent

**Analytics (Semantic View):**
- "What are the most common issue categories by region?"
- "Show average resolution time by severity"
- "Which technicians handle the most critical issues?"
- "Trend of outages over the past month"

**Search (Transcripts):**
- "Find calls mentioning fiber cuts"
- "Show escalations involving equipment failures"
- "Find transcripts where weather was a factor"

## Key Metrics
- **Call Volume**: 500 transcripts
- **Resolution Rate**: ~68% resolved on first call
- **Avg Duration**: 15 minutes
- **Critical Issues**: ~10% of calls

## Run the Demo
```
cat generated/telco_call_transcripts.prompt.md | cortex
```
