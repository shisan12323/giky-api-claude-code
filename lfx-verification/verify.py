import json
import sys
from pathlib import Path
from lfx.schema.data import Data
from lfx_giky_media_review.giky_media_review.price_review import GikyMediaPriceReview

registry = json.loads(Path(sys.argv[1]).read_text())
assert "giky_media_review" in json.dumps(registry), registry
price = {"operation": "text-to-video", "unit": "second", "amount": "0.100000"}
model = {"slug": "synthetic-clip", "generationAvailable": True, "prices": [price]}

def check(rows, ceiling):
    catalog = Data(data={"currency": "USD", "models": [{**model, "prices": rows}]})
    node = GikyMediaPriceReview(catalog=catalog, slug="synthetic-clip", operation="text-to-video", unit="second", ceiling=ceiling)
    result = node.review_price()
    assert isinstance(result, Data)
    return result.data

assert check([price], "0.10")["decision"] == "within_unit_ceiling"
assert check([price], "0.099")["decision"] == "over_ceiling"
assert check([price, {**price, "amount": "0.20"}], "0.10")["decision"] == "review_conditions"
assert check([{**price, "unit": "job"}], "0.10")["decision"] == "no_match"
assert check([{**price, "inputImageFee": {"amount": "0.02", "free": 0}}], "0.20")["decision"] == "review_conditions"
print(json.dumps({"installedBundleDiscovered": True, "runtimeChecksPassed": 5, "fixture": "synthetic catalog"}))
