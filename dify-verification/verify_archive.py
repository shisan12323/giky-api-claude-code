import hashlib
import json
import sys
import zipfile
from pathlib import Path

path, = Path(sys.argv[1]).glob("*.difypkg")
expected = {"manifest.yaml", "main.py", "requirements.txt", "_assets/icon.svg", "README.md", "PRIVACY.md",
            "catalog.py", "provider/giky_catalog.py", "provider/giky_catalog.yaml", "tools/list_models.py",
            "tools/list_models.yaml", "tools/get_model.py", "tools/get_model.yaml"}
with zipfile.ZipFile(path) as package:
    files = {entry.filename for entry in package.infolist() if not entry.is_dir()}
    assert files == expected, {"missing": sorted(expected-files), "unexpected": sorted(files-expected)}
    assert package.testzip() is None
print(json.dumps({"package": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "fileCount": len(files)}))
