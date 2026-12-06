import json
from pathlib import Path

output = Path("execution.log").read_text()
decoder = json.JSONDecoder()
for line_offset in (i for i in range(len(output)) if output[i] == "{" and (i == 0 or output[i - 1] == "\n")):
    try:
        candidate, _ = decoder.raw_decode(output[line_offset:])
    except json.JSONDecodeError:
        continue
    if isinstance(candidate, dict) and isinstance(candidate.get("data"), dict) and "resultData" in candidate["data"]:
        execution = candidate
        break
else:
    raise SystemExit("n8n did not emit structured execution data.\n" + output)
result = execution["data"]["resultData"]
assert not result.get("error"), result.get("error")
run = result["runData"]["Compare Conditional Price Rows"][0]
item = run["data"]["main"][0][0]["json"]
assert item["currency"] == "USD"
assert item["comparedRows"] == {"before": 1, "after": 1}
assert item["changeCount"] == 1
change, = item["changes"]
assert change["type"] == "increased" and change["feeChanged"] is True
assert change["before"]["amount"] == "0.100000" and change["after"]["amount"] == "0.125000"
print(json.dumps({"nativeWorkflowVerified": True, "output": item}, indent=2))
