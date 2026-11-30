export type Scenario={revenue:number;cost:number;opex:number;debt:number;rate:number;growth:number;inflation:number;expenseChange:number;rateShock:number;repricing:number};
export const baseline:Scenario={revenue:100,cost:55,opex:25,debt:40,rate:5,growth:0,inflation:0,expenseChange:0,rateShock:0,repricing:50};
export function simulate(s:Scenario){
 if(Object.values(s).some(v=>!Number.isFinite(v))||s.revenue<=0||s.cost<0||s.opex<0||s.debt<0||s.rate<0||s.growth< -100||s.inflation< -100||s.expenseChange< -100||s.repricing<0||s.repricing>100||s.rate+s.rateShock<0)throw Error("Invalid scenario assumptions");
 const base=s.revenue-s.cost-s.opex-s.debt*s.rate/100;
 const revenue=s.revenue*(1+s.growth/100),cost=s.cost*(1+s.inflation/100),opex=s.opex*(1+s.expenseChange/100);
 const interest=s.debt*(s.rate+s.rateShock*s.repricing/100)/100;
 const operating=revenue-cost-opex,pretax=operating-interest;
 return {base,revenue,cost,opex,interest,operating,pretax,delta:pretax-base,margin:revenue>0?100*operating/revenue:null};
}
