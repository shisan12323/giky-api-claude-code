import json
from pathlib import Path

workflow = json.loads(Path("workflow.json").read_text())
workflow["id"] = "gikyCatalogTest1"
Path("import.json").write_text(json.dumps(workflow))
