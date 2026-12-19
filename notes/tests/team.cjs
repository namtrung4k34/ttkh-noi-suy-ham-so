const {chromium}=require('playwright-core'),assert=require('assert/strict');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM});
 try{
 const members=[{id:'a',name:'An'},{id:'b',name:'Bình'}], notes=[], replies=[];
 const pages=[];
 for(const user of members){
  const p=await browser.newPage();p.setDefaultTimeout(4000);pages.push(p);
  await p.route('**/notes-config.js',r=>r.fulfill({contentType:'text/javascript',body:"window.studyConfig={url:'https://testing.supabase.co',key:'demo'}"}));
  await p.route('https://testing.supabase.co/**',r=>{
    const req=r.request(),path=new URL(req.url()).pathname;
    let json;
    if(path.includes('token')) json={user,access_token:'test'};
    else if(path.endsWith('members'))json=members;
    else if(req.method()==='POST'){
      const data=path.endsWith('notes')?notes:replies;
      const item={...req.postDataJSON(),id:String(data.length+1),author:user.id,created:new Date().toISOString(),version:1};
      data.push(item);json=[item];
    }else json=path.endsWith('notes')?notes.filter(n=>n.shared||n.author===user.id):replies;
    return r.fulfill({json,headers:{'access-control-allow-origin':'*'}});
  });
  await p.goto((process.argv[2]||require('node:url').pathToFileURL(process.cwd()+'/docs/').href)+'bao-cao.html');await p.click('#notebook');await p.click('#status');
  await p.fill('#login input[type=email]',user.id+'@example.org');await p.fill('#login input[type=password]','fake');
  await p.click('#login button');await p.waitForFunction(()=>document.getElementById('status').textContent.includes('Nhóm'));
  if(user.id==='a'){
   for(const shared of [false,true]){
    await p.click('#newNote');await p.fill('#message',shared?'Câu hỏi':'Riêng tư');
    if(shared)await p.check('#share');
    await p.click('#saveNote'); await p.waitForFunction(n=>document.getElementById('total').textContent===String(n),shared?2:1);
   }
  }else{
   assert.equal(await p.locator('.entry').count(),1);await p.getByText('Trả lời',{exact:true}).click();
   await p.fill('#message','Giải thích');await p.click('#saveNote');await p.waitForSelector('.reply');
   assert.equal(replies[0].note_id,'2');assert.equal(replies[0].author,'b');
  }
 }
 console.log('Mock login, private + shared notes, second member reply passed');
 }finally{await browser.close()}
})();
