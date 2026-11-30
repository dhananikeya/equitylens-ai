import {test,expect} from "@playwright/test";
import {baseline,simulate} from "../components/scenarioModel";
test("economic model baseline and independent shocks",()=>{
 expect(simulate(baseline).pretax).toBe(18);
 expect(simulate({...baseline,growth:-10}).pretax).toBe(8);
 expect(simulate({...baseline,inflation:10}).pretax).toBeCloseTo(12.5);
 expect(simulate({...baseline,rateShock:2,repricing:50}).interest).toBeCloseTo(2.4);
 expect(simulate({...baseline,rateShock:2,repricing:0}).interest).toBe(2);
 expect(simulate({...baseline,growth:-100}).margin).toBeNull();
 expect(()=>simulate({...baseline,repricing:101})).toThrow();
 expect(()=>simulate({...baseline,revenue:NaN})).toThrow();
});
test("scenario lab controls and reset",async({page})=>{
 await page.goto("/intelligence/");
 const lab=page.getByRole("region",{name:"Economic Scenario Lab"});
 await expect(lab.getByTestId("scenario-pretax")).toHaveText("$18.00M");
 await lab.locator("#scenario-growth").fill("-10");
 await expect(lab.getByTestId("scenario-pretax")).toHaveText("$8.00M");
 await lab.getByRole("button",{name:"Reset scenario"}).click();
 await expect(lab.getByTestId("scenario-pretax")).toHaveText("$18.00M");
 await expect(lab.getByText(/Not investment advice/)).toBeVisible();
});
