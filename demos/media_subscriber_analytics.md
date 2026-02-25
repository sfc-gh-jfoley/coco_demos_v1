# Media: Subscriber Analytics Demo

**Estimated Build Time: ~4 minutes**

## Business Use Case
Subscriber lifecycle analytics for streaming services - churn prediction, engagement patterns, and retention optimization.

## What Gets Built

| Object | Name | Purpose |
|--------|------|---------|
| Database | `TMT_MEDIA_DEMO` | Demo container |
| Schema | `SUBSCRIBERS` | Subscriber domain |
| Table | `SUBSCRIBER_EVENTS` | 3,000 subscriber events |
| Search Service | `SUBSCRIBER_SEARCH` | Semantic search over notes |
| Semantic View | `SUBSCRIBER_SEMANTIC_VIEW` | Natural language analytics |
| Agent | `SUBSCRIBER_ANALYST` | AI analyst for subscriber insights |

## Data Model

### Table: SUBSCRIBER_EVENTS
| Column | Type | Description |
|--------|------|-------------|
| EVENT_ID | VARCHAR | Unique event ID |
| SUBSCRIBER_ID | VARCHAR | Subscriber identifier |
| EVENT_DATE | DATE | Event date |
| EVENT_TYPE | VARCHAR | Signup, Upgrade, Downgrade, Cancel, Pause |
| SUBSCRIPTION_TIER | VARCHAR | Free, Basic, Standard, Premium |
| TENURE_DAYS | NUMBER | Days as subscriber |
| MONTHLY_VIEWS | NUMBER | Content viewed |
| ENGAGEMENT_SCORE | FLOAT | Engagement metric |
| CHURN_RISK | VARCHAR | Low, Medium, High |
| CANCEL_REASON | VARCHAR | Price, Content, Competition, Other |
| NOTES | TEXT | Free-text notes |

## Sample Questions for Agent

**Analytics (Semantic View):**
- "What's our churn rate by subscription tier?"
- "Show upgrade vs downgrade trends"
- "Which tenure cohorts have highest engagement?"
- "Top cancel reasons this month"

**Search (Notes):**
- "Find subscribers who mentioned competitor"
- "Show cancellations due to price"
- "Find successful win-back attempts"

## Key Metrics
- **Events**: 3,000 subscriber events
- **Churn Rate**: ~5% monthly
- **Top Cancel Reason**: Price (35%)
- **Premium Mix**: ~22%

## Run the Demo
```
cat generated/media_subscriber_analytics.prompt.md | cortex
```
