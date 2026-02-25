# Telecom: Contact Center AI Demo

**Estimated Build Time: ~4 minutes**

## Business Use Case
AI-powered contact center optimization with next-best-action recommendations and customer experience scoring.

## What Gets Built

| Object | Name | Purpose |
|--------|------|---------|
| Database | `TMT_TELCO_DEMO` | Demo container |
| Schema | `CUSTOMER_EXP` | Customer experience domain |
| Table | `CONTACT_CENTER_INTERACTIONS` | 1,500 customer interactions |
| Search Service | `INTERACTION_SEARCH` | Semantic search over resolution notes |
| Semantic View | `CONTACT_CENTER_SEMANTIC_VIEW` | Natural language analytics |
| Agent | `CX_ANALYST` | AI analyst combining SQL + search |

## Data Model

### Table: CONTACT_CENTER_INTERACTIONS
| Column | Type | Description |
|--------|------|-------------|
| INTERACTION_ID | VARCHAR | Unique ID (CCI-000001) |
| TIMESTAMP | TIMESTAMP | Contact datetime |
| CUSTOMER_ID | VARCHAR | Customer identifier |
| AGENT_ID | VARCHAR | Agent identifier (AGT-XXX) |
| CHANNEL | VARCHAR | Voice, Chat, Email, Social, Video, SMS, Self_Service |
| CONTACT_REASON | VARCHAR | Billing, Technical, Plan Change, Complaint, etc. |
| SENTIMENT_REALTIME | VARCHAR | Real-time sentiment detection |
| HANDLE_TIME_SECONDS | NUMBER | Call/chat duration |
| WAIT_TIME_SECONDS | NUMBER | Time in queue |
| FIRST_CONTACT_RESOLUTION | BOOLEAN | Resolved on first contact (~72%) |
| CSAT_SCORE | NUMBER | Customer satisfaction 1-5 |
| NEXT_BEST_ACTION_SUGGESTED | VARCHAR | AI-recommended action |
| NBA_ACCEPTED | BOOLEAN | Agent accepted recommendation (~65%) |
| UPSELL_CONVERTED | BOOLEAN | Upsell successful (~12%) |
| RESOLUTION_NOTES | TEXT | Free-text resolution summary |
| EXPERIENCE_SCORE | FLOAT | Computed CX score (0-1) |

## Sample Questions for Agent

**Analytics (Semantic View):**
- "What's our first contact resolution rate by channel?"
- "Show agents with highest CSAT scores"
- "Which contact reasons have longest handle times?"
- "What's the NBA acceptance rate by agent?"

**Search (Resolution Notes):**
- "Find interactions where customers mentioned competitor pricing"
- "Show escalations involving billing disputes"
- "Find examples of successful retention saves"

## Key Metrics
- **FCR Rate**: ~72% first contact resolution
- **Avg CSAT**: 3.0 out of 5
- **NBA Acceptance**: ~65% of recommendations followed
- **Upsell Conversion**: ~12%

## Run the Demo
```
# Copy prompt to Cortex Code CLI
cat generated/telco_contact_center.prompt.md | cortex

# Or execute directly
cortex < generated/telco_contact_center.prompt.md
```
