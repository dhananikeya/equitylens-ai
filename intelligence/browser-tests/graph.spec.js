import {test,expect} from "@playwright/test";
test("company relationship explorer",async({page})=>{
 page.on("pageerror", error=>console.error("Browser error:",error.message));
 await page.goto("/",{waitUntil:"domcontentloaded"});
 await expect(page.locator(".graph-heading")).toContainText("RELATIONSHIP EXPLORER");
 const select=page.locator("select#company");
 await expect(select).toBeVisible();
 await select.selectOption("MDB",{timeout:5000});
 await expect(page.locator(".graph-center strong")).toHaveText("MDB");
 for (const label of ["Financials","Industry peers","Risk themes","Capital structure","SEC filings","Industry"]) {
  await test.step("Inspect "+label,async()=>{
   const node=page.locator(".graph-node").filter({has:page.locator(".node-label",{hasText:new RegExp("^"+label+"$")})});
   await expect(node).toHaveCount(1);
   await node.click({timeout:5000});
   await expect(node).toHaveAttribute("aria-pressed","true");
  });
 }
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1)).toBeTruthy();
});
