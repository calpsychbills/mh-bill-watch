const {chromium} = require("playwright");
const {createServer} = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const root = path.resolve(__dirname,"..");
const mime = {".html":"text/html", ".json":"application/json", ".js":"text/javascript", ".png":"image/png", ".webmanifest":"application/manifest+json"};
const server = createServer((req,res)=>{
  const u = new URL(req.url,"http://localhost");
  const file = path.resolve(root, "." + (u.pathname==="/" ? "/index.html" : u.pathname));
  if(!file.startsWith(root+path.sep)||!fs.existsSync(file)||!fs.statSync(file).isFile()){res.writeHead(404);res.end();return}
  res.writeHead(200,{"Content-Type":mime[path.extname(file)]||"application/octet-stream"});
  res.end(fs.readFileSync(file));
});
const check = (c,msg)=>assert.ok(c,msg);
(async()=>{
  await new Promise(r=>server.listen(0,"127.0.0.1",r));
  const url = "http://127.0.0.1:"+server.address().port+"/";
  const browser = await chromium.launch({headless:true, executablePath:process.env.CHROME_BIN||undefined,args:["--no-sandbox"]});
  try{
    const data=JSON.parse(fs.readFileSync(path.join(root,"data.json")));
    for(const [width,height,theme] of [[320,700,"light"],[390,844,"dark"],[1024,768,"light"]]){
      const context=await browser.newContext({viewport:{width,height},colorScheme:theme,serviceWorkers:"block"});
      const page=await context.newPage();
      const errors=[];
      page.on("pageerror",e=>errors.push(e.message));
      await page.route("https://**/*",async route=>{
        const u=new URL(route.request().url());
        if(u.hostname==="raw.githubusercontent.com"){
          const file=path.join(root,path.basename(u.pathname));
          if(fs.existsSync(file))return route.fulfill({status:200,contentType:"application/json",body:fs.readFileSync(file)});
        }
        return route.abort();
      });
      await page.addInitScript(()=>sessionStorage.setItem("mhbwWelcome","1"));
      await page.goto(url);
      await page.locator(".todayStats").waitFor();
      check((await page.locator(".todayStats strong").first().textContent())===String(data.bills.length),"Today count reflects data");
      check(await page.locator("#signup").count()===0,"optional focus form initially hidden");
      await page.locator("#editMe").click();
      await page.locator("#signup").waitFor();
      await page.locator("#cancelFocus").click();
      check(await page.locator("#signup").count()===0,"focus cancellation works");
      await page.locator('[data-overview="priority"]').click();
      await page.locator("#bills").waitFor();
      const priority=data.bills.filter(b=>["high","medium"].includes(String(b.psychImpactLevel).toLowerCase())).length;
      check(await page.locator("#billList .card").count()===priority,"priority shortcut filters bills");
      await page.locator("#clearBills").click();
      check(await page.locator("#billList .card").count()===data.bills.length,"clear resets filters");
      await page.locator("#q").fill(data.bills[0].number.replace(/\s+/g,""));
      check(await page.locator("#billList .card").count()>0,"compact bill number search");
      await page.locator("#clearBills").click();
      await page.locator("#topicPanel summary").click();
      check(await page.locator("#topicPanel").evaluate(e=>e.open),"topic disclosure expands");
      const topic=page.locator("#topics button:not([disabled])").nth(1);
      await topic.click();
      check(await page.locator("#clearBills").isVisible(),"topic filter can be cleared");
      await page.locator("#clearBills").click();
      await page.locator("#billList .card>button").first().click();
      check(await page.locator("#billList .card>button").first().getAttribute("aria-expanded")==="true","bill opens");
      const opened=page.locator("#billList .card").first();
      const details=opened.locator(".billDetail");
      check(await details.isVisible(),"expanded detail visible");
      check(await details.locator(".billFacts").isVisible(),"legislative facts visible");
      check(await details.locator(".billNext").isVisible() || await details.locator(".billNext").count()===0,"next step when available");
      check(await details.locator(".billImpact").isVisible(),"psychologist assessment visible");
      check(await details.locator(".billActions").isVisible(),"action options accessible");
      check(await details.locator(".officialLink").count()===1,"official source readily accessible");
      const disclosures=details.locator(".billDisclosure");
      check(await disclosures.count()===3,"three secondary detail groups");
      check(await disclosures.first().evaluate(e=>!e.open),"secondary analysis initially collapsed");
      await disclosures.first().locator("summary").click();
      check(await disclosures.first().evaluate(e=>e.open),"wider impact opens");
      check(await disclosures.first().locator(".impacts>div").count()===3,"all wider impact domains retained");
      await disclosures.nth(1).locator("summary").click();
      check(await disclosures.nth(1).locator(".cols").isVisible(),"stakeholder positions open");
      await disclosures.nth(2).locator("summary").click();
      check(await disclosures.nth(2).locator(".sourceList a").count()>0,"source list accessible");
      await opened.locator("button[data-open]").click();
      check(await details.isHidden(),"card collapses");
      await opened.locator("button[data-open]").click();
      check(await disclosures.first().evaluate(e=>e.open),"disclosure state preserved on reopen");
      await details.locator("[data-news]").click();
      check(await page.locator("#t-news").getAttribute("aria-selected")==="true","bill news navigation works even with no coverage");
      check(await page.locator("#newsBill").inputValue()!=="__all","bill news filter selected");
      await page.locator("#clearNews").click();
      await page.locator("#t-bills").click();
      const noOverflow=()=>page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2 && [...document.querySelectorAll("nav.tabs .tab")].every(x=>x.getBoundingClientRect().right<=innerWidth+2));
      check(await noOverflow(),"bills layout fits viewport "+width);
      await page.locator("#t-news").click();
      await page.locator("#newsBody .news li").first().waitFor();
      const initial=await page.locator("#newsBody .news li").count();
      check(initial>0,"news populated");
      await page.locator("#newsSearch").fill("no-such-headline-xyz");
      check(await page.locator("#newsBody .news li").count()===0,"news search filters");
      await page.locator("#clearNews").click();
      check(await page.locator("#newsBody .news li").count()===initial,"news filters reset");
      const cats=await page.locator("#newsTopic option").count();
      if(cats>1){await page.locator("#newsTopic").selectOption({index:1});check(await page.locator("#newsBody .news li").count()>0,"topic filter returns coverage");await page.locator("#clearNews").click()}
      check(await noOverflow(),"news layout fits viewport "+width);
      await page.locator("#t-news").focus();
      await page.keyboard.press("ArrowRight");
      check(await page.locator("#t-act").getAttribute("aria-selected")==="true","keyboard tab navigation");
      await page.locator("#actBody .actionTiming").waitFor();
      check(await page.locator("#dPos").inputValue()==="question","neutral default");
      check(await page.locator("#dRemember").isChecked()===false,"contact storage is opt-in");
      const step=page.locator("#actBody [data-done]").first();
      await step.check();
      check((await page.locator("#actProgress").textContent()).startsWith("1 of "),"checklist progress updates");
      await step.uncheck();
      check((await page.locator("#actProgress").textContent()).startsWith("0 of "),"checklist can reset");
      await page.locator("#dStory").fill("My own perspective");
      check((await page.locator("#dOut").inputValue()).includes("My own perspective"),"draft incorporates user input");
      await page.locator("#dOut").fill("My edited message");
      await page.locator("#dStory").fill("Different perspective");
      check(await page.locator("#dOut").inputValue()==="My edited message","manual edits preserved");
      await page.locator("#actBody .actDisclosure").first().locator("summary").click();
      await page.locator("#dEmail").fill("test@example.invalid");
      check(await page.evaluate(()=>!JSON.parse(localStorage.getItem("mhbw.actForm")||"{}").email),"contact not stored without consent");
      await page.locator("#dRemember").check();
      check(await page.evaluate(()=>JSON.parse(localStorage.getItem("mhbw.actForm")).email==="test@example.invalid"),"opt-in local contact storage");
      await page.locator("#dRemember").uncheck();
      check(await page.evaluate(()=>!JSON.parse(localStorage.getItem("mhbw.actForm")||"{}").email),"opt-out clears contact details");
      check(await noOverflow(),"take action layout fits viewport "+width);
      // Simulate stage changes using local fixture data only; never alter the repository data.
      const fixture=JSON.parse(JSON.stringify(data));
      const samples=[[1,"Introduced"],[2,"In committee"],[3,"In Appropriations"],[4,"Passed first house"],[5,"In second house"],[6,"On Governor's desk"],[7,"Signed"],[7,"Vetoed"],[7,"Died"]];
      samples.forEach(([stage,status],i)=>{fixture.bills[i].stage=stage;fixture.bills[i].status=status});
      await page.route("**/data.json?*",route=>route.fulfill({status:200,contentType:"application/json",body:JSON.stringify(fixture)}));
      await page.goto(url+"#act");
      await page.locator("#dPos").waitFor();
      for(let i=0;i<samples.length;i++){
        const [stage,status]=samples[i];
        await page.locator("#actBill").selectOption(fixture.bills[i].id);
        check(await page.locator("#dPos").inputValue()==="question","neutral default at "+status);
        const choices=await page.locator("#dPos option").evaluateAll(els=>els.map(e=>e.value));
        const recipients=await page.locator("#dRecip option").evaluateAll(els=>els.map(e=>e.value));
        check(recipients.includes("gov")===(stage===6),"governor route restricted to stage 6");
        check(choices.includes("support")===(stage<7),"active support restricted to pending legislation");
        check(choices.includes("amend")===(stage<6),"amendments not offered after legislative passage");
        if(stage===7)check(!recipients.includes("chair"),"no committee chair for final bill");
      }
      check(errors.length===0,"browser errors: "+errors.join("; "));
      await context.close();
      console.log("PASS: "+width+"px / "+theme+" theme");
    }
  }finally{await browser.close();server.close()}
})().catch(e=>{console.error(e);server.close();process.exitCode=1});
