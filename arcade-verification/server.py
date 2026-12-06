"""Arcade MCP example for shortlisting media catalog rows in a single billing unit."""
import json
import re
from decimal import Decimal
from typing import Annotated, Literal, TypedDict

from arcade_mcp_server import MCPApp

Operation = Literal["text-to-image", "image-to-image", "text-to-video", "image-to-video"]
AMOUNT = re.compile(r"\d{1,12}(?:\.\d{1,9})?")
MAX_SNAPSHOT_CHARACTERS = 2_000_000
app = MCPApp(name="giky_catalog_budget", version="0.1.0")


class PriceRow(TypedDict):
    model_slug: str
    unit_amount_usd: str
    resolution: str | None
    duration_seconds: int | None
    conditions_json: str
    input_image_fee_json: str


class Shortlist(TypedDict):
    currency: Literal["USD"]
    billing_unit: str
    matching_rows: int
    rows: list[PriceRow]


def decimal_amount(value: str) -> Decimal:
    if not isinstance(value, str) or not AMOUNT.fullmatch(value):
        raise ValueError("Use a nonnegative decimal amount with at most nine decimal places.")
    return Decimal(value)


@app.tool
def shortlist_unit_prices(
    catalog_json: Annotated[str, "A saved public Giky API catalog JSON response, without any keys."],
    operation: Annotated[Operation, "The media operation to review."],
    billing_unit: Annotated[str, "The exact unit in the catalog. Results never mix billing units."],
    max_unit_price_usd: Annotated[str, "Inclusive maximum USD unit price, as a decimal string."],
    limit: Annotated[int, "Maximum returned rows from 1 to 50. The total still includes all matches."] = 20,
) -> Shortlist:
    """Shortlist available media catalog rows under a unit-price ceiling before approval."""
    if len(catalog_json) > MAX_SNAPSHOT_CHARACTERS:
        raise ValueError("The saved catalog exceeds the snapshot size limit.")
    if not billing_unit.strip() or not 1 <= limit <= 50:
        raise ValueError("Specify a billing unit and a result limit from 1 to 50.")
    budget = decimal_amount(max_unit_price_usd)
    catalog = json.loads(catalog_json)
    if not isinstance(catalog, dict) or catalog.get("currency") != "USD" or not isinstance(catalog.get("models"), list):
        raise ValueError("Provide a USD catalog snapshot with a models list.")

    selected: list[tuple[Decimal, PriceRow]] = []
    for model in catalog["models"]:
        if model["generationAvailable"] is not True:
            continue
        for row in model["prices"]:
            if row.get("operation") != operation or row.get("unit") != billing_unit:
                continue
            amount = decimal_amount(row["amount"])
            if amount <= budget:
                selected.append((amount, {
                    "model_slug": model["slug"],
                    "unit_amount_usd": row["amount"],
                    "resolution": row.get("resolution"),
                    "duration_seconds": row.get("duration"),
                    "conditions_json": json.dumps(row.get("when", {}), sort_keys=True),
                    "input_image_fee_json": json.dumps(row.get("inputImageFee"), sort_keys=True),
                }))
    selected.sort(key=lambda item: (item[0], item[1]["model_slug"]))
    return {
        "currency": "USD",
        "billing_unit": billing_unit,
        "matching_rows": len(selected),
        "rows": [row for _, row in selected[:limit]],
    }


if __name__ == "__main__":
    app.run(transport="stdio")
