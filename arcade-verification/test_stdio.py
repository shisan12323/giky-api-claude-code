"""Verify that Arcade exposes and calls the example through the MCP wire protocol."""
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

operation = "text-to-video"
checked_row = {
    "operation": operation,
    "unit": "second",
    "amount": "0.100000",
    "resolution": "720p",
    "duration": 5,
    "when": {"quality": "standard"},
    "inputImageFee": {"amount": "0.020000", "free": 1},
}
fixture = {"currency": "USD", "models": [
    {"slug": "synthetic-video", "generationAvailable": True, "prices": [
        checked_row,
        {**checked_row, "amount": "0.100000001"},
        {**checked_row, "amount": "0.050000", "unit": "video"},
    ]},
    {"slug": "synthetic-disabled", "generationAvailable": False, "prices": [checked_row]},
]}


async def main():
    parameters = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("server.py"))])
    async with stdio_client(parameters) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            tool, = tools.tools
            assert "shortlist" in tool.name.lower(), tool.name
            assert tool.output_schema is not None, tool
            request = {
                "catalog_json": json.dumps(fixture),
                "operation": operation,
                "billing_unit": "second",
                "max_unit_price_usd": "0.100000000",
            }
            result = await session.call_tool(tool.name, request)
            assert not result.is_error, result
            report = result.structured_content
            assert report is not None, result
            assert report["currency"] == "USD" and report["matching_rows"] == 1, report
            row, = report["rows"]
            assert row["model_slug"] == "synthetic-video" and row["unit_amount_usd"] == "0.100000", row
            assert json.loads(row["conditions_json"]) == checked_row["when"]
            assert json.loads(row["input_image_fee_json"]) == checked_row["inputImageFee"]
            invalid = await session.call_tool(tool.name, {**request, "max_unit_price_usd": "0.10 USD"})
            assert invalid.is_error, invalid
            print(json.dumps({"tool": tool.name, "wireTests": 3, "report": report}, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
