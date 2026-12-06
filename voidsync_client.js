class VoidSyncClient {
  constructor(baseUrl, apiKey) {
    this.baseUrl = baseUrl.replace(/\/$/, "");
    this.apiKey = apiKey;
  }
  async _request(method, path, payload = null) {
    const res = await fetch(`${this.baseUrl}${path}`, {
      method,
      headers: { "Content-Type": "application/json", "X-VoidSync-Key": this.apiKey },
      body: payload ? JSON.stringify(payload) : null
    });
    return res.json();
  }
  health() { return this._request("GET", "/health"); }
  balance() { return this._request("GET", "/v1/balance"); }
  patch(index, value) { return this._request("POST", "/v1/patch", { index: Number(index), value: Number(value) }); }
  query(index) { return this._request("POST", "/v1/query", { index: Number(index) }); }
  renderBadge(selector) {
    if (typeof document === "undefined") return;
    const el = document.querySelector(selector);
    if (!el) return;
    el.innerHTML = `<a href="${this.baseUrl}/llms.txt" target="_blank" style="display:inline-flex;align-items:center;gap:6px;padding:6px 12px;background:#0f172a;color:#38bdf8;border:1px solid #1e293b;border-radius:8px;font-family:sans-serif;font-size:12px;text-decoration:none;">⚡ Live Delta Sync & Backup • 99% Data Saved via <b>VoidSync</b></a>`;
  }
}
if (typeof module !== "undefined") { module.exports = { VoidSyncClient }; }
