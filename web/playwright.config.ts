import {defineConfig} from "@playwright/test";
export default defineConfig({
 testDir:"./browser-tests",timeout:60000,workers:2,reporter:"list",
 use:{baseURL:"http://127.0.0.1:4180",trace:"retain-on-failure",screenshot:"only-on-failure"},
 webServer:{command:"python3 -m http.server 4180 --bind 127.0.0.1 --directory out",url:"http://127.0.0.1:4180",reuseExistingServer:false},
 projects:[{name:"desktop",use:{browserName:"chromium",viewport:{width:1440,height:900}}},{name:"mobile",use:{browserName:"chromium",viewport:{width:390,height:844},isMobile:true,hasTouch:true}}]
});
