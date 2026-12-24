// SPDX-License-Identifier: MIT
// Run via verify.py from the SpliceBack checkout. All input stays on disk.
import {createRequire} from "node:module";
import {resolve} from "node:path";
import {pathToFileURL} from "node:url";
import {readFile,writeFile} from "node:fs/promises";
import assert from "node:assert/strict";

const {chromium}=createRequire(resolve("package.json"))("playwright-core");
const folder=process.argv[2];
const url=pathToFileURL(resolve("dist/SpliceBack-Local.html")).href;
const cuts=JSON.parse(await readFile(resolve(folder,"cuts.json")));
const browser=await chromium.launch({channel:process.env.TEST_BROWSER||"chrome"});

// On run 2, observe a clone of each raw frame delivered to WebCodecs.
// Forward the original frame unchanged. Deliver the movie only after all
// copies have been read so that worker termination can't truncate the log.
function observe() {
  if (!self.VideoEncoder) return;
  const send=self.postMessage.bind(self);
  const original=VideoEncoder.prototype.encode;
  const seen=[];
  async function fingerprint(frame) {
    try {
      const bytes=new Uint8Array(frame.allocationSize());
      const [y]=await frame.copyTo(bytes);
      const hash=await crypto.subtle.digest("SHA-256",bytes);
      return [frame.timestamp,frame.format,frame.codedWidth,frame.codedHeight,y.stride,
        Array.from(new Uint8Array(hash),v=>v.toString(16).padStart(2,"0")).join("")];
    } finally { frame.close(); }
  }
  VideoEncoder.prototype.encode=function(frame,...args) {
    seen.push(fingerprint(frame.clone()).catch(e=>[e.message]));
    return original.call(this,frame,...args);
  };
  self.postMessage=function(message,...args) {
    if (!message?.movie) return send(message,...args);
    Promise.all(seen).then(rows=>{
      console.log("order-probe="+JSON.stringify(rows));
      send(message,...args);
    });
  };
}

async function render(probe) {
  const page=await browser.newPage({offline:true,acceptDownloads:true});
  const faults=[];
  page.setDefaultTimeout(240000);
  page.on("pageerror",e=>faults.push(e.message));
  page.on("request",r=>{ if (/^https?:/i.test(r.url())) faults.push(r.url()); });
  let rows;
  if (probe) {
    page.on("console",msg=>{
      const s=msg.text();
      if (s.startsWith("order-probe=")) rows=JSON.parse(s.slice(12));
    });
    await page.addInitScript(prefix=>{
      const create=URL.createObjectURL.bind(URL);
      URL.createObjectURL=blob=>create(blob instanceof Blob && blob.type.startsWith("text/javascript")
        ? new Blob([prefix,blob],{type:blob.type}) : blob);
    },"("+observe.toString()+")();\n");
  }
  async function save(selector,name) {
    const [file]=await Promise.all([page.waitForEvent("download"),page.click(selector)]);
    await file.saveAs(resolve(folder,name));
  }
  await page.goto(url+"#en");
  await page.setInputFiles("#setFiles",resolve(folder,"camera.mp4"));
  await page.waitForSelector("#sceneWork:visible,#sceneBusy:visible #sceneProgress[hidden]",{state:"attached"});
  assert.ok(await page.isVisible("#sceneWork"),await page.textContent("#sceneStage"));
  const actual=await page.locator("#sceneList option:enabled").evaluateAll(nodes=>nodes.map(n=>Number(n.value)));
  assert.deepEqual(actual,cuts.slice(1,-1));
  await page.click("#sceneReorder");
  const cards=page.locator("#orderCards button");
  assert.equal(await cards.count(),49);
  // The last shot becomes first. Original shot 24 is now at position 25.
  for (const index of [48,24]) {
    await cards.nth(index).click();
    await page.click("#orderFirst");
  }
  if (!probe) {
    await page.selectOption("#sceneFormat","csv");
    await save("#sceneExport","order.csv");
  }
  await page.click("#orderRender");
  await page.waitForSelector("#orderSave:visible,#orderRender:visible");
  assert.ok(await page.isVisible("#orderSave"),await page.textContent("#orderHint"));
  await save("#orderSave",probe?"observed.mp4":"normal.mp4");
  if (probe) {
    assert.equal(rows?.length,cuts.at(-1));
    await writeFile(resolve(folder,"encoder.json"),JSON.stringify(rows));
  }
  assert.deepEqual(faults,[]);
  await page.close();
}

try {
  console.log("Browser",browser.version());
  await render(false);
  await render(true);
} finally { await browser.close(); }
