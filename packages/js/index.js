// Penny Records client: business, industry and public records for AI agents, sold by the call.
// Zero dependencies. Node 18+, Deno, Bun and edge runtimes (anything with fetch).
// Keep your key server-side: never ship it in browser code.

export const API_ORIGIN = "https://api.pennyrecords.com";
export const MCP_URL = `${API_ORIGIN}/mcp`;
export const VERSION = "0.1.0";

export class PennyRecordsError extends Error {
  constructor(message, { status, charged = false, retry = false, body } = {}) {
    super(message);
    this.name = "PennyRecordsError";
    /** HTTP status from the API. 401 = missing or bad key, 402 = out of free calls and credit. */
    this.status = status;
    /** Failed calls are never charged; this is false unless the API says otherwise. */
    this.charged = charged;
    /** True when the source was briefly unavailable and a retry may work. */
    this.retry = retry;
    this.body = body;
  }
}

/**
 * const pr = new PennyRecords({ apiKey: process.env.PENNY_RECORDS_API_KEY });
 * const { tools } = await pr.findTool("is this contractor licensed in Florida");
 * const answer = await pr.call("get_flood_zone", { address: "10 Ocean Ave, Milford, CT 06460" });
 */
export class PennyRecords {
  constructor({ apiKey, baseUrl = API_ORIGIN, fetch: fetchImpl, userAgent } = {}) {
    const env = typeof process !== "undefined" && process.env ? process.env : {};
    this.apiKey = apiKey ?? env.PENNY_RECORDS_API_KEY ?? env.PENNY_KEY;
    this.baseUrl = baseUrl.replace(/\/+$/, "");
    this._fetch = fetchImpl ?? globalThis.fetch.bind(globalThis);
    this._ua = userAgent ?? `penny-records-js/${VERSION}`;
    this._routes = undefined;
  }

  _headers(extra = {}) {
    return {
      Accept: "application/json",
      "User-Agent": this._ua,
      ...(this.apiKey ? { Authorization: `Bearer ${this.apiKey}` } : {}),
      ...extra,
    };
  }

  async _send(method, path, body) {
    const res = await this._fetch(this.baseUrl + path, {
      method,
      headers: this._headers(body ? { "Content-Type": "application/json" } : {}),
      body: body ? JSON.stringify(body) : undefined,
    });
    const text = await res.text();
    let data;
    try {
      data = text ? JSON.parse(text) : {};
    } catch {
      data = { error: text };
    }
    if (!res.ok) {
      let msg = data?.error ?? `HTTP ${res.status}`;
      if (res.status === 401 && !this.apiKey) msg += " Set PENNY_RECORDS_API_KEY (get a key with 100 free calls at https://pennyrecords.com/account).";
      throw new PennyRecordsError(msg, { status: res.status, charged: data?.charged === true, retry: !!data?.retry, body: data });
    }
    return data;
  }

  /** Every tool: name, REST path, method, price in cents. Read once from the public OpenAPI file. */
  async listTools() {
    if (!this._routes) {
      const spec = await this._send("GET", "/openapi.json");
      const routes = new Map();
      for (const [path, ops] of Object.entries(spec.paths ?? {})) {
        for (const [method, op] of Object.entries(ops)) {
          if (!op?.operationId) continue;
          routes.set(op.operationId, {
            name: op.operationId,
            summary: op.summary ?? "",
            // Path inputs ({ticker}) may also go in the JSON body, so post to the bare path.
            path: path.replace(/\/\{[^}]+\}$/, ""),
            method: method.toUpperCase(),
            priceCents: op["x-price-usd-cents"] ?? null,
            perRow: op["x-price-unit"] === "row",
          });
        }
      }
      this._routes = routes;
    }
    return [...this._routes.values()];
  }

  /** Free. Describe the task in plain words; get the best tools with price, inputs and an example call. */
  async findTool(task, { limit } = {}) {
    return this.call("find_tool", { task, ...(limit ? { limit } : {}) });
  }

  /** Free. A tool's inputs. */
  async toolSchema(tool) {
    await this.listTools();
    const r = this._routes.get(tool);
    if (!r) throw new PennyRecordsError(`Unknown tool "${tool}". Try findTool("what you need").`, { status: 404 });
    return r;
  }

  /**
   * Run any tool by its MCP name with its arguments. Arguments travel in a POST body, never the URL.
   * Every answer includes "sources" (links to where the data came from): show them to your users.
   */
  async call(tool, args = {}) {
    await this.listTools();
    const r = this._routes.get(tool);
    if (!r) throw new PennyRecordsError(`Unknown tool "${tool}". Try findTool("what you need") or see https://pennyrecords.com/tools.`, { status: 404 });
    return this._send("POST", r.path, args);
  }
}

export default PennyRecords;
