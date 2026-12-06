import json
import time
from urllib.error import URLError
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:8188"
CLASS = "GikyCatalogPricing"
CATALOG = {
    "currency": "USD",
    "models": [
        {
            "slug": "synthetic-review",
            "name": "Synthetic fixture",
            "generationAvailable": False,
            "prices": [
                {"operation": "text-to-video", "resolution": "720p", "duration": 5, "unit": "second", "amount": "0.120000"},
                {"operation": "text-to-video", "resolution": "1080p", "duration": 5, "unit": "second", "amount": "0.220000"},
            ],
        }
    ],
}


def call(path, data=None):
    request = Request(BASE + path)
    if data is not None:
        request.add_header("Content-Type", "application/json")
        request.data = json.dumps(data).encode("utf-8")
    with urlopen(request, timeout=5) as response:
        return json.load(response)


for attempt in range(50):
    try:
        schema = call("/object_info/" + CLASS)
        break
    except URLError:
        time.sleep(2)
else:
    raise RuntimeError("ComfyUI did not start")
assert schema[CLASS]["output"] == ["STRING", "INT"], schema
graph = {
    "1": {
        "class_type": CLASS,
        "inputs": {
            "operation": "text-to-video",
            "model_slug": "synthetic-review",
            "resolution": "720p",
            "duration_seconds": 5,
            "catalog_json": json.dumps(CATALOG),
        },
    },
    "2": {"class_type": "PreviewAny", "inputs": {"source": ["1", 0]}},
    "3": {"class_type": "PreviewAny", "inputs": {"source": ["1", 1]}},
}
result = call("/prompt", {"prompt": graph})
prompt_id = result["prompt_id"]
for attempt in range(30):
    history = call("/history/" + prompt_id)
    if prompt_id in history:
        break
    time.sleep(1)
else:
    raise RuntimeError("ComfyUI did not complete the graph")
execution = history[prompt_id]
assert execution["status"]["status_str"] == "success", execution["status"]
outputs = execution["outputs"]
comparison = json.loads(outputs["2"]["text"][0])
assert outputs["3"]["text"] == ["1"], outputs["3"]
assert comparison["currency"] == "USD" and comparison["operation"] == "text-to-video", comparison
model, = comparison["matches"]
assert model["slug"] == "synthetic-review" and model["generationAvailable"] is False, model
row, = model["priceRows"]
assert row == CATALOG["models"][0]["prices"][0], row
print(json.dumps({"nativeComfyUI": "v0.47.0", "nodeLoaded": True, "executionStatus": "success", "output": comparison}, indent=2))
