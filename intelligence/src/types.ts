export type Relationship = "SEC filings" | "Industry" | "Financial metrics" | "Peers" | "Risk themes" | "Capital structure";
export interface MetricRecord { period?: string | null; label?: string | null; source: string; values: Record<string, number>; priorYear?: Record<string, number> }
export interface Company { ticker: string; name: string; sector: string; industry: string; country: string; cik: string; secStatus: string; latestFiling: {form:string;date:string;url:string}|null; annual:MetricRecord|null; quarterly:MetricRecord|null; capital:MetricRecord|null; research:{businessModel?:string|null;risks:string[];source:string}|null }
export interface Dataset { generatedAt:string|null; companies:Company[] }
