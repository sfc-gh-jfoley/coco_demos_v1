# Demo Catalog

Complete documentation for each TMT demo.

## Telecom Demos

| Demo | Use Case | Objects | Est. Time | Link |
|------|----------|---------|-----------|------|
| **Contact Center AI** | CX optimization & next-best-action | Table, Search, Semantic View, Agent | ~4 min | [Details](telco_contact_center.md) |
| **Network Call Transcripts** | NOC transcript analysis | Table, Search, Semantic View, Agent | ~3 min | [Details](telco_call_transcripts.md) |
| **Revenue Assurance** | Billing leakage detection | Tables, Semantic View, Agent | ~2 min | [Details](telco_revenue_assurance.md) |
| **Data Clean Room** | Privacy-preserving analytics | Tables, Semantic View, Agent | ~2 min | [Details](telco_cleanroom.md) |

## Media Demos

| Demo | Use Case | Objects | Est. Time | Link |
|------|----------|---------|-----------|------|
| **Viewer Engagement** | Content performance analytics | Table, Search, Semantic View, Agent | ~3 min | [Details](media_viewer_engagement.md) |
| **Subscriber Analytics** | Churn & lifecycle analysis | Table, Search, Semantic View, Agent | ~4 min | [Details](media_subscriber_analytics.md) |
| **Ad Inventory** | Yield optimization | Tables, Semantic View, Agent | ~2 min | [Details](media_ad_inventory.md) |

## Tech Demos

| Demo | Use Case | Objects | Est. Time | Link |
|------|----------|---------|-----------|------|
| **ML Model Registry** | Model lifecycle management | Tables, Search, Semantic View, Agent | ~3 min | [Details](tech_model_registry.md) |

## Total Workshop Time

| Option | Demos | Estimated Time |
|--------|-------|----------------|
| Quick Start | 1-2 demos | 5-10 minutes |
| Standard | 3-4 demos | 15-20 minutes |
| Full Workshop | All 8 demos | 30-40 minutes |

## Quick Start

Each demo creates:
1. **Table(s)** - Synthetic data (500-5000 rows, deterministic via `random.seed(42)`)
2. **Search Service** - Semantic search over text columns
3. **Semantic View** - Natural language SQL interface
4. **Agent** - AI analyst combining SQL + search tools

## Run Any Demo

```bash
# View the prompt
cat generated/<demo_name>.prompt.md

# Execute in Cortex Code CLI
cortex < generated/<demo_name>.prompt.md
```

## Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   config/*.yaml │  +  │ modules/*.yaml  │  →  │ generated/*.md  │
│   (vertical)    │     │  (use case)     │     │ (prompt)        │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                                                        ↓
                              ┌──────────────────────────────────────┐
                              │         Cortex Code CLI              │
                              │  ┌──────────┐  ┌──────────────────┐  │
                              │  │  Table   │  │  Search Service  │  │
                              │  └──────────┘  └──────────────────┘  │
                              │  ┌──────────────────┐  ┌──────────┐  │
                              │  │  Semantic View   │  │  Agent   │  │
                              │  └──────────────────┘  └──────────┘  │
                              └──────────────────────────────────────┘
```
