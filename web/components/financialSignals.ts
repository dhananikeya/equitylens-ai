import type {MetricRecord} from "./types";
export type Signal={metric:string;current:number;previous:number;change:number|null;direction:string;flag:boolean;unit:"relative"|"pp";reason:string};
const finite=(n:unknown):n is number=>typeof n==="number"&&Number.isFinite(n);
export function financialSignals(record:MetricRecord|null):Signal[]{
 if(!record?.period||!record.label||!record.priorYear||!/^https:\/\/www\.sec\.gov\/Archives\//i.test(record.source))return [];
 const a=record.values,b=record.priorYear,out:Signal[]=[];
 for(const metric of ["revenue","gross_profit","operating_income","net_income"]){
  const current=a[metric],previous=b[metric];
  if(!finite(current)||!finite(previous))continue;
  const transition=previous<0&&current>0?"Loss to profit":previous>0&&current<0?"Profit to loss":"";
  const change=previous>0&&current>=0?(current-previous)/previous*100:null;
  const flag=!!transition||(change!==null&&Math.abs(change)>=25);
  out.push({metric,current,previous,change,direction:current>previous?"Increase":current<previous?"Decrease":"Unchanged",flag,unit:"relative",reason:transition||(change===null?"Relative percentage suppressed for zero/negative baseline or negative current value":flag?"Absolute YoY change at least 25%":"Below screening threshold")});
 }
 for(const metric of ["gross_profit","operating_income","net_income"]){
  if(!finite(a.revenue)||!finite(b.revenue)||a.revenue<=0||b.revenue<=0||!finite(a[metric])||!finite(b[metric]))continue;
  const current=100*a[metric]/a.revenue,previous=100*b[metric]/b.revenue,change=current-previous;
  if(!finite(current)||!finite(previous)||!finite(change))continue;
  out.push({metric:metric+" margin",current,previous,change,direction:change>0?"Increase":change<0?"Decrease":"Unchanged",flag:Math.abs(change)>=5,unit:"pp",reason:Math.abs(change)>=5?"Absolute margin change at least 5 percentage points":"Below screening threshold"});
 }
 return out;
}
