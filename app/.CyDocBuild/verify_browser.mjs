// Explicit isolated headless browser acceptance. No desktop, app, server or CI.
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { readFile, writeFile, mkdir, mkdtemp } from 'node:fs/promises';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';

const work=resolve(import.meta.dirname), option=process.argv.indexOf('--browser');
if(option<0 || !process.argv[option+1]) throw new Error('Pass --browser <Chrome/Chromium executable>');
const browser=resolve(process.argv[option+1]);
const run=await mkdtemp(join(work,'.cache/browser-020-'));
const profile=join(run,'profile'); await mkdir(profile);
const site=resolve(work,'../Documentation/Documentation.html');
const checks=[], failures=[], requests=[];
const pause=ms=>new Promise(r=>setTimeout(r,ms));
const child=spawn(browser,['--headless=new','--no-first-run','--no-default-browser-check',
  '--disable-background-networking','--disable-component-update','--disable-sync',
  '--metrics-recording-only',`--user-data-dir=${profile}`,'--remote-debugging-port=0','about:blank'],
  {windowsHide:true,stdio:'ignore'});
let socket, sequence=0; const pending=new Map();
function send(method,params={},sessionId){
  const id=++sequence;
  return new Promise((resolve,reject)=>{
    const timer=setTimeout(()=>{pending.delete(id);reject(new Error('CDP timeout: '+method));},15000);
    pending.set(id,{resolve,reject,timer});
    socket.send(JSON.stringify({id,method,params,...(sessionId?{sessionId}:{})}));
  });
}
try {
  let endpoint;
  for(let i=0;i<150;i++){
    try{const [port,path]=(await readFile(join(profile,'DevToolsActivePort'),'utf8')).trim().split('\n');endpoint=`ws://127.0.0.1:${port}${path}`;break;}catch{}
    assert.equal(child.exitCode,null,'Headless browser exited before readiness');await pause(100);
  }
  assert.ok(endpoint,'No private headless debugging endpoint');
  socket=new WebSocket(endpoint);
  await new Promise((resolve,reject)=>{socket.addEventListener('open',resolve,{once:true});socket.addEventListener('error',reject,{once:true});});
  socket.addEventListener('message',event=>{
    const message=JSON.parse(event.data);
    if(message.id){const p=pending.get(message.id);if(!p)return;clearTimeout(p.timer);pending.delete(message.id);message.error?p.reject(new Error(JSON.stringify(message.error))):p.resolve(message.result);}
    if(message.method==='Runtime.exceptionThrown') failures.push(message.params.exceptionDetails.exception?.description || message.params.exceptionDetails.text);
    if(message.method==='Network.requestWillBeSent' && /^https?:/.test(message.params.request.url)) requests.push(message.params.request.url);
  });
  const {targetId}=await send('Target.createTarget',{url:'about:blank'});
  const {sessionId}=await send('Target.attachToTarget',{targetId,flatten:true});
  const c=(method,params={})=>send(method,params,sessionId);
  await c('Page.enable');await c('Runtime.enable');await c('Network.enable');
  await c('Network.setBlockedURLs',{urls:['http://*','https://*']});
  await c('Network.emulateNetworkConditions',{offline:true,latency:0,downloadThroughput:0,uploadThroughput:0});
  async function evaluate(expression){
    const value=await c('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});
    if(value.exceptionDetails) throw new Error(value.exceptionDetails.exception?.description || value.exceptionDetails.text);
    return value.result.value;
  }
  async function wait(expression){
    const limit=Date.now()+12000;
    while(Date.now()<limit){if(await evaluate(expression))return;await pause(80);}
    throw new Error('Browser condition timed out: '+expression);
  }
  const record=name=>{checks.push(name);process.stdout.write('PASS '+name+'\n');};
  const route=async hash=>{await evaluate(`location.hash=${JSON.stringify(hash)}`);await pause(100);};
  const screenshot=async name=>{const {data}=await c('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});await writeFile(join(run,name+'.png'),Buffer.from(data,'base64'));};
  await c('Emulation.setDeviceMetricsOverride',{width:1366,height:900,deviceScaleFactor:1,mobile:false});
  await c('Page.navigate',{url:pathToFileURL(site).href+'#/en/overview'});
  await wait(`document.querySelector('article')?.textContent.includes('native code engine')`);
  record('real-file-url-offline-boot');
  await screenshot('desktop-en');
  await evaluate(`document.querySelector('article a[href="#/en/quickstart/first-work"]').click()`);
  await wait(`document.querySelector('h1')?.textContent==='Search your first project'`);
  assert.ok(await evaluate(`document.querySelectorAll('.step-result').length===3`));
  assert.ok(await evaluate(`document.querySelector('.pagination-next').getAttribute('href')==='#/en/core-agents/connect'`));
  record('clicked-readme-landing-to-tutorial-and-learning-path');
  await evaluate(`document.querySelector('.locale-control select').value='fr';document.querySelector('.locale-control select').dispatchEvent(new Event('change',{bubbles:true}))`);
  await wait(`document.documentElement.lang==='fr' && document.querySelector('h1')?.textContent==='Rechercher dans un premier projet'`);
  assert.ok(await evaluate(`location.hash==='#/fr/quickstart/first-work' && document.querySelector('.page-breadcrumb a[href="#/fr/overview"]')!==null`));
  record('language-switch-preserves-page-anchor-and-breadcrumb');
  await route('#/fr/getting-started');
  await wait(`document.querySelector('h1')?.textContent==='Rechercher dans un premier projet'`);
  record('legacy-page-alias-opens-current-guide');
  for(const locale of ['en','fr']){
    await route(`#/${locale}/api-links/transactions`);
    await wait(`document.querySelector('article')?.lang==='${locale}' && !!document.querySelector('.diagram-expand')`);
    assert.ok(await evaluate(`document.querySelector('.diagram-description')?.textContent.length>50`));
    await evaluate(`window.__testedDiagram=document.querySelector('article .diagram svg');document.querySelector('.diagram-expand').click()`);
    await wait(`!!document.querySelector('.diagram-dialog[open]')`);
    assert.ok(await evaluate(`document.querySelector('.diagram-dialog svg')===window.__testedDiagram`));
    await screenshot('diagram-'+locale);
    await c('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
    await c('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
    await wait(`!document.querySelector('.diagram-dialog[open]')`);
    assert.ok(await evaluate(`document.activeElement.classList.contains('diagram-expand')`));
    record('static-diagram-text-enlargement-escape-focus-'+locale);
    await route(`#/${locale}/tour/interface?media=interface-image`);
    await wait(`document.querySelector('[data-cydoc-id="interface-image"] img')?.naturalWidth>0`);
    await evaluate(`document.querySelector('[data-cydoc-id="interface-image"] [data-action="expand"]').click()`);
    await wait(`document.querySelector('[data-cydoc-id="interface-image"]').classList.contains('media-expanded')`);
    await c('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
    await c('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
    await wait(`!document.querySelector('[data-cydoc-id="interface-image"]').classList.contains('media-expanded')`);
    record('local-image-module-and-escape-'+locale);
    await route(`#/${locale}/troubleshooting/compiler`);
    await wait(`document.querySelector('article')?.lang==='${locale}' && !!document.querySelector('#compiler')`);
    await evaluate(`(()=>{const input=document.querySelector('[data-header-search]');input.value='language_status';input.dispatchEvent(new Event('input',{bubbles:true}));})()`);
    await wait(`document.querySelectorAll('.search-result').length>0`);
    record('local-search-real-content-'+locale);
    await evaluate(`document.querySelector('.search-dialog').close()`);
  }
  await c('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  await route('#/fr/overview');
  await wait(`document.querySelector('article')?.lang==='fr' && document.querySelector('h1')?.textContent==='CyCodeCore'`);
  assert.ok(await evaluate(`document.documentElement.scrollWidth<=innerWidth+2`));
  await evaluate(`document.querySelector('[data-menu]').click()`);
  await wait(`document.querySelector('.cydoc-viewer').classList.contains('menu-open')`);
  await screenshot('mobile-fr-menu');
  await evaluate(`document.querySelector('[data-dismiss-menu]').click()`);
  await wait(`!document.querySelector('.cydoc-viewer').classList.contains('menu-open')`);
  await screenshot('mobile-fr');record('narrow-layout-and-mobile-navigation');
  assert.deepEqual(requests,[],'Reader attempted external runtime requests');
  assert.deepEqual(failures,[],'Reader JavaScript errors');
  record('zero-external-runtime-requests-and-script-errors');
  await writeFile(join(run,'report.json'),JSON.stringify({passed:true,browser:await send('Browser.getVersion'),fileUrl:pathToFileURL(site).href,networkBlocked:true,desktopControlled:false,checks},null,2)+'\n');
  console.log('Headless evidence: '+run);
} finally {
  if(socket?.readyState===WebSocket.OPEN){try{await send('Browser.close');}catch{}socket.close();}
  if(child.exitCode===null){await Promise.race([new Promise(r=>child.once('exit',r)),pause(4000)]);if(child.exitCode===null)child.kill();}
  for(const p of pending.values())clearTimeout(p.timer);
}
