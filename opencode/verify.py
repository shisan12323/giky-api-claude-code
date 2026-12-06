import json
import os
import base64
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:4096"

def read(path):
    identity = base64.b64encode(("opencode:" + os.environ["OPENCODE_PASSWORD"]).encode()).decode()
    query = urlencode({"location[directory]": str(Path.cwd())})
    request = Request(BASE + path + "?" + query, headers={"Authorization": "Basic " + identity})
    with urlopen(request, timeout=10) as response:
        data = json.load(response)
        return data if path == "/api/location" else data["data"]


root = Path(sys.argv[1])
manifest = json.loads((root / "index.json").read_text())["skills"]
expected = {entry["name"]: (root / entry["name"] / "SKILL.md").read_text().split("\n---\n", 1)[1].strip() for entry in manifest}
assert len(expected) == 20
giky = {}
for attempt in range(40):
    try:
        location = read("/api/location")
        assert location["directory"] == str(Path.cwd()), location.get("directory")
        found = read("/api/skill")
        giky = {item["id"]: item["content"].strip() for item in found if item["id"].startswith("giky-")}
        if len(giky) == len(expected):
            break
        time.sleep(2)
    except HTTPError as error:
        raise RuntimeError(f"Loopback OpenCode API returned HTTP {error.code}") from None
    except (URLError, TimeoutError):
        time.sleep(2)
else:
    raise RuntimeError(f"OpenCode exposed {len(giky)} of {len(expected)} expected skills before the deadline")
assert giky == expected, {"expected": list(expected), "found": list(giky)}
mcp = next(entry for entry in read("/api/mcp") if entry.get("name", entry.get("id")) == "giky-api")
status = mcp["status"]
if isinstance(status, dict):
    status = status.get("status", status.get("type", status.get("_tag")))
assert status == "disabled", mcp
print(json.dumps({"loadedSkills": len(giky), "skillBodiesMatched": True, "mcpServerStatus": status}, indent=2))
