import {test,expect} from "@playwright/test";
import {financialSignals} from "../components/financialSignals";
const record={period:"2026-07-31",label:"Q2 FY2027",source:"https://www.sec.gov/Archives/edgar/data/1/123456789012345678/test.htm",values:{revenue:150,gross_profit:75,operating_income:-5,net_income:10},priorYear:{revenue:100,gross_profit:40,operating_income:10,net_income:-5}};
test("financial screening thresholds and sign reversals",()=>{
 const signals=financialSignals(record);
 expect(signals.find(r=>r.metric==="revenue")?.change).toBe(50);
 expect(signals.find(r=>r.metric==="revenue")?.flag).toBe(true);
 expect(signals.find(r=>r.metric==="gross_profit margin")?.change).toBe(10);
 expect(signals.find(r=>r.metric==="operating_income")?.reason).toBe("Profit to loss");
 expect(signals.find(r=>r.metric==="net_income")?.reason).toBe("Loss to profit");
 expect(signals.find(r=>r.metric==="net_income")?.change).toBeNull();
 expect(financialSignals({...record,source:"https://example.com"})).toEqual([]);
 expect(financialSignals(null)).toEqual([]);
 expect(financialSignals({...record,priorYear:{revenue:0}}).find(r=>r.metric==="revenue")?.change).toBeNull();
});
test("financial screening displays curated quarterly comparison and flag filter",async({page})=>{
 await page.goto("/intelligence/");
 await expect(page.locator('#company option[value="DDOG"]')).toHaveCount(1);
 await page.locator("#company").selectOption("DDOG");
 const section=page.getByRole("region",{name:"Financial change screening"});
 await expect(section.getByText("Current period:",{exact:false})).toBeVisible();
 await expect(section.getByRole("link",{name:"Review source filing"})).toHaveAttribute("href",/^https:\/\/www\.sec\.gov\/Archives\//);
 await expect(section.getByRole("rowheader",{name:"revenue",exact:true})).toBeVisible();
 await section.getByRole("checkbox").check();
 await expect(section.getByRole("rowheader",{name:"revenue",exact:true})).toBeVisible();
 await expect(section.getByText(/Flags are not proof of fraud/)).toBeVisible();
});
