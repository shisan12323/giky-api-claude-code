from dify_plugin import Tool
from catalog import OPERATIONS, read_catalog


class ListModels(Tool):
    def _invoke(self, tool_parameters):
        operation = tool_parameters.get("operation")
        if operation not in OPERATIONS:
            raise ValueError("Choose a supported image or video operation.")
        catalog = read_catalog()
        results = []
        for model in catalog["models"]:
            if model.get("generationAvailable") is not True:
                continue
            prices = [row for row in model.get("prices", []) if row.get("operation") == operation]
            if prices:
                results.append({"slug": model["slug"], "name": model["name"], "prices": prices})
            if len(results) == 20:
                break
        yield self.create_json_message({"currency": catalog["currency"], "models": results, "limit": 20})
