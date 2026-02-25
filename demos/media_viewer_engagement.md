# Media: Viewer Engagement Analytics Demo

**Estimated Build Time: ~3 minutes**

## Business Use Case
Content performance analytics for streaming platforms - understand viewer behavior, optimize content recommendations, and maximize engagement.

## What Gets Built

| Object | Name | Purpose |
|--------|------|---------|
| Database | `TMT_MEDIA_DEMO` | Demo container |
| Schema | `CONTENT` | Content analytics domain |
| Table | `VIEWER_ENGAGEMENT` | 2,000 viewing sessions |
| Search Service | `CONTENT_SEARCH` | Semantic search over titles/descriptions |
| Semantic View | `CONTENT_SEMANTIC_VIEW` | Natural language analytics |
| Agent | `CONTENT_ANALYST` | AI analyst for content performance |

## Data Model

### Table: VIEWER_ENGAGEMENT
| Column | Type | Description |
|--------|------|-------------|
| SESSION_ID | VARCHAR | Unique viewing session |
| VIEWER_ID | VARCHAR | Anonymous viewer identifier |
| CONTENT_ID | VARCHAR | Content identifier |
| CONTENT_TITLE | VARCHAR | Title of content |
| CONTENT_TYPE | VARCHAR | Movie, Series, Documentary, Live |
| GENRE | VARCHAR | Action, Comedy, Drama, etc. |
| PLATFORM | VARCHAR | Mobile, Web, Smart_TV, Console |
| START_TIME | TIMESTAMP | Session start |
| WATCH_DURATION_MINUTES | NUMBER | Time watched |
| CONTENT_LENGTH_MINUTES | NUMBER | Total content length |
| COMPLETION_RATE | FLOAT | % of content watched |
| ENGAGEMENT_SCORE | FLOAT | Computed engagement metric |
| REGION | VARCHAR | Viewer region |
| SUBSCRIPTION_TIER | VARCHAR | Free, Basic, Premium |

## Sample Questions for Agent

**Analytics (Semantic View):**
- "What's the average completion rate by content type?"
- "Which genres have highest engagement on mobile?"
- "Show top performing content this week"
- "Compare Premium vs Basic viewer behavior"

**Search (Content):**
- "Find content similar to 'action thriller'"
- "Show documentaries about technology"
- "Find highly engaging series"

## Key Metrics
- **Sessions**: 2,000 viewing events
- **Avg Completion**: ~65%
- **Top Platform**: Smart TV (42%)
- **Premium Viewers**: ~28%

## Run the Demo
```
cat generated/media_viewer_engagement.prompt.md | cortex
```
