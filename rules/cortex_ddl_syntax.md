# Cortex Object DDL Syntax Rules

## Cortex Search Service

**WRONG:**
```sql
CREATE CORTEX SEARCH SERVICE db.schema.svc
ON db.schema.table(column)  -- Cannot reference table.column directly
...
```

**CORRECT:**
```sql
CREATE CORTEX SEARCH SERVICE db.schema.svc
ON column_name
ATTRIBUTES attr1, attr2
WAREHOUSE = my_wh
TARGET_LAG = '1 hour'
AS (
  SELECT column_name, attr1, attr2
  FROM db.schema.table
  WHERE column_name IS NOT NULL
);
```

---

## Semantic View

**WRONG:**
```sql
CREATE SEMANTIC VIEW db.schema.sv
  TABLES (...)
  DIMENSIONS (...)
  METRICS (...)
  VERIFIED_QUERIES (...)  -- NOT a DDL clause!
```

**CORRECT:**
```sql
CREATE SEMANTIC VIEW db.schema.sv
  TABLES (
    alias AS db.schema.table PRIMARY KEY (id_col)
  )
  DIMENSIONS (
    alias.dim_col AS DIM_NAME
  )
  METRICS (
    alias.metric_name AS AGG_EXPRESSION
  )
-- VQRs go in a separate YAML file, not in DDL
```

---

## Agent

**WRONG:**
```sql
CREATE AGENT db.schema.agent
  FROM SPECIFICATION $$
...
$$
  WAREHOUSE = my_wh;  -- WAREHOUSE cannot go after spec
```

**CORRECT (option 1 - no warehouse, uses session default):**
```sql
CREATE AGENT db.schema.agent
  FROM SPECIFICATION $$
models:
  orchestration: auto
tools:
  - tool_spec:
      type: cortex_analyst_text_to_sql
      name: ToolName
      description: Description here
tool_resources:
  ToolName:
    semantic_view: "db.schema.semantic_view"
$$
```

**CORRECT (option 2 - with warehouse):**
```sql
CREATE AGENT db.schema.agent
  WAREHOUSE = my_wh
  FROM SPECIFICATION $$
...
$$
```
