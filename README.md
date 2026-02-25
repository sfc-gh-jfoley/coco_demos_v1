# TMT Demo Framework for Snowflake Cortex

Single-shot executable prompts that generate complete demo environments for Technology, Media, and Telecom verticals.

## Quick Start

1. Copy any prompt from `generated/` into Cortex Code CLI
2. Execute - creates tables, data, search service, semantic view, and agent
3. Demo ready in ~60 seconds

## Structure

```
deployment/
├── config/           # Vertical configurations (telco, media, tech)
├── modules/          # Use case definitions (contact_center, viewer_engagement, etc.)
├── generated/        # Ready-to-run single-shot prompts
├── rules/            # DDL syntax rules to prevent errors
├── scripts/          # Prompt generation utilities
├── splash_pages/     # HTML landing page templates
└── Research/         # TMT industry research & customer data
```

## Available Demos

| Vertical | Use Case | Prompt |
|----------|----------|--------|
| Telecom | Contact Center AI | `telco_contact_center.prompt.md` |
| Telecom | Network Call Analysis | `telco_call_transcripts.prompt.md` |
| Telecom | Revenue Assurance | `telco_revenue_assurance.prompt.md` |
| Telecom | Data Clean Room | `telco_cleanroom.prompt.md` |
| Media | Viewer Engagement | `media_viewer_engagement.prompt.md` |
| Media | Subscriber Analytics | `media_subscriber_analytics.prompt.md` |
| Media | Ad Inventory | `media_ad_inventory.prompt.md` |
| Tech | ML Model Registry | `tech_model_registry.prompt.md` |

## Generate New Prompts

```bash
python scripts/generate_prompts.py
```

## DDL Syntax Rules

The `rules/cortex_ddl_syntax.md` file contains critical syntax patterns for:
- Cortex Search Service (subquery pattern)
- Semantic Views (no VERIFIED_QUERIES in DDL)
- Agents (WAREHOUSE placement)

## Target Customers

- **Telecom**: Verizon, AT&T, T-Mobile, Comcast, Charter
- **Media**: Disney, NBCUniversal, Paramount, WarnerMedia
- **Tech**: Microsoft, Cisco, Salesforce, SAP, Adobe

## Requirements

- Snowflake account with Cortex features enabled
- Cortex Code CLI
- SYSADMIN role (or equivalent with CREATE AGENT privileges)
