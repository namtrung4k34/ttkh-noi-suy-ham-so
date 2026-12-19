const {chromium}=require('playwright-core'), assert=require('node:assert/strict');
(async()=>{
const browser=await chromium.launch({executablePath:process.env.CHROMIUM});
try{
for(let width of [1366,390]){
 const p=await browser.newPage({viewport:{width,height:840}});p.setDefaultTimeout(5000);
 p.on('pageerror',e=>console.error('JS',e));p.on('console',m=>{if(m.type()==='error')console.error(m.text().slice(0,120))});
 await p.goto((process.argv[2]||require('node:url').pathToFileURL(process.cwd()+'/docs/').href)+'bao-cao.html');
 await p.waitForSelector('.note-pin',{state:'attached'});
 await p.evaluate(()=>{const b=document.querySelector('article section p'); b.scrollIntoView({block:'center',behavior:'instant'}); const t=b.firstChild;const r=document.createRange();r.setStart(t,0);r.setEnd(t,Math.min(18,t.length));getSelection().addRange(r);});
 console.log(width,await p.evaluate(()=>[getSelection().toString(),document.body.scrollWidth,document.querySelectorAll('.note-pin').length]));
 await p.click('#annotate');await p.fill('#message','Ghi chú $x^2$ <script>test</script>');
 await p.selectOption('#category','question');await p.click('#saveNote');
 await p.waitForSelector('#entries .entry');await p.waitForSelector('.entry .katex');
 await p.reload();await p.click('#notebook');await p.waitForSelector('#entries .entry');
 assert.equal(await p.locator('#total').innerText(),'1');
 assert.equal(await p.evaluate(()=>CSS.highlights.get('question').size),1);
 await p.getByText('Sửa',{exact:true}).first().click();await p.fill('#message','Đã sửa');await p.click('#saveNote');
 await p.getByText('Đã sửa',{exact:true}).waitFor();await p.getByRole('button',{name:'Đã xong',exact:true}).click();
 await p.selectOption('#scope','open');await p.getByText('Không có ghi chú phù hợp.').waitFor();
 await p.selectOption('#scope','');await p.click('#closeNotes');
 await p.evaluate(()=>{const b=document.querySelector('article .katex-display'); b.scrollIntoView({block:'center',behavior:'instant'});
 const y=b.getBoundingClientRect().top; const pins=[...document.querySelectorAll('.note-pin')].sort((a,b)=>Math.abs(a.getBoundingClientRect().top-y)-Math.abs(b.getBoundingClientRect().top-y)); console.log(pins[0].getBoundingClientRect().top-y);pins[0].click()});
 await p.fill('#message','Bản nháp');await p.reload();await p.waitForSelector('#message');assert.equal(await p.inputValue('#message'),'Bản nháp');
 await p.click('#saveNote');await p.waitForFunction(()=>document.querySelector('#total').textContent==='2');
 await p.click('#notes details:last-child summary');
 const pending=p.waitForEvent('download');await p.click('#jsonNotes');const file=await (await pending).path();
 p.on('dialog',d=>d.accept());await p.setInputFiles('#fileNotes',file);await p.waitForFunction(()=>document.querySelector('#total').textContent==='4');
 console.log('pass',width);await p.close();
}
}finally{await browser.close()}
})()
