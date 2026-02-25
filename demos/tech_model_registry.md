# Tech: ML Model Registry Demo

**Estimated Build Time: ~3 minutes**

## Business Use Case
Enterprise ML model lifecycle management - tracking models, versions, performance metrics, and deployment status.

## What Gets Built

| Object | Name | Purpose |
|--------|------|---------|
| Database | `TMT_TECH_DEMO` | Demo container |
| Schema | `ML_OPS` | MLOps domain |
| Table | `MODEL_REGISTRY` | 200 model versions |
| Table | `MODEL_METRICS` | Performance metrics |
| Search Service | `MODEL_SEARCH` | Semantic search over descriptions |
| Semantic View | `MODEL_SEMANTIC_VIEW` | Natural language analytics |
| Agent | `MLOPS_ANALYST` | AI analyst for model management |

## Data Model

### Table: MODEL_REGISTRY
| Column | Type | Description |
|--------|------|-------------|
| MODEL_ID | VARCHAR | Unique model ID |
| MODEL_NAME | VARCHAR | Model name |
| VERSION | VARCHAR | Version string |
| FRAMEWORK | VARCHAR | TensorFlow, PyTorch, XGBoost, sklearn |
| TASK_TYPE | VARCHAR | Classification, Regression, NLP, Vision |
| OWNER | VARCHAR | Team owner |
| CREATED_DATE | DATE | Registration date |
| STATUS | VARCHAR | Development, Staging, Production, Deprecated |
| DESCRIPTION | TEXT | Model description |
| TRAINING_DATA | VARCHAR | Dataset used |
| ARTIFACT_PATH | VARCHAR | Model artifact location |

### Table: MODEL_METRICS
| Column | Type | Description |
|--------|------|-------------|
| MODEL_ID | VARCHAR | Model reference |
| METRIC_DATE | DATE | Evaluation date |
| ACCURACY | FLOAT | Accuracy score |
| PRECISION | FLOAT | Precision score |
| RECALL | FLOAT | Recall score |
| F1_SCORE | FLOAT | F1 score |
| LATENCY_MS | NUMBER | Inference latency |
| DRIFT_SCORE | FLOAT | Data drift indicator |

## Sample Questions for Agent

**Analytics (Semantic View):**
- "Show all production models by team"
- "Which models have degraded performance?"
- "Compare accuracy across frameworks"
- "Show models with high drift scores"

**Search (Descriptions):**
- "Find models for customer churn"
- "Show NLP models for sentiment"
- "Find models trained on clickstream data"

## Key Metrics
- **Models**: 200 registered versions
- **Production**: ~35 active models
- **Avg Accuracy**: 0.87
- **Drift Alerts**: ~12% of models

## Run the Demo
```
cat generated/tech_model_registry.prompt.md | cortex
```
