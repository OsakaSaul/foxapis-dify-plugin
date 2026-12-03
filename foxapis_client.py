"""The two ways a FoxAPIs action is called. Plain urllib: the plugin has no HTTP dependency of its own."""
import json
import urllib.error
import urllib.request

API = "https://api.foxapis.com"
UA = "FoxAPIs-Dify-Plugin/0.1 (+https://github.com/OsakaSaul/foxapis-dify-plugin)"   # urllib's own agent is refused by the site's edge (Cloudflare 1010)
MCP = "https://foxapis.com/mcp"


def _send(req: urllib.request.Request) -> str:
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            return res.read().decode("utf8")
    except urllib.error.HTTPError as e:  # an API error is a tool error with the API's own words
        raise RuntimeError("FoxAPIs %s: %s" % (e.code, e.read().decode("utf8", "replace")[:300]))


def call_api(key: str, path: str, args: dict) -> dict:
    req = urllib.request.Request(API + path, data=json.dumps(args).encode("utf8"), method="POST",
                                 headers={"content-type": "application/json", "authorization": "Bearer " + key, "user-agent": UA})
    return json.loads(_send(req))


def call_mcp(tool: str, args: dict) -> dict:
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": args}}
    req = urllib.request.Request(MCP, data=json.dumps(body).encode("utf8"), method="POST",
                                 headers={"content-type": "application/json", "accept": "application/json, text/event-stream", "user-agent": UA})
    text = _send(req)
    line = text if text.startswith("{") else next((l[5:] for l in text.splitlines() if l.startswith("data:")), "{}")
    out = json.loads(line)
    if "error" in out:
        raise RuntimeError("FoxAPIs: " + out["error"].get("message", "error"))
    first = (out.get("result", {}).get("content") or [{}])[0].get("text")
    try:
        return json.loads(first) if first else out.get("result", {})
    except ValueError:
        return {"text": first}
