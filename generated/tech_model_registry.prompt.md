You are a Snowflake Cortex Code CLI assistant preparing an anonymous TMT Tech demo.
Use case: ML Model Development - GPU-powered model deployment and monitoring

DO NOT DEVIATE FROM THESE REQUIREMENTS.

Object names:
- Database: TMT_TECH_DEMO
- Schema: ML_OPS
- Stage: TMT_TECH_DEMO.ML_OPS.DATA_STAGE
- Table: MODEL_REGISTRY
- Semantic view: MLOPS_SEMANTIC_VIEW
- Search service: MODEL_SEARCH
- Warehouse: TECH_WH
- Agent: MLOPS_ANALYST

## TASK ORDER (follow exactly):

### Step 1: Generate data
Write generate_model_registry.py creating model_registry.csv with:
- 800 rows + header
- random.seed(42)
- Columns: MODEL_ID, TIMESTAMP, MODEL_NAME, MODEL_TYPE, FRAMEWORK, ENVIRONMENT, GPU_TYPE, TRAINING_COST, INFERENCE_LATENCY_MS, ACCURACY_VALUE, DATA_DRIFT_SCORE, DEPLOYMENT_STATUS, REQUESTS_24H, ERRORS_24H, OWNER_TEAM, MODEL_CARD_NOTES

Column specs:
- MODEL_ID: VARCHAR format "MDL-{seq:05d}"
- TIMESTAMP: last 90 days
- MODEL_NAME: realistic ML model names
- MODEL_TYPE: values [Classification, Regression, Recommendation, NLP, Computer_Vision, Time_Series, Embedding, LLM_Fine_Tune]
- FRAMEWORK: values [PyTorch, TensorFlow, XGBoost, LightGBM, Scikit_Learn, HuggingFace, Custom]
- ENVIRONMENT: values [Development, Staging, Production, A_B_Test, Shadow]
- GPU_TYPE: values [A100, H100, V100, T4, None]
- TRAINING_COST: FLOAT range [10, 50000]
- INFERENCE_LATENCY_MS: NUMBER range [1, 5000]
- ACCURACY_VALUE: FLOAT range [0.70, 0.99]
- DATA_DRIFT_SCORE: FLOAT range [0.00, 0.50]
- DEPLOYMENT_STATUS: values [Active, Deprecated, Failed, Pending, Canary]
- REQUESTS_24H: NUMBER range [0, 10000000]
- ERRORS_24H: NUMBER range [0, 10000]
- OWNER_TEAM: values [ML_Platform, Product_ML, Research, Data_Science, Fraud_Team]
- MODEL_CARD_NOTES: TEXT (search column)

Run script after writing.

### Step 2: Create SQL files (do NOT execute):
- 01_create_table.sql
- 02_load_from_stage.sql  
- 03_create_search_service.sql - ON MODEL_CARD_NOTES
- 03b_create_semantic_view.sql with:
  - Dimensions: model_type, framework, environment, deployment_status, gpu_type, owner_team
  - Measures: total_models, active_models, avg_latency, avg_accuracy, total_training_cost, error_rate
  - Verified queries:
    - "What models have highest error rates?"
    - "Show production models with data drift"
    - "Which teams have most deployed models?"
    - "What's the average training cost by model type?"
    - "Which models need retraining?"
- 04_create_agent.sql with semantic view + search tools
- 05_grants.sql
- 06_add_model_health_score.sql (0.00-1.00 based on error_rate, data_drift_score, inference_latency_ms, accuracy_value)

### Step 3: Print PUT commands for model_registry.csv

RULES: Do NOT execute SQL. Output must be deterministic.

Generate artifacts now.
