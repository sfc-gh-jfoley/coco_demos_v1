# Media: Ad Inventory Optimization Demo

**Estimated Build Time: ~2 minutes**

## Business Use Case
Programmatic advertising inventory management and yield optimization for media companies.

## What Gets Built

| Object | Name | Purpose |
|--------|------|---------|
| Database | `TMT_MEDIA_DEMO` | Demo container |
| Schema | `MONETIZATION` | Ad monetization domain |
| Table | `AD_INVENTORY` | 2,500 ad slots |
| Table | `CAMPAIGN_PERFORMANCE` | Campaign results |
| Semantic View | `AD_SEMANTIC_VIEW` | Natural language analytics |
| Agent | `AD_ANALYST` | AI analyst for yield optimization |

## Data Model

### Table: AD_INVENTORY
| Column | Type | Description |
|--------|------|-------------|
| SLOT_ID | VARCHAR | Unique slot ID |
| CONTENT_ID | VARCHAR | Associated content |
| SLOT_POSITION | VARCHAR | Pre-roll, Mid-roll, Post-roll, Banner |
| PLATFORM | VARCHAR | Mobile, Web, CTV, FAST |
| AUDIENCE_SEGMENT | VARCHAR | Target audience |
| IMPRESSIONS | NUMBER | Available impressions |
| FILL_RATE | FLOAT | % slots filled |
| CPM | DECIMAL | Cost per thousand |
| REVENUE | DECIMAL | Realized revenue |
| DATE | DATE | Inventory date |

### Table: CAMPAIGN_PERFORMANCE
| Column | Type | Description |
|--------|------|-------------|
| CAMPAIGN_ID | VARCHAR | Campaign identifier |
| ADVERTISER | VARCHAR | Brand name |
| SPEND | DECIMAL | Campaign spend |
| IMPRESSIONS | NUMBER | Delivered impressions |
| CLICKS | NUMBER | Click count |
| CTR | FLOAT | Click-through rate |
| COMPLETION_RATE | FLOAT | Video completion |

## Sample Questions for Agent

**Analytics (Semantic View):**
- "What's the average fill rate by platform?"
- "Show CPM trends over time"
- "Which slot positions have highest yield?"
- "Compare CTV vs Mobile performance"

## Key Metrics
- **Inventory**: 2,500 ad slots
- **Avg Fill Rate**: ~78%
- **Avg CPM**: $12-18
- **Top Platform**: CTV (highest CPM)

## Run the Demo
```
cat generated/media_ad_inventory.prompt.md | cortex
```
