import {test,expect} from "@playwright/test";
test("company relationship explorer",async({page})=>{
 await page.goto("/");
 await expect(page.getByText("RELATIONSHIP EXPLORER")).toBeVisible();
 await page.locator("#company").selectOption("MDB");
 await expect(page.locator(".graph-center strong")).toHaveText("MDB");
 for (const label of ["Financials","Industry peers","Risk themes","Capital structure","SEC filings","Industry"]) {
  const node=page.locator(".graph-node").filter({has:page.locator(".node-label",{hasText:new RegExp("^"+label+"$")})});
  await node.click();
  await expect(node).toHaveAttribute("aria-pressed","true");
 }
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1)).toBeTruthy();
});
