import {test,expect} from "@playwright/test";
test("disclosure evidence connects issuer and source filings",async({page})=>{
 await page.goto("/intelligence/");
 await page.locator("#company").selectOption("AAPL");
 const region=page.getByRole("region",{name:"Disclosure evidence chain"});
 await expect(region.getByRole("button",{name:/Previous 10-K/})).toBeEnabled();
 await region.getByRole("button",{name:/Previous 10-K/}).click();
 await expect(region.getByRole("link",{name:"Original SEC filing"})).toHaveAttribute("href",/^https:\/\/www\.sec\.gov\/Archives\//);
 await region.getByRole("button",{name:/Item 1A comparison/}).click();
 await expect(region.getByRole("link",{name:/SEC filing ·/})).toHaveCount(2);
 await expect(region.getByText(/not an assessment of materiality/)).toBeVisible();
});
test("disclosure graph does not invent missing relationships",async({page})=>{
 await page.route("**/filing-intelligence.json",r=>r.fulfill({status:503,body:"Unavailable"}));
 await page.goto("/intelligence/");
 const region=page.getByRole("region",{name:"Disclosure evidence chain"});
 await expect(region.getByText("Snapshot unavailable.")).toBeVisible();
 await expect(region.getByRole("button",{name:/Previous 10-K/})).toBeDisabled();
 await expect(region.getByRole("button",{name:/Item 1A comparison/})).toBeDisabled();
});
