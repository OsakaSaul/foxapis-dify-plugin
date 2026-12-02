from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from foxapis_client import call_api, call_mcp


class FindFormDFilingsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        args = {k: v for k, v in tool_parameters.items() if v not in (None, "")}
        out = call_mcp("free_form_d_search", args)
        yield self.create_json_message(out)
