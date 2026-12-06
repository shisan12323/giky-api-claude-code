"""Report exact price rows for one Giky API catalog selection."""
from decimal import Decimal, InvalidOperation

from lfx.custom.custom_component.component import Component
from lfx.io import DataInput, MessageTextInput, Output
from lfx.schema.data import Data


class GikyMediaPriceReview(Component):
    display_name = "Review Media Unit Price"
    description = "Check one Giky API catalog snapshot before an image or video generation request."
    icon = "ListChecks"
    name = "GikyMediaPriceReview"
    inputs = [
        DataInput(name="catalog", display_name="Saved Giky Catalog"),
        MessageTextInput(name="slug", display_name="Model Slug", required=True),
        MessageTextInput(name="operation", display_name="Operation", required=True, value="text-to-video"),
        MessageTextInput(name="unit", display_name="Billing Unit", required=True, value="second"),
        MessageTextInput(name="ceiling", display_name="USD Unit Price Ceiling", required=True),
    ]
    outputs = [Output(name="review", display_name="Price Review", method="review_price")]

    def review_price(self) -> Data:
        catalog = self.catalog.data
        if catalog.get("currency") != "USD" or not isinstance(catalog.get("models"), list):
            raise ValueError("Provide a USD Giky API catalog snapshot with a models list.")
        try:
            ceiling = Decimal(self.ceiling)
        except InvalidOperation:
            raise ValueError("Provide a nonnegative USD unit price ceiling.") from None
        if not ceiling.is_finite() or ceiling < 0:
            raise ValueError("Provide a nonnegative USD unit price ceiling.")

        model = next((entry for entry in catalog["models"] if entry["slug"] == self.slug), None)
        rows = []
        if model and model.get("generationAvailable") is True:
            rows = [
                row for row in model["prices"]
                if row.get("operation") == self.operation and row.get("unit") == self.unit
            ]

        if len(rows) == 0:
            decision = "no_match"
        elif len(rows) > 1:
            decision = "review_conditions"
        else:
            row = rows[0]
            try:
                price = Decimal(row["amount"])
            except (InvalidOperation, TypeError, KeyError):
                raise ValueError("The catalog row has an invalid unit amount.") from None
            if not price.is_finite() or price < 0:
                raise ValueError("The catalog row has an invalid unit amount.")
            if price > ceiling:
                decision = "over_ceiling"
            elif row.get("inputImageFee") or row.get("when"):
                decision = "review_conditions"
            else:
                decision = "within_unit_ceiling"
        return Data(data={
            "model": self.slug,
            "operation": self.operation,
            "billing_unit": self.unit,
            "currency": catalog["currency"],
            "decision": decision,
            "candidate_price_rows": rows,
        })
