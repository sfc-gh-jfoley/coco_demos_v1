#!/usr/bin/env python3
"""
TMT Demo Prompt Generator
Composes vertical configs + module definitions into single-shot prompts
"""
import json
import os
import sys
import re
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
CONFIG_DIR = BASE_DIR / "config"
MODULES_DIR = BASE_DIR / "modules"
OUTPUT_DIR = BASE_DIR / "generated"

def load_yaml(path):
    """Simple YAML parser for our limited format (no external deps)"""
    with open(path) as f:
        content = f.read()
    
    result = {}
    current_key = None
    current_list = None
    indent_stack = [(0, result)]
    
    for line in content.split('\n'):
        if not line.strip() or line.strip().startswith('#'):
            continue
        
        indent = len(line) - len(line.lstrip())
        stripped = line.strip()
        
        # Handle list items
        if stripped.startswith('- '):
            item = stripped[2:].strip()
            # Check if it's a key-value in list
            if ': ' in item and not item.startswith('"'):
                if current_list is None:
                    current_list = []
                    result[current_key] = current_list
                # Parse as dict item
                k, v = item.split(': ', 1)
                if current_list and isinstance(current_list[-1], dict):
                    current_list[-1][k] = parse_value(v)
                else:
                    current_list.append({k: parse_value(v)})
            else:
                if current_list is None:
                    current_list = []
                    result[current_key] = current_list
                current_list.append(parse_value(item))
        elif ': ' in stripped:
            current_list = None
            key, value = stripped.split(': ', 1)
            current_key = key
            if value:
                result[key] = parse_value(value)
            else:
                result[key] = {}
        elif stripped.endswith(':'):
            current_list = None
            current_key = stripped[:-1]
            result[current_key] = {}
    
    return result

def parse_value(v):
    """Parse a YAML value"""
    v = v.strip()
    if v.startswith('[') and v.endswith(']'):
        # List
        items = v[1:-1].split(', ')
        return [i.strip().strip('"\'') for i in items if i.strip()]
    if v.startswith('"') and v.endswith('"'):
        return v[1:-1]
    if v.startswith("'") and v.endswith("'"):
        return v[1:-1]
    if v.lower() == 'true':
        return True
    if v.lower() == 'false':
        return False
    try:
        if '.' in v:
            return float(v)
        return int(v)
    except ValueError:
        return v

def generate_prompt(vertical_config, module_config, base_config):
    """Generate a single-shot prompt from vertical + module configs"""
    
    db = vertical_config['database']
    wh = vertical_config['warehouse']
    schema = module_config['schema']
    table = module_config['table']
    search_svc = module_config['search_service']
    sem_view = module_config['semantic_view']
    agent = module_config['agent']
    rows = module_config['rows']
    use_case = module_config['use_case']
    
    # Build column definitions
    columns = module_config['columns']
    col_defs = []
    for c in columns:
        col_defs.append(f"- {c['name']}: {c.get('type', 'VARCHAR')}")
        if 'values' in c:
            col_defs.append(f"    values: {c['values']}")
        if 'range' in c:
            col_defs.append(f"    range: {c['range']}")
        if c.get('search_column'):
            col_defs.append(f"    (search column)")
    
    # Build verified queries
    vqs = "\n".join([f'  - "{q}"' for q in module_config['verified_queries']])
    
    # Build dimensions/measures
    dims = ", ".join(module_config['dimensions'])
    measures = module_config['measures']
    
    prompt = f'''You are a Snowflake Cortex Code CLI assistant preparing an anonymous TMT demo.
Use case: {use_case}

DO NOT DEVIATE FROM THESE REQUIREMENTS.

Object names:
- Database: {db}
- Schema: {schema}
- Stage: {db}.{schema}.DATA_STAGE
- Table: {table}
- Semantic view: {sem_view}
- Search service: {search_svc}
- Warehouse: {wh}
- Agent: {agent}

## TASK ORDER (follow exactly):

### Step 1: Generate data
Write generate_{table.lower()}.py creating {table.lower()}.csv with:
- {rows} rows + header
- random.seed({base_config['random_seed']})
- Columns: {", ".join([c['name'] for c in columns])}

Column specs:
{chr(10).join(col_defs)}

Run script after writing.

### Step 2: Create SQL files (do NOT execute):
- 01_create_table.sql
- 02_load_from_stage.sql  
- 03_create_search_service.sql - ON {next((c['name'] for c in columns if c.get('search_column')), columns[-1]['name'])}
- 03b_create_semantic_view.sql with:
  - Dimensions: {dims}
  - Measures: {", ".join(measures.keys())}
  - Verified queries:
{vqs}
- 04_create_agent.sql with semantic view + search tools
- 05_grants.sql
- 06_add_{module_config['score_column']['name'].lower()}.sql (0.00-1.00 score based on {", ".join(module_config['score_column']['factors'])})

### Step 3: Print PUT commands for {table.lower()}.csv

RULES: Do NOT execute SQL. Output must be deterministic.

Generate artifacts now.
'''
    return prompt

def main():
    if len(sys.argv) < 2:
        print("Usage: generate_prompts.py <vertical> [module]")
        print("Verticals: telco, media, tech")
        sys.exit(1)
    
    vertical = sys.argv[1]
    module_filter = sys.argv[2] if len(sys.argv) > 2 else None
    
    base_config = load_yaml(CONFIG_DIR / "base.yaml")
    vertical_config = load_yaml(CONFIG_DIR / f"{vertical}.yaml")
    
    OUTPUT_DIR.mkdir(exist_ok=True)
    
    for module_path in vertical_config['modules']:
        if module_filter and module_filter not in module_path:
            continue
            
        # Find module yaml
        parts = module_path.split('/')
        module_file = MODULES_DIR / parts[0] / f"{parts[1]}.yaml"
        
        if not module_file.exists():
            print(f"Warning: {module_file} not found, skipping")
            continue
            
        module_config = load_yaml(module_file)
        prompt = generate_prompt(vertical_config, module_config, base_config)
        
        out_file = OUTPUT_DIR / f"{vertical}_{parts[1]}.prompt.md"
        with open(out_file, 'w') as f:
            f.write(prompt)
        print(f"Generated: {out_file}")

if __name__ == "__main__":
    main()
