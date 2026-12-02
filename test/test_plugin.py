"""Structure and client tests that run without the Dify SDK (it needs native wheels): python -m unittest discover -s test"""
import glob, json, os, py_compile, sys, unittest, urllib.error
from unittest import mock
import yaml

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)
import foxapis_client as c  # noqa: E402


class Fake:
    def __init__(self, body): self.body = body
    def read(self): return self.body.encode("utf8")
    def __enter__(self): return self
    def __exit__(self, *a): return False


class Plugin(unittest.TestCase):
    def test_nine_tools_all_valid_yaml_and_python(self):
        ymls = sorted(glob.glob(os.path.join(ROOT, "tools", "*.yaml")))
        self.assertEqual(len(ymls), 9)
        for y in ymls:
            d = yaml.safe_load(open(y, encoding="utf8"))
            self.assertTrue(d["identity"]["name"]); self.assertTrue(d["description"]["llm"])
            self.assertNotRegex(d["description"]["llm"], r"(?i)\b(always|you must|ignore)\b")
            py_compile.compile(d["extra"]["python"]["source"].replace("tools/", os.path.join(ROOT, "tools") + os.sep), doraise=True)
        for p in glob.glob(os.path.join(ROOT, "*.py")) + glob.glob(os.path.join(ROOT, "provider", "*.py")):
            py_compile.compile(p, doraise=True)

    def test_manifest_and_provider_list_every_tool(self):
        m = yaml.safe_load(open(os.path.join(ROOT, "manifest.yaml"), encoding="utf8"))
        self.assertEqual(m["plugins"]["tools"], ["provider/foxapis.yaml"])
        self.assertTrue(os.path.exists(os.path.join(ROOT, "_assets", m["icon"])))
        pr = yaml.safe_load(open(os.path.join(ROOT, "provider", "foxapis.yaml"), encoding="utf8"))
        self.assertEqual(len(pr["tools"]), 9)
        for t in pr["tools"]: self.assertTrue(os.path.exists(os.path.join(ROOT, t)))

    def test_api_call_sends_bearer_and_json(self):
        seen = {}
        def fake(req, timeout=0):
            seen["url"] = req.full_url; seen["auth"] = req.get_header("Authorization"); seen["body"] = json.loads(req.data)
            return Fake('{"ok": 1}')
        with mock.patch("urllib.request.urlopen", fake):
            out = c.call_api("fxp_live_X", "/v1/find_email", {"domain": "a.com"})
        self.assertEqual(out, {"ok": 1}); self.assertEqual(seen["url"], "https://api.foxapis.com/v1/find_email")
        self.assertEqual(seen["auth"], "Bearer fxp_live_X"); self.assertEqual(seen["body"], {"domain": "a.com"})

    def test_mcp_call_and_error(self):
        with mock.patch("urllib.request.urlopen", lambda r, timeout=0: Fake(json.dumps({"result": {"content": [{"text": '{"n": 2}'}]}}))):
            self.assertEqual(c.call_mcp("free_warn_search", {"employer": "x"}), {"n": 2})
        def boom(r, timeout=0):
            raise urllib.error.HTTPError("u", 402, "x", {}, Fake("not enough credits"))
        with mock.patch("urllib.request.urlopen", boom):
            with self.assertRaisesRegex(RuntimeError, "FoxAPIs 402: not enough credits"):
                c.call_api("k", "/v1/x", {})


if __name__ == "__main__":
    unittest.main()
