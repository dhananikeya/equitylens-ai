import {test,expect} from "@playwright/test";
import type {Page} from "@playwright/test";
const routes=[["Home","/"],["Company Research","/research/"],["Industry Comparison","/industry/"],["Market Monitor","/market/"],["Intelligence","/intelligence/"],["Filings","/filings/"],["Learn","/learn/"]];
async function noOverflow(page:Page){expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+2)).toBeTruthy()}
test("all seven routes via public navigation",async({page})=>{
 const errors:string[]=[];
 page.on("pageerror",e=>errors.push(e.message));
 await page.goto("/");
 await expect(page.getByText("Free to explore · No account required · No subscription")).toBeVisible();
 for(const [name,path] of routes){
  await page.getByRole("navigation",{name:"Main navigation"}).getByRole("link",{name,exact:true}).click();
  await expect(page).toHaveURL(new RegExp(path+"$"));
  await expect(page.locator("main")).toBeVisible();
  await noOverflow(page);
 }
 expect(errors).toEqual([]);
});
test("research and graph change companies",async({page})=>{
 await page.goto("/research/");
 await page.locator("#search").fill("MSFT");
 await expect(page.locator("#company option[value=MSFT]")).toHaveCount(1);
 await page.locator("#company").selectOption("MSFT");
 await expect(page.getByRole("heading",{name:/Microsoft/i})).toBeVisible();
 await page.goto("/intelligence/");
 await page.locator("#company").selectOption("MSFT");
 await expect(page.locator(".graph-center strong")).toHaveText("MSFT");
 for(const node of await page.locator(".graph-node").all()){
  await node.click();await expect(node).toHaveAttribute("aria-pressed","true");
 }
 await noOverflow(page);
});
test("industry comparison and market controls",async({page})=>{
 await page.goto("/industry/");
 await expect(page.getByRole("region",{name:"Financial comparison table"})).toBeVisible();
 await page.getByRole("button",{name:"Quarterly",exact:true}).click();
 await expect(page.getByRole("rowheader",{name:"Revenue YoY (calculated)"})).toBeVisible();
 await page.getByRole("button",{name:"Growth & Margins",exact:true}).click();
 await expect(page.getByRole("heading",{name:"Operating margin",exact:true})).toBeVisible();
 await noOverflow(page);
 await page.goto("/market/");
 await page.getByRole("button",{name:"Stock screener",exact:true}).click();
 await page.locator("#market-search").fill("AAPL");
 await expect(page.getByRole("rowheader",{name:"AAPL",exact:true})).toBeVisible();
 await expect(page.locator("tbody tr")).toHaveCount(1);
 await noOverflow(page);
});
test("filing filters, CSV download and learning paths",async({page})=>{
 await page.goto("/filings/");
 await page.locator("#category").selectOption("All filings");
 await expect(page.locator("tbody tr").first()).toBeVisible();
 const download=page.waitForEvent("download");
 await page.getByRole("button",{name:"Download filtered CSV"}).click();
 expect((await download).suggestedFilename()).toBe("equitylens_sec_filings.csv");
 await page.locator("#filing-search").fill("NO_MATCH_12345");
 await expect(page.locator("tbody tr")).toHaveCount(0);
 await page.goto("/learn/");
 await page.getByRole("button",{name:"SEC Filings",exact:true}).click();
 await page.locator("#concept").fill("10-K");
 await page.locator("summary").filter({hasText:"10-K"}).click();
 await expect(page.getByRole("heading",{name:"What it means"})).toBeVisible();
 await noOverflow(page);
});

test("filing change comparison",async({page})=>{
 await page.goto("/filings/");
 await page.locator("#previous-excerpt").fill("Stable business.\n\nPrevious risk.");
 await page.locator("#current-excerpt").fill("Stable business.\n\nUpdated risk.");
 await page.getByRole("button",{name:"Compare disclosures"}).click();
 await expect(page.getByText("1 matching paragraphs · 1 added · 1 removed")).toBeVisible();
 await expect(page.locator(".filing-change.removed")).toContainText("Previous risk.");
 await expect(page.locator(".filing-change.added")).toContainText("Updated risk.");
 await noOverflow(page);
});
