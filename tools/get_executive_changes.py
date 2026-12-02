from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from foxapis_client import call_api, call_mcp


class GetExecutiveChangesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        args = {k: v for k, v in tool_parameters.items() if v not in (None, "")}
        out = call_api(self.runtime.credentials["foxapis_key"], "/v1/executive_changes", args)
        yield self.create_json_message(out)
