import {test,expect} from "@playwright/test";
test("automatic filing pilot shows original sources and generated metrics",async({page})=>{
 await page.goto("/filings/");
 const region=page.getByRole("region",{name:"Automatic filing comparison"});
 await expect(region.locator("#auto-filing-company")).toBeVisible();
 await region.locator("#auto-filing-company").selectOption("MSFT");
 await expect(region.getByRole("link",{name:"Original SEC filing"})).toHaveCount(2);
 await expect(region.getByText("Not a live feed",{exact:false})).toBeVisible();
 await expect(region.getByText("Not a materiality assessment",{exact:false})).toBeVisible();
});
test("automatic filing pilot handles unavailable snapshot",async({page})=>{
 await page.route("**/filing-intelligence.json",r=>r.fulfill({status:503,body:"Unavailable"}));
 await page.goto("/filings/");
 await expect(page.getByText("Automated comparison snapshot unavailable.",{exact:false})).toBeVisible();
 await expect(page.getByRole("button",{name:"Compare disclosures"})).toBeVisible();
});
