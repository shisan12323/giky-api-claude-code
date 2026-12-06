from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys


def main(directory):
    exe = directory / "jan"
    if not exe.is_file():
        candidates = [file for file in directory.glob("jan-*/jan") if file.is_file()]
        assert len(candidates) == 1, candidates
        exe = candidates[0]
    workspace = directory / "fresh-workspace"
    workspace.mkdir()
    env = {
        **os.environ,
        "GIT_CONFIG_COUNT": "2",
        "GIT_CONFIG_KEY_0": f"url.file://{directory / 'jan-source'}.insteadOf",
        "GIT_CONFIG_VALUE_0": "https://github.com/shisan12323/giky-api-claude-code",
        "GIT_CONFIG_KEY_1": f"url.file://{directory / 'jan-source'}.insteadOf",
        "GIT_CONFIG_VALUE_1": "https://github.com/shisan12323/giky-api-claude-code.git",
    }

    def jan(*args):
        result = subprocess.run([str(exe), *args], cwd=workspace, env=env, capture_output=True, text=True, timeout=25)
        assert result.returncode == 0, (args, result.stdout, result.stderr)
        return result.stdout

    official = "https://github.com/shisan12323/giky-api-claude-code/tree/main/plugins/giky-api"
    version = jan("--version").strip()
    assert "0.8.8" in version, version
    jan("plugin", "install", official, "--project", str(workspace))
    report = json.loads(jan("plugin", "list", "--project", str(workspace), "--json"))
    assert "giky" in json.dumps(report).casefold(), report
    path = Path.home()/".jan/projects"
    candidates = [manifest.parent.parent for manifest in path.rglob("plugins/*/.claude-plugin/plugin.json")]
    assert len(candidates) == 1, candidates
    installed = candidates[0]
    manifest = json.loads((installed/".claude-plugin/plugin.json").read_text())
    assert manifest.get("name") == "giky-api", manifest
    expected = json.loads(Path(__file__).with_name("jan-skill-sha256.json").read_text())
    actual = {file.parent.name: sha256(file.read_bytes()).hexdigest()
              for file in sorted((installed/"skills").glob("*/SKILL.md"))}
    assert actual == expected and len(actual) == 20, actual
    assert (installed/".mcp.json").is_file()
    print("Jan Agent installed the existing first-party plugin and matched the 20 source skills. MCP was not enabled.")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
