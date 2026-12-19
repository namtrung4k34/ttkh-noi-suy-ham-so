const {chromium}=require('playwright-core'),assert=require('node:assert/strict');
(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROMIUM});
try{
 const p=await browser.newPage({viewport:{width:1366,height:840}});p.setDefaultTimeout(5000);
 const errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.goto((process.argv[2]||require('node:url').pathToFileURL(process.cwd()+'/docs/').href)+'bao-cao.html');
 await p.waitForSelector('.note-pin',{state:'attached'});
 const total=n=>p.waitForFunction(n=>document.querySelector('#total').textContent===String(n),n);
 // Select from one paragraph to a later one. Offsets count text characters.
 const select=async(from,to,a,b)=>{await p.evaluate(([from,to,a,b])=>{
  const all=[...document.querySelectorAll('article p, article li')];
  const x=all.find(e=>e.textContent.startsWith(from)),y=all.find(e=>e.textContent.startsWith(to));
  x.scrollIntoView({block:'center',behavior:'instant'});
  const point=(e,n)=>{const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let t;while((t=w.nextNode())){if(n<=t.length)return [t,n];n-=t.length;}return [e,e.childNodes.length];};
  const r=document.createRange();r.setStart(...point(x,a));r.setEnd(...point(y,b));
  getSelection().removeAllRanges();getSelection().addRange(r);
 },[from,to,a,b]);await p.waitForSelector('#toolbar:not([hidden])');};
 const clickMark=()=>p.evaluate(()=>{const h=[...CSS.highlights.values()].flatMap(h=>[...h])[0];
  h.startContainer.parentElement.scrollIntoView({block:'center',behavior:'instant'});const c=h.getClientRects()[0];return [c.left+5,c.top+c.height/2];}).then(([x,y])=>p.mouse.click(x,y));

 // One key marks a passage over several blocks without opening the notebook.
 await select('Tổng quát','Độ chính xác',0,12);
 await p.keyboard.press('2');await total(1);
 assert.equal(await p.locator('#notes').isVisible(),false);
 assert.equal(await p.evaluate(()=>CSS.highlights.get('question').size),3);
 assert.ok(await p.evaluate(()=>document.querySelectorAll('article .katex[data-mark=question]').length)>5);

 // Reading, recolouring, deleting and restoring from the passage itself.
 await clickMark();await p.waitForSelector('#peek:not([hidden])');
 if(process.env.SHOT) await p.screenshot({path:process.env.SHOT+'/peek.png'});
 await p.click('#peek .swatch[title$="Vấn đáp"]');
 await p.waitForFunction(()=>CSS.highlights.get('oral')?.size===3 && !CSS.highlights.has('question'));
 await clickMark();await p.locator('#peek').getByText('Xóa',{exact:true}).click();await total(0);
 await p.locator('#toast').getByText('Hoàn tác').click();await total(1);

 // Marking the same place again changes its colour instead of adding a copy.
 await select('Tổng quát','Độ chính xác',0,12);await p.keyboard.press('1');
 await p.waitForFunction(()=>CSS.highlights.get('important')?.size===3);await total(1);

 // Half a formula becomes the whole formula; N writes, Ctrl+Enter saves.
 await select('Tổng quát','Tổng quát',16,17);await p.keyboard.press('n');
 await p.waitForSelector('#compose:not([hidden])');
 await p.keyboard.type('Cần nhớ $N=n+1$');
 assert.equal((await p.locator('#quote').innerText()).replace(/\s/g,''),'N=n+1');
 await p.keyboard.press('Control+Enter');await total(2);
 assert.ok(await p.locator('#entries blockquote .katex').count()>3);

 // Reading order, colour filter, and everything after a reload.
 await p.evaluate(()=>scrollTo(0,0));
 await select('Một bảng tra','Một bảng tra',0,8);await p.keyboard.press('4');await total(3);
 assert.match(await p.locator('.entry blockquote').first().innerText(),/^Một bảng/);
 await p.locator('#kinds .chip').filter({hasText:'Cá nhân'}).click();
 assert.equal(await p.locator('.entry').count(),1);
 await p.locator('#kinds .chip').first().click();
 if(process.env.SHOT) await p.screenshot({path:process.env.SHOT+'/panel.png'});
 await p.reload();await total(3);
 assert.equal(await p.evaluate(()=>CSS.highlights.get('important').size),4);
 assert.deepEqual(errors,[]);
 console.log('pass: marks over blocks, popover, undo, formulas, order, filter');
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
