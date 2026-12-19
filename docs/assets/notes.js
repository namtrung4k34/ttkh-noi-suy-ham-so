(() => {
'use strict';
const $ = id => document.getElementById(id);
const article = document.querySelector('article');
const config = window.studyConfig;
const enabled = /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(config.url) && !!config.key;
const labels = {important:'Quan trọng', question:'Chưa hiểu', oral:'Vấn đáp', memo:'Cá nhân'};
const colors = {important:'#ffe398',question:'#ffc9bf',oral:'#c8e3ff',memo:'#b8eccf'};
const make = (tag, text, cls='') => {
  const e = document.createElement(tag);
  e.textContent = text;
  e.className = cls;
  return e;
};
function button(text, fn, cls) {
  const b=make('button',text,cls);
  b.type='button';
  b.onclick=()=>run(fn);
  return b;
}
function warn(text) { $('warning').textContent=text; }
async function run(fn) {
  warn('');
  try { await fn(); } catch(e) { warn(e.message); }
}
for(const [key,label] of Object.entries(labels)) {
  $('category').add(new Option(label,key));
}
const db = new Promise((resolve,reject)=>{
  const req=indexedDB.open('ttkh-report-notes',1);
  req.onupgradeneeded=()=>req.result.createObjectStore('notes',{keyPath:'id'});
  req.onerror=()=>reject(new Error('Không mở được bộ nhớ trình duyệt.'));
  req.onsuccess=()=>resolve(req.result);
});
async function local(method, value) {
  const conn=await db;
  return new Promise((resolve,reject)=>{
    const tx=conn.transaction('notes',method==='getAll'?'readonly':'readwrite');
    const store=tx.objectStore('notes');
    const req=method==='getAll'?store.getAll():store[method](value);
    tx.oncomplete=()=>resolve(req.result);
    tx.onabort=()=>reject(new Error('Không lưu được. Hãy kiểm tra dung lượng trình duyệt.'));
  });
}

// Keep the original article text intact. Anchor to the section plus a quote and its context.
const blocks=[...article.querySelectorAll('h1,h2,h3,h4,p,figure,.tw,.dl,.hq,.vd,.dn,.katex-display,li')]
  .filter(b=>b.closest('section') && !b.parentElement.closest('figure,.tw,.dl,.hq,.vd,.dn,li')
    && !(b.tagName==='P' && b.querySelector('.katex-display') && !b.innerText.trim().replace(b.querySelector('.katex-display').innerText.trim(),'')));
const section=b=>b.closest('section');
const group=new Map();
for(const b of blocks) {
  const id=section(b).id;
  if(!group.has(id)) group.set(id,[]);
  group.get(id).push(b);
}
function anchor(b,start=0,end=b.textContent.length,selected=false) {
  const s=section(b), text=b.textContent;
  return {blockId:b.id,section:s.id,title:s.querySelector('h1,h2,h3,h4')?.innerText.trim().slice(0,160)||s.id,
    index:group.get(s.id).indexOf(b),tag:b.tagName,start,
    quote:text.slice(start,Math.min(end,start+1500)),before:text.slice(Math.max(0,start-48),start),
    after:text.slice(end,end+48),selected};
}
function locate(a) {
  const candidates=group.get(a.section)||[];
  const match=(b,i)=>i>=0 && b.textContent.slice(i,i+a.quote.length)===a.quote;
  const orig=candidates[a.index];
  if(orig && orig.tagName===a.tag && match(orig,a.start)) return [orig,a.start];
  // Whole-block notes can follow a revised caption or example. Text selections
  // still require a matching quote. Older notes did not store the block ID.
  if(!a.selected) {
    let id=a.blockId;
    if(!id && a.section==='vì-sao-thêm-nút-cách-đều-có-thể-làm-sai-số-tăng'){
      const prefix=a.quote.trimStart();
      if(prefix.startsWith('Ví dụ 2.3 (Sai số chính xác với số nút lẻ)')) id='vd:runge';
      if(prefix.startsWith('Hình 1. T9. Đa thức nút')) id='fig:t9';
    }
    const block=id && candidates.find(b=>b.id===id && b.tagName===a.tag);
    if(block) return [block,0];
  }
  const hits=[];
  for(const b of candidates.filter(b=>b.tagName===a.tag)) {
    if(!a.quote) continue;
    let i=b.textContent.indexOf(a.quote);
    while(i>=0) {
      hits.push([b,i]);
      i=b.textContent.indexOf(a.quote,i+a.quote.length);
    }
  }
  if(hits.length===1) return hits[0];
  const exact=hits.filter(([b,i])=>b.textContent.slice(0,i).endsWith(a.before)
    && b.textContent.slice(i+a.quote.length).startsWith(a.after));
  return exact.length===1?exact[0]:null;
}
function rangeAt(b,start,len) {
  const r=document.createRange(), walker=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);
  let pos=0, found=false;
  for(let t=walker.nextNode();t;t=walker.nextNode()){
    const next=pos+t.length;
    if(!found && start<next){r.setStart(t,start-pos);found=true;}
    if(found && start+len<=next){r.setEnd(t,start+len-pos);return r;}
    pos=next;
  }
}
// A note may continue over the following blocks: anchor.more holds their anchors.
const parts=a=>[a,...(a.more||[])];
const formula=node=>(node.nodeType===1?node:node.parentElement).closest('.katex');
// Formulas are highlighted whole, half a fraction is never useful.
function snap(r) {
  const first=formula(r.startContainer), last=formula(r.endContainer);
  if(first) r.setStartBefore(first);
  if(last) r.setEndAfter(last);
  return r;
}
function selectedAnchor(range) {
  const found=[];
  for(const b of blocks) {
    if(!range.intersectsNode(b) || found.some(([outer])=>outer.contains(b))) continue;
    const r=document.createRange();
    r.selectNodeContents(b);
    if(range.compareBoundaryPoints(Range.START_TO_START,r)>0) r.setStart(range.startContainer,range.startOffset);
    if(range.compareBoundaryPoints(Range.END_TO_END,r)<0) r.setEnd(range.endContainer,range.endOffset);
    snap(r);
    const text=r.toString();
    if(!text.trim()) continue;
    const prefix=document.createRange();
    prefix.selectNodeContents(b);
    prefix.setEnd(r.startContainer,r.startOffset);
    const start=prefix.toString().length+text.length-text.trimStart().length;
    found.push([b,anchor(b,start,start+text.trim().length,true)]);
  }
  if(!found.length) return null;
  const [first,...more]=found.map(([,a])=>a);
  return more.length?{...first,more}:first;
}
let notes=[], replies=[], members={}, session=null, editing=null, selection=null, active=null, kindFilter='', marks=[];
const pins=new Map();
const owner=()=>session?.user.id||'local';
const displayName=id=>members[id]||'Thành viên';
const privateNotes=()=>notes.filter(n=>!n.shared && n.author===owner());
function openPanel() {
  $('notes').hidden=false;
  document.body.classList.add('reading-notes');
  $('notebook').setAttribute('aria-expanded','true');
  $('notebook').hidden=true;
}
function closePanel() {
  $('notes').hidden=true;
  document.body.classList.remove('reading-notes');
  $('notebook').hidden=false;
  $('notebook').setAttribute('aria-expanded','false');
}
$('notebook').onclick=openPanel;
$('closeNotes').onclick=closePanel;
function jump(n) {
  const hit=locate(n.anchor);
  if(!hit) return warn('Đoạn gốc đã thay đổi. Hãy tìm theo trích dẫn.');
  if(innerWidth<1150) closePanel();
  const b=hit[0];
  b.scrollIntoView({block:'center',behavior:'instant'});
  b.classList.add('note-target');
  setTimeout(()=>b.classList.remove('note-target'),2200);
}
function current() {
  return blocks.find(b=>b.getBoundingClientRect().bottom>100) || blocks.at(-1);
}
for(const b of blocks){
  const pin=button('+',()=>{
    if(!notes.some(n=>locate(n.anchor)?.[0]===b)) return compose({anchor:anchor(b)});
    openPanel(); resetFilters(); active=b; render();
    $('entries').querySelector('.focused')?.scrollIntoView({block:'nearest'});
  },'note-pin');
  pin.setAttribute('aria-label','Ghi chú tại đoạn này');
  pin.tabIndex=-1;
  pins.set(b,pin);
  article.append(pin);
  b.addEventListener('mouseenter',()=>pin.classList.add('near'));
  b.addEventListener('mouseleave',()=>setTimeout(()=>pin.classList.remove('near'),350));
}
function positionPins(){
  const top=article.getBoundingClientRect().top;
  let prev=-30;
  for(const [b,pin] of pins) {
    const y=b.getBoundingClientRect().top-top;
    pin.style.top=Math.max(y,prev+25)+'px';
    prev=Math.max(y,prev+25);
  }
}
new ResizeObserver(positionPins).observe(article);
document.fonts.ready.then(positionPins);
function updateSelection(){
  const sel=getSelection(), bar=$('toolbar');
  bar.hidden=true;
  selection=null;
  if(!sel.rangeCount || sel.isCollapsed) return;
  const r=sel.getRangeAt(0);
  if(!r.intersectsNode(article)) return;
  const box=r.getBoundingClientRect();
  if(box.bottom<60 || box.top>innerHeight) return;
  selection=selectedAnchor(r);
  if(!selection) return;
  closePeek();
  bar.hidden=false;
  bar.style.left=Math.max(5,Math.min(innerWidth-bar.offsetWidth-5,box.left))+'px';
  // Phones show their own copy menu above the selection, so stay below it there.
  const y=matchMedia('(pointer:coarse)').matches?box.bottom+14:box.top-bar.offsetHeight-8;
  bar.style.top=Math.min(innerHeight-bar.offsetHeight-8,Math.max(62,y))+'px';
}
function take() {
  const a=selection;
  if(JSON.stringify(a).length>15000) throw new Error('Đoạn chọn quá dài. Hãy chọn ngắn hơn.');
  getSelection().removeAllRanges();
  $('toolbar').hidden=true;
  return a;
}
const samePlace=(a,b)=>a.section===b.section && a.index===b.index && a.start===b.start && a.quote===b.quote
  && (a.more?.length||0)===(b.more?.length||0);
async function highlight(kind) {
  if(!selection) return;
  const a=take();
  const old=notes.find(n=>n.author===owner() && samePlace(n.anchor,a));
  const note=await save(old?{kind}:{anchor:a,body:'',kind,shared:false},old);
  await refresh();
  const label='Đã đánh dấu: '+labels[kind];
  if(old) return toast(label);
  toast(label,['Viết thêm',()=>compose({anchor:a,old:notes.find(n=>n.id===note.id)})],
    ['Hoàn tác',async()=>{await erase(notes.find(n=>n.id===note.id));await refresh();}]);
}
Object.entries(labels).forEach(([kind,label],i)=>{
  const b=button('',()=>highlight(kind),'swatch');
  b.style.backgroundColor=colors[kind];
  b.title=label+' (phím '+(i+1)+')';
  b.setAttribute('aria-label','Đánh dấu: '+label);
  $('swatches').append(b);
});
function toast(text,...actions) {
  const box=$('toast');
  box.replaceChildren(make('span',text),...actions.map(([label,fn])=>button(label,async()=>{box.hidden=true;await fn();})));
  box.hidden=false;
  clearTimeout(toast.timer);
  toast.timer=setTimeout(()=>{box.hidden=true;},7000);
}

// Click highlighted text to read its notes in place.
function closePeek() { $('peek').hidden=true; }
function marksAt(x,y) {
  return marks.filter(({range})=>[...range.getClientRects()].some(c=>x>=c.left-1 && x<=c.right+1 && y>=c.top-2 && y<=c.bottom+2));
}
function peek(list,x,y) {
  const box=$('peek');
  box.replaceChildren(...list.map(n=>{
    const item=make('div','','peek-note');
    item.style.setProperty('--tone',colors[n.kind]);
    item.append(make('small',caption(n)));
    const text=make('div','','content');
    if(n.body) math(text,n.body); else text.append(make('em','Chỉ đánh dấu, chưa có nội dung.'));
    item.append(text);
    const row=make('div','','row');
    if(n.author===owner()) {
      for(const [kind,label] of Object.entries(labels)) {
        const b=button('',async()=>{closePeek();if(kind!==n.kind){await save({kind},n);await refresh();}},'swatch'+(kind===n.kind?' on':''));
        b.style.backgroundColor=colors[kind];
        b.title='Đổi thành '+label;
        b.setAttribute('aria-label',b.title);
        row.append(b);
      }
      row.append(button(n.body?'Sửa':'Viết thêm',()=>{closePeek();compose({anchor:n.anchor,old:n});}),
        button('Xóa',()=>{closePeek();return remove(n);}));
    }
    const replyCount=replies.filter(c=>c.note_id===n.id).length;
    row.append(button(replyCount?replyCount+' trả lời':'Mở trong sổ',()=>{closePeek();reveal(n);}));
    item.append(row);
    return item;
  }));
  box.hidden=false;
  const room=document.documentElement.clientWidth-($('notes').hidden||innerWidth<1150?0:$('notes').offsetWidth);
  box.style.left=Math.max(8,Math.min(room-box.offsetWidth-8,x-40))+'px';
  const below=y+18, above=y-box.offsetHeight-18;
  box.style.top=scrollY+(below+box.offsetHeight>innerHeight-8 && above>60?above:below)+'px';
}
function reveal(n) {
  openPanel(); resetFilters(); active=locate(n.anchor)?.[0]; render();
  $('entries').querySelector('[data-id="'+n.id+'"]')?.scrollIntoView({block:'center'});
}
article.addEventListener('click',e=>{
  if(e.target.closest('a,button,img,input,summary') || !getSelection().isCollapsed) return;
  const hits=[...new Set(marksAt(e.clientX,e.clientY).map(m=>m.note))];
  if(hits.length) peek(hits,e.clientX,e.clientY); else closePeek();
});
document.addEventListener('pointerdown',e=>{
  if(!e.target.closest('#peek,article')) closePeek();
});
let hover=0;
article.addEventListener('pointermove',e=>{
  if(e.pointerType!=='mouse' || !marks.length || hover) return;
  hover=requestAnimationFrame(()=>{
    hover=0;
    article.classList.toggle('on-mark',!e.buttons && marksAt(e.clientX,e.clientY).length>0);
  });
});
document.addEventListener('selectionchange',updateSelection);
$('toolbar').onpointerdown=e=>e.preventDefault();
$('annotate').onclick=()=>run(()=>{if(selection) compose({anchor:take()});});
$('newNote').onclick=()=>compose({anchor:anchor(active||current())});
window.addEventListener('scroll',()=>{
  updateSelection();
  active=null;
  clearTimeout(window.studyPositionTimer);
  window.studyPositionTimer=setTimeout(()=>{
    if(article.getBoundingClientRect().top<120) {
      const b=current();
      localStorage.setItem('ttkh-position',JSON.stringify([section(b).id,group.get(section(b).id).indexOf(b)]));
    }
  },400);
},{passive:true});
const saved=JSON.parse(localStorage.getItem('ttkh-position')||'null');
const last=saved && group.get(saved[0])?.[saved[1]];
if(last && !location.hash) document.querySelector('.pdfbar').append(button('Đọc tiếp',()=>last.scrollIntoView({block:'center'}),'btn'));

// Never send local notes on sign-in. A new session is kept only in this tab's memory.
async function api(path,method='GET',payload,auth=session) {
  const headers={apikey:config.key,'Content-Type':'application/json'};
  if(auth) headers.Authorization='Bearer '+auth.access_token;
  if(method!=='GET' && path.startsWith('rest/')) headers.Prefer='return=representation';
  const res=await fetch(config.url+'/'+path,{method,headers,body:JSON.stringify(payload),cache:'no-store',redirect:'error'});
  if(!res.ok) throw new Error(path.startsWith('auth/')?'Không đăng nhập được. Kiểm tra tài khoản và mật khẩu.':
    res.status===401?'Phiên đã hết hạn. Hãy sao chép nội dung đang viết và đăng nhập lại.':'Chưa đồng bộ được. Kiểm tra kết nối và quyền thành viên.');
  return res.status===204?null:res.json();
}
async function remoteRows(table,auth) {
  const data=[];
  for(let offset=0;;offset+=200){
    const page=await api('rest/v1/study_'+table+'?select=*&order=id&limit=200&offset='+offset,'GET',undefined,auth);
    data.push(...page);
    if(page.length<200) return data;
  }
}
function checkAnchor(a,inner=false) {
  return a && (a.more===undefined || !inner && Array.isArray(a.more) && a.more.every(m=>checkAnchor(m,true))) && ['section','title','tag','quote','before','after'].every(k=>typeof a[k]==='string' && a[k].length<=1500)
    && Number.isInteger(a.index) && Number.isInteger(a.start) && a.start>=0;
}
let refreshId=0;
async function refresh(auth=session) {
  const id=++refreshId;
  let data, thread=[], roster={};
  if(auth){
    const [people,items,answers]=await Promise.all(['members','notes','replies'].map(k=>remoteRows(k,auth)));
    roster=Object.fromEntries(people.map(m=>[m.id,m.name]));
    if(!roster[auth.user.id]) throw new Error('Tài khoản chưa thuộc Nhóm 20.');
    data=items;thread=answers.sort((a,b)=>a.created.localeCompare(b.created));
  } else data=await local('getAll');
  if(id!==refreshId) return;
  session=auth; members=roster; replies=thread;
  notes=data.filter(n=>checkAnchor(n.anchor)).sort((a,b)=>b.created.localeCompare(a.created));
  $('status').textContent=auth?displayName(owner())+' · Nhóm 20':'Riêng trên thiết bị này';
  $('login').hidden=!enabled || !!auth;
  $('logout').hidden=!auth;
  $('access').textContent=auth?'Chỉ ghi chú được chia sẻ mới hiện với cả nhóm. Phiên đăng nhập kết thúc khi tải lại trang.':
    enabled?'Đăng nhập để dùng sổ cá nhân trên máy chủ và thảo luận nhóm. Sổ trên thiết bị vẫn tách riêng.':
    'Đã có thể lưu riêng trên trình duyệt. Thảo luận nhóm sẽ mở khi quản trị viên kết nối Supabase. Nên xuất JSON trước khi xóa dữ liệu web.';
  render();
}
$('login').onsubmit=e=>{
  e.preventDefault();
  run(async()=>{
    if(editing) throw new Error('Hãy lưu hoặc hủy ghi chú trước khi đổi sổ.');
    const [email,password]=e.target.elements;
    const auth=await api('auth/v1/token?grant_type=password','POST',{email:email.value.trim(),password:password.value},null);
    password.value='';
    await refresh(auth);
    $('account').open=false;
    resetFilters(); render(); resumeDraft();
  });
};
$('logout').onclick=()=>run(async()=>{
  if(editing && !confirm('Bỏ bản đang viết và đăng xuất?')) return;
  const old=session;
  cancel();
  session=null; notes=[]; replies=[]; members={};render();
  await refresh(null);
  resumeDraft();
  await api('auth/v1/logout?scope=local','POST',undefined,old);
});
setInterval(()=>{
  if(session && !document.hidden && !editing && !$('fileNotes').files.length) {
    refresh().catch(e=>warn(e.message));
  }
},20000);
async function save(data,old) {
  if(session) {
    if(!old) return (await api('rest/v1/study_notes','POST',data))[0];
    const result=await api('rest/v1/study_notes?id=eq.'+old.id+'&version=eq.'+old.version,
      'PATCH',{...data,version:old.version+1});
    if(!result.length) throw new Error('Ghi chú đã thay đổi trên thiết bị khác. Sao chép nội dung và mở lại.');
    return result[0];
  }
  const row=old?{...old,...data}:{...data,id:crypto.randomUUID(),author:'local',
    created:new Date().toISOString(),done:false,shared:false};
  await local('put',row);
  return row;
}
async function erase(n) {
  if(!n) return;
  if(session) await api('rest/v1/study_notes?id=eq.'+n.id,'DELETE');
  else await local('delete',n.id);
  if(editing?.old?.id===n.id || editing?.parent?.id===n.id) cancel();
}
// A device note can be put back as it was. The server also drops replies, so ask first there.
async function remove(n) {
  if(session && !confirm('Xóa ghi chú'+(n.shared?' và mọi trả lời liên quan':'')+'?')) return;
  await erase(n);
  await refresh();
  if(session) toast('Đã xóa ghi chú.');
  else toast('Đã xóa ghi chú.',['Hoàn tác',async()=>{await local('put',n);await refresh();}]);
}
const caption=n=>[labels[n.kind],n.shared?displayName(n.author)+' · Nhóm':'Riêng tư',
  new Date(n.created).toLocaleDateString('vi-VN'),n.done?'Đã xong':''].filter(Boolean).join(' · ');
function ranges(a) {
  const list=[];
  for(const part of parts(a)) {
    const hit=locate(part);
    const r=hit && rangeAt(hit[0],hit[1],part.selected?part.quote.length:hit[0].textContent.length);
    if(r) list.push([hit[0],r]);
  }
  return list;
}
// Copy the passage from the page so formulas stay readable; fall back to the stored text.
function excerpt(container,a) {
  container.replaceChildren();
  const found=ranges(a);
  if(found.length<parts(a).length) {
    container.textContent=parts(a).map(p=>p.quote.trim()).join('\n').slice(0,400);
    return;
  }
  for(const [,r] of found) {
    const line=make('div','');
    line.append(snap(r.cloneRange()).cloneContents());
    for(const e of line.querySelectorAll('[id]')) e.removeAttribute('id');
    for(const e of line.querySelectorAll('[data-mark]')) delete e.dataset.mark;
    container.append(line);
  }
}
function math(container,text){
  container.replaceChildren();
  for(const part of text.split(/(\$[^$\n]+\$)/g)){
    if(part.length>2 && part.startsWith('$') && part.endsWith('$')) {
      const span=make('span','');
      try {
        katex.render(part.slice(1,-1),span,{trust:false,throwOnError:true,maxExpand:200,maxSize:10,output:'html'});
      } catch {span.textContent=part;}
      container.append(span);
    } else container.append(document.createTextNode(part));
  }
}
function compose(item) {
  warn('');
  if(editing && !confirm('Bỏ bản đang viết để mở ghi chú khác?')) return;
  openPanel();
  editing=item;
  const original=item.old || item.parent;
  $('account').open=false;
  $('compose').hidden=false;
  $('newNote').hidden=true;
  $('compose').querySelector('textarea').required=!!item.parent;
  $('action').textContent=item.parent?'Trả lời nhóm':item.old?'Sửa ghi chú':'Ghi chú mới';
  excerpt($('quote'),item.anchor);
  $('message').value=item.body??item.old?.body??'';
  $('category').value=item.kind||original?.kind||'important';
  $('category').hidden=!!item.parent;
  $('share').checked=!!(original?.shared||item.shared);
  $('shareLabel').hidden=!!original||!session;
  draft();
  $('message').focus({preventScroll:true});
  $('compose').scrollIntoView({block:'nearest',behavior:'instant'});
}
function draft(){
  if(!editing) return;
  const body=$('message').value,kind=$('category').value,shared=$('share').checked;
  math($('preview'),body.includes('$')?body:'');
  $('privacy').textContent=shared?'Cả nhóm sẽ đọc được nội dung này.':session?'Chỉ tài khoản của bạn đọc được.':'Chỉ trên thiết bị này · Tự lưu bản nháp.';
  $('saveNote').textContent=editing.parent?'Gửi trả lời':shared?'Lưu cho nhóm':'Lưu riêng';
  if(!session) {
    try {localStorage.setItem('ttkh-draft',JSON.stringify({...editing,body,kind,shared:false}));}
    catch {warn('Không thể tự lưu bản nháp. Hãy bấm Lưu riêng.');}
  }
}
function resumeDraft(){
  if(session) return;
  const d=JSON.parse(localStorage.getItem('ttkh-draft')||'null');
  if(d?.body && checkAnchor(d.anchor)){
    if(d.old) d.old=notes.find(n=>n.id===d.old.id);
    compose(d);
  }
}
function cancel(){
  if(!session) localStorage.removeItem('ttkh-draft');
  editing=null;
  $('compose').hidden=true;$('newNote').hidden=false;
  $('message').value='';$('preview').replaceChildren();$('quote').textContent='';
}
$('cancel').onclick=cancel;
$('compose').oninput=draft;
$('compose').onsubmit=e=>{
  e.preventDefault();
  run(async()=>{
    const body=$('message').value.trim(),kind=$('category').value;
    const {anchor,old,parent}=editing;
    if(!body && (parent||$('share').checked)) throw new Error('Hãy nhập nội dung để chia sẻ.');
    $('saveNote').disabled=true;
    try{
      if(parent) await api('rest/v1/study_replies','POST',{note_id:parent.id,body});
      else if(old) await save({body,kind},old);
      else await save({anchor,body,kind,shared:!!session && $('share').checked});
      cancel();resetFilters();await refresh();
    } finally { $('saveNote').disabled=false; }
  });
};
function resetFilters(){
  $('scope').value='';kindFilter='';$('searchNotes').value='';
}
function render() {
  $('total').textContent=notes.length;
  const highlights={}, counts=new Map(), bySection=new Map();
  const query=$('searchNotes').value.trim().toLowerCase(), scope=$('scope').value;
  const list=$('entries'); list.replaceChildren();
  closePeek();
  marks=[];
  for(const e of article.querySelectorAll('[data-mark]')) delete e.dataset.mark;
  let sorted=notes;
  if($('order').value!=='new') {
    const place=n=>{const hit=locate(n.anchor);return hit?[blocks.indexOf(hit[0]),hit[1]]:[Infinity,0];};
    sorted=notes.map(n=>[n,place(n)]).sort(([,p],[,q])=>(p[0]===q[0]?0:p[0]-q[0])||p[1]-q[1]).map(([n])=>n);
  }
  for(const n of sorted){
    const a=n.anchor, hit=locate(a), b=hit?.[0];
    for(const [el,r] of ranges(a)) {
      if(window.Highlight) (highlights[n.kind]??=new Highlight()).add(r);
      marks.push({note:n,range:r});
      // Text highlights leave gaps between the symbols of a formula, so colour the formula itself.
      for(const k of el.querySelectorAll('.katex')) if(r.intersectsNode(k)) k.dataset.mark=n.kind;
    }
    if(hit) {
      const count=counts.get(b)||{num:0,color:colors[n.kind]};
      count.num++; counts.set(b,count);
      let s=section(b);
      while(s){
        bySection.set(s.id,(bySection.get(s.id)||0)+1);
        s=s.parentElement.closest('section');
      }
    }
    const thread=replies.filter(c=>c.note_id===n.id);
    if((kindFilter && n.kind!==kindFilter) ||
        (scope==='mine' && n.shared) || (scope==='team' && !n.shared) ||
        (scope==='open' && n.done) || (scope==='done' && !n.done) ||
        ![a.title,...parts(a).map(p=>p.quote),n.body,...thread.map(c=>c.body)].join(' ').toLowerCase().includes(query)) continue;
    const card=make('div','','entry'+(b && b===active?' focused':'')+(n.done?' done':''));
    card.dataset.id=n.id;
    card.style.setProperty('--tone',colors[n.kind]);
    card.append(button(a.title,()=>jump(n),'jump'));
    if(!hit) card.append(make('div','Không tìm thấy đoạn gốc','lost'));
    card.append(make('small',caption(n)));
    const passage=make('blockquote','');excerpt(passage,a);card.append(passage);
    const content=make('div','','content');math(content,n.body);card.append(content);
    for(const c of thread){
      const reply=make('div','','reply'), text=make('div','','content');
      math(text,c.body);reply.append(make('small',displayName(c.author)),text);
      if(c.author===owner()) reply.append(button('Xóa trả lời',async()=>{
        if(!confirm('Xóa trả lời của bạn?')) return;
        await api('rest/v1/study_replies?id=eq.'+c.id,'DELETE');await refresh();
      }));
      card.append(reply);
    }
    const actions=make('div','','row');
    if(n.shared) actions.append(button('Trả lời',()=>compose({anchor:a,parent:n})));
    if(n.author===owner()){
      actions.append(button(n.done?'Mở lại':'Đã xong',async()=>{await save({done:!n.done},n);await refresh();}),
        button('Sửa',()=>compose({anchor:a,old:n})),
        button('Xóa',()=>remove(n)));
      if(session && !n.shared) actions.append(button('Chia sẻ bản sao',()=>compose({anchor:a,body:n.body,kind:n.kind,shared:true})));
    }
    card.append(actions);list.append(card);
  }
  if(!list.childElementCount) list.append(make('p',notes.length?'Không có ghi chú phù hợp.':'Bôi đen chữ rồi chọn màu để đánh dấu, hoặc bấm dấu + cạnh đoạn, công thức, bảng hay hình để viết ghi chú.'));
  $('kinds').replaceChildren(...[['','Tất cả'],...Object.entries(labels)].map(([kind,label])=>{
    const num=kind?notes.filter(n=>n.kind===kind).length:notes.length;
    const chip=button(label+' '+num,()=>{kindFilter=kind;render();},'chip');
    chip.setAttribute('aria-pressed',String(kindFilter===kind));
    if(kind) chip.style.setProperty('--tone',colors[kind]);
    return chip;
  }));
  for(const [b,pin] of pins){
    const item=counts.get(b);
    pin.classList.toggle('marked',!!item);
    pin.textContent=item?.num||'+';
    pin.style.backgroundColor=item?.color||'';
  }
  for(const link of document.querySelectorAll('.toc a')){
    const count=bySection.get(decodeURIComponent(link.hash.slice(1)));
    if(count) link.dataset.count=count; else delete link.dataset.count;
  }
  if(CSS.highlights) for(const key of Object.keys(labels)){
    CSS.highlights.delete(key);
    if(highlights[key]) CSS.highlights.set(key,highlights[key]);
  }
}
for(const id of ['scope','searchNotes']) $(id).oninput=render;
$('order').value=localStorage.getItem('ttkh-note-order')||'';
$('order').oninput=()=>{localStorage.setItem('ttkh-note-order',$('order').value);render();};
function download(format){
  const data=privateNotes();
  const text=format==='json'?JSON.stringify(data,null,2):
    data.map(n=>['## '+n.anchor.title,labels[n.kind]+(n.done?' · Đã xong':''),'> '+parts(n.anchor).map(p=>p.quote.trim()).join('\n\n').replaceAll('\n','\n> '),n.body].join('\n\n')).join('\n\n');
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));
  a.download='ghi-chu-noi-suy.'+format;a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1000);
}
$('jsonNotes').onclick=()=>download('json');
$('mdNotes').onclick=()=>download('md');
$('readNotes').onclick=()=>$('fileNotes').click();
$('fileNotes').onchange=e=>run(async()=>{
  const file=e.target.files[0];e.target.value='';
  if(!file) return;
  if(file.size>5000000) throw new Error('Tệp vượt quá 5 MB.');
  const data=JSON.parse(await file.text());
  if(!Array.isArray(data)||!data.every(n=>n && checkAnchor(n.anchor) && Object.hasOwn(labels,n.kind)
    && typeof n.body==='string' && n.body.length<=8000)) throw new Error('Tệp ghi chú không hợp lệ.');
  if(!confirm('Nhập '+data.length+' bản sao riêng vào '+(session?'tài khoản này':'thiết bị này')+'?')) return;
  for(const {anchor,kind,body,done,created} of data){
    if(session) await save({anchor,kind,body,shared:false});
    else await local('put',{id:crypto.randomUUID(),author:'local',anchor,kind,body,done:!!done,shared:false,
      created:typeof created==='string'?created:new Date().toISOString()});
  }
  resetFilters();await refresh();
});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape') {
    if(!$('peek').hidden) return closePeek();
    if(!$('toolbar').hidden) {$('toolbar').hidden=true;return;}
    return closePanel();
  }
  if(e.key==='Enter' && (e.ctrlKey||e.metaKey) && e.target===$('message')) {
    e.preventDefault();
    return $('compose').requestSubmit();
  }
  if(e.ctrlKey || e.metaKey || e.altKey || $('toolbar').hidden || e.target.closest?.('input,textarea,select')) return;
  const kind=Object.keys(labels)[Number(e.key)-1];
  if(kind) {e.preventDefault();run(()=>highlight(kind));}
  else if(e.key.toLowerCase()==='n') {e.preventDefault();$('annotate').click();}
});
run(async()=>{await refresh();resumeDraft();});
})();
