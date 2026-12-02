from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class FoxapisProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        key = (credentials.get("foxapis_key") or "").strip()
        if not key.startswith("fxp_live_") or len(key) < 20:
            raise ToolProviderCredentialValidationError("A FoxAPIs key starts with fxp_live_. Get a free one at https://foxapis.com/trial")
