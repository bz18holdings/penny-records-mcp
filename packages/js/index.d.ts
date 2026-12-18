export declare const API_ORIGIN: string;
export declare const MCP_URL: string;
export declare const VERSION: string;

export declare class PennyRecordsError extends Error {
  /** HTTP status. 401 = missing or bad key, 402 = out of free calls and credit. */
  status?: number;
  /** Failed calls are never charged. */
  charged: boolean;
  /** True when the source was briefly unavailable and a retry may work. */
  retry: boolean;
  body?: unknown;
}

export interface ToolInfo {
  name: string;
  summary: string;
  path: string;
  method: string;
  /** Price per call (or per row when perRow) in US cents; 0 = free. */
  priceCents: number | null;
  perRow: boolean;
}

export interface PennyRecordsOptions {
  /** Defaults to the PENNY_RECORDS_API_KEY environment variable. Keep it server-side. */
  apiKey?: string;
  baseUrl?: string;
  fetch?: typeof fetch;
  userAgent?: string;
}

/** Every answer is an object that includes `sources`: links to where the data came from. */
export type Answer = Record<string, unknown> & { sources?: unknown; next_steps?: unknown };

export declare class PennyRecords {
  constructor(options?: PennyRecordsOptions);
  apiKey?: string;
  /** Every tool with its price, read from the public OpenAPI file. */
  listTools(): Promise<ToolInfo[]>;
  /** Free. Best tools for a task described in plain words. */
  findTool(task: string, options?: { limit?: number }): Promise<Answer>;
  toolSchema(tool: string): Promise<ToolInfo>;
  /** Run any tool by its MCP name, e.g. call("get_flood_zone", { address: "..." }). */
  call(tool: string, args?: Record<string, unknown>): Promise<Answer>;
}

export default PennyRecords;
