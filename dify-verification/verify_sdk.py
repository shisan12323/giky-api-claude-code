from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch
from dify_plugin.core.runtime import Session
from dify_plugin.core.server.stdio.request_reader import StdioRequestReader
from dify_plugin.core.server.stdio.response_writer import StdioResponseWriter
from dify_plugin.entities.tool import ToolRuntime
from tools.list_models import ListModels
from tools.get_model import GetModel

price = {"operation": "text-to-video", "unit": "second", "amount": "0.100000"}
model = {"slug": "synthetic-model", "name": "Synthetic", "generationAvailable": True,
         "prices": [price], "parameters": {"duration": {"type": "integer"}}}
catalog = {"currency": "USD", "models": [model, {**model, "slug": "disabled", "generationAvailable": False}]}
with ThreadPoolExecutor(max_workers=1) as executor:
    session = Session(session_id="test", executor=executor, reader=StdioRequestReader(), writer=StdioResponseWriter())
    runtime = ToolRuntime(credentials={}, user_id="test", session_id="test")
    list_tool = ListModels(runtime=runtime, session=session)
    model_tool = GetModel(runtime=runtime, session=session)
    with patch("tools.list_models.read_catalog", return_value=catalog), patch("tools.get_model.read_catalog", return_value=catalog):
        listed, = list_tool.invoke({"operation": "text-to-video"})
        assert listed.message.json_object["models"] == [{"slug": model["slug"], "name": model["name"], "prices": [price]}]
        looked_up, = model_tool.invoke({"slug": model["slug"]})
        assert looked_up.message.json_object["parameters"] == model["parameters"]
        assert looked_up.message.json_object["currency"] == "USD"
        try:
            list(model_tool.invoke({"slug": "not-present"}))
        except ValueError as error:
            assert "No model" in str(error)
        else:
            raise AssertionError("Unknown slug should fail")
print("Dify SDK: both tools returned correctly typed JSON, and unknown slug was rejected. Catalog transport was mocked.")
