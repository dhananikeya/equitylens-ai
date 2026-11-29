import type {Dataset,Company} from "./types";
export async function fetchSnapshot(base:string,signal:AbortSignal):Promise<Dataset>{
 const response=await fetch(base.replace(/\/$/,"")+"/api/snapshot",{signal,headers:{Accept:"application/json"}});
 if(!response.ok) throw new Error("Snapshot request failed");
 const data:unknown=await response.json();
 if(!data || typeof data!=="object" || !("companies" in data) || !Array.isArray(data.companies) || !data.companies.length) throw new Error("Invalid snapshot");
 const validRecord=(r:any)=>r===null || (r && typeof r.source==="string" && r.values && Object.values(r.values).every(v=>typeof v==="number" && Number.isFinite(v)));
 if(!data.companies.every((c:any)=>c && ["ticker","name","sector","industry","country","cik","secStatus"].every(k=>typeof c[k]==="string") && ["annual","quarterly","capital"].every(k=>validRecord(c[k])) && (c.research===null || (c.research && Array.isArray(c.research.risks) && c.research.risks.every((r:unknown)=>typeof r==="string") && typeof c.research.source==="string")) && (c.latestFiling===null || (c.latestFiling && ["form","date","url"].every(k=>typeof c.latestFiling[k]==="string"))))) throw new Error("Invalid company records");
 const generatedAt="generatedAt" in data && typeof data.generatedAt==="string"?data.generatedAt:null;
 return {generatedAt,companies:data.companies as Company[]};
}
