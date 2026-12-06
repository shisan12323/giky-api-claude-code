import hashlib
import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
home = Path.home()
publisher = json.loads((root / "plugin.json").read_text())
paths = [p for p in (home / ".kiro").rglob("plugin.json")
         if p.is_file() and json.loads(p.read_text()).get("name") == publisher["name"]]
assert paths, f"Did not find {publisher['name']} in the Kiro-managed directory"
expected = {path.parent.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in (root / "skills").glob("*/SKILL.md")}
assert len(expected) == 20
for manifest in paths:
    saved = manifest.parent
    observed = {path.parent.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in (saved / "skills").glob("*/SKILL.md")}
    if observed == expected:
        data = json.loads((saved / "mcp.json").read_text())
        assert data["mcpServers"]["giky-api"]["url"] == "https://gikyapi.com/mcp"
        break
else:
    raise RuntimeError("The installed skills did not match the published files")
print(json.dumps({"installedPower": publisher["name"], "skillsMatched": len(expected), "configuredMcp": "https://gikyapi.com/mcp", "sessionStarted": False}))
