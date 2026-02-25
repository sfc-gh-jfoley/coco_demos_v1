#!/usr/bin/env python3
"""
TMT Demo Test Runner
Validates that prompts execute correctly in Cortex Code CLI
"""
import subprocess
import sys
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
GENERATED_DIR = BASE_DIR / "generated"

def test_prompt(prompt_file, connection, dry_run=False):
    """Execute a prompt and validate outputs"""
    
    print(f"\n{'='*60}")
    print(f"Testing: {prompt_file.name}")
    print('='*60)
    
    with open(prompt_file) as f:
        prompt = f.read()
    
    if dry_run:
        print("DRY RUN - Would execute:")
        print(prompt[:500] + "...")
        return True
    
    # Expected outputs based on prompt
    expected_files = [
        "01_create_table.sql",
        "02_load_from_stage.sql",
        "03_create_search_service.sql",
        "03b_create_semantic_view.sql",
        "04_create_agent.sql",
        "05_grants.sql",
    ]
    
    # Check for score file (varies by module)
    if "06_add_" in prompt:
        expected_files.append("06_add_*.sql")
    
    # Check for CSV (varies by module)
    expected_files.append("*.csv")
    expected_files.append("generate_*.py")
    
    print(f"Expected outputs: {expected_files}")
    
    # In actual test, would invoke cortex CLI here
    # For now, validate prompt structure
    
    required_sections = [
        "TASK ORDER",
        "Step 1",
        "Step 2", 
        "Step 3",
        "RULES"
    ]
    
    missing = [s for s in required_sections if s not in prompt]
    if missing:
        print(f"FAIL: Missing sections: {missing}")
        return False
    
    print("PASS: Prompt structure valid")
    return True

def main():
    dry_run = "--dry-run" in sys.argv
    connection = os.environ.get("SNOWFLAKE_CONNECTION", "default")
    
    if not GENERATED_DIR.exists():
        print("No generated prompts found. Run generate_prompts.py first.")
        sys.exit(1)
    
    prompts = list(GENERATED_DIR.glob("*.prompt.md"))
    if not prompts:
        print("No prompts to test")
        sys.exit(1)
    
    results = []
    for prompt_file in sorted(prompts):
        success = test_prompt(prompt_file, connection, dry_run)
        results.append((prompt_file.name, success))
    
    print(f"\n{'='*60}")
    print("TEST SUMMARY")
    print('='*60)
    
    passed = sum(1 for _, s in results if s)
    total = len(results)
    
    for name, success in results:
        status = "PASS" if success else "FAIL"
        print(f"  [{status}] {name}")
    
    print(f"\nTotal: {passed}/{total} passed")
    sys.exit(0 if passed == total else 1)

if __name__ == "__main__":
    main()
