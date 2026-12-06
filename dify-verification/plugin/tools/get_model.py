import re

from dify_plugin import Tool
from catalog import read_catalog


class GetModel(Tool):
    def _invoke(self, tool_parameters):
        slug = tool_parameters.get("slug")
        if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,127}", slug):
            raise ValueError("Provide a model slug from List Models.")
        catalog = read_catalog()
        match = next((model for model in catalog["models"] if model.get("slug") == slug), None)
        if match is None:
            raise ValueError("No model in the public catalog matches that slug.")
        fields = ("slug", "name", "generationAvailable", "parameters", "prices")
        yield self.create_json_message({"currency": catalog["currency"], **{k: match.get(k) for k in fields}})
