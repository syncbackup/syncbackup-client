import json
import urllib.request
import urllib.error

class VoidSyncClient:
    """شريحة الاندماج المضمّن (VoidSync Embedded SDK) — بدون أي مكتبات خارجية"""
    def __init__(self, base_url: str, api_key: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

    def _request(self, method: str, path: str, payload: dict = None) -> dict:
        url = f"{self.base_url}{path}"
        headers = {
            "Content-Type": "application/json",
            "X-VoidSync-Key": self.api_key,
            "User-Agent": "VoidSync-Embedded-SDK/1.0"
        }
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore")
            try:
                return json.loads(body)
            except Exception:
                return {"error": f"HTTP_{e.code}", "details": body}
        except Exception as e:
            return {"error": "CONNECTION_FAILED", "details": str(e)}

    def health(self) -> dict:
        return self._request("GET", "/health")

    def balance(self) -> dict:
        return self._request("GET", "/v1/balance")

    def patch(self, index: int, value: int) -> dict:
        return self._request("POST", "/v1/patch", {"index": int(index), "value": int(value)})

    def query(self, index: int) -> dict:
        return self._request("POST", "/v1/query", {"index": int(index)})
