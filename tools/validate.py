"""Validate a rules file against the Gently Yonder Travel Rules Schema v1.

usage: pip install jsonschema && python tools/validate.py path/to/rules.json
"""
import json
import sys
from pathlib import Path

import jsonschema

schema = json.loads((Path(__file__).resolve().parent.parent / "v1" / "schema.json").read_text())
doc = json.loads(Path(sys.argv[1]).read_text())
errors = list(jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).iter_errors(doc))
for e in errors[:20]:
    print("/".join(map(str, e.path)) or "(root)", "-", e.message)
print(f"{len(doc.get('rules', []))} rules, {len(errors)} errors")
sys.exit(1 if errors else 0)
