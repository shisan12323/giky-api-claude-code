import json
import sys
from pathlib import Path
from importlib.metadata import version

from vibe.core.plugins import PluginResolver
from vibe.core.plugins.inspection import inspect_plugin

root = Path(sys.argv[1])
resolved = PluginResolver(plugin_dirs=[root], data_root_base=Path(sys.argv[2])).resolve()
inspected = inspect_plugin(root)
assert inspected.valid, inspected.to_json()
plugin, = resolved.plugins
assert plugin.name == "giky-api-visual-workflows", plugin.name
expected = {file.parent.name: file.read_bytes() for file in (root / "skills").glob("*/SKILL.md")}
skills = {skill.source_name: (root / skill.path).read_bytes() for skill in inspected.skills}
assert len(expected) == 20 and skills == expected, sorted(skills)
server, = resolved.mcp_servers
assert server.source_id == "giky-api"
assert server.server.url == "https://gikyapi.com/mcp"
assert not resolved.issues and not resolved.runtime_hooks, resolved.issues
print(json.dumps({"version": version("mistral-vibe"), "skillsResolved": len(skills), "configuredMcpServers": len(resolved.mcp_servers), "remoteMcpCalled": False}))
