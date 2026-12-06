import json
from pathlib import Path

home = Path.home()
matches = []
for metadata in home.rglob("qwen-extension.json"):
    data = json.loads(metadata.read_text())
    if data.get("name") == "giky-api-qwen-code":
        matches.append(data)
extension, = matches
assert extension["version"] == "0.1.0"
server = extension["mcpServers"]["giky-api-catalog"]
assert server["httpUrl"] == "https://gikyapi.com/mcp"
assert server["includeTools"] == ["list_models", "get_model"]
print(json.dumps({"extensionEnabled": True, "version": extension["version"], "allowedTools": server["includeTools"]}))
