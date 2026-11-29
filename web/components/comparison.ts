import type {MetricRecord} from "./types";
export function margin(record:MetricRecord|null, key:string):number|null{
 const revenue=record?.values.revenue, income=record?.values[key];
 return typeof revenue==="number" && revenue>0 && typeof income==="number" && Number.isFinite(income/revenue) ? 100*income/revenue:null;
}
export function growth(current:number|undefined, prior:number|undefined):number|null{
 return typeof current==="number" && typeof prior==="number" && prior>0 && Number.isFinite((current-prior)/prior) ? 100*(current-prior)/prior:null;
}
export function format(value:number|null|undefined,percent=false):string{
 if(value==null || !Number.isFinite(value)) return "N/A";
 return percent ? value.toFixed(1)+"%" : new Intl.NumberFormat("en-US",{notation:"compact",maximumFractionDigits:2}).format(value);
}
