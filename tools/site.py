import re, os, csv, shutil, html, subprocess, glob
from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import HtmlFormatter
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bao_cao

REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+''; D=REPO+'/docs'; GH='https://github.com/vylkdajia/ttkh-noi-suy-ham-so'
NSL=len(glob.glob(D+'/slide/s-*.webp'))
os.makedirs(D+'/assets/katex/fonts',exist_ok=True); os.makedirs(D+'/hinh',exist_ok=True)
shutil.copy(os.path.dirname(os.path.abspath(__file__))+'/node_modules/katex/dist/katex.min.css',D+'/assets/katex/')
for f in glob.glob(os.path.dirname(os.path.abspath(__file__))+'/node_modules/katex/dist/fonts/*.woff2'): shutil.copy(f,D+'/assets/katex/fonts/')
for f in glob.glob(REPO+'/code/hinh/*.png'): shutil.copy(f,D+'/hinh/')
# KaTeX css cũng tham chiếu .woff/.ttf: bỏ các nguồn đó để trình duyệt chỉ tải woff2
css=open(D+'/assets/katex/katex.min.css').read()
css=re.sub(r',url\(fonts/[^)]+\.woff\) format\("woff"\)','',css); css=re.sub(r',url\(fonts/[^)]+\.ttf\) format\("truetype"\)','',css)
open(D+'/assets/katex/katex.min.css','w').write(css)

NAV=[('index.html','Trang chủ'),('bao-cao.html','Báo cáo'),('slide.html','Slide'),('thi-nghiem.html','Thí nghiệm'),('mo-phong.html','Mô phỏng'),('ma-nguon.html','Mã nguồn'),('van-dap.html','Vấn đáp')]
def page(fn,title,body,katex=False,wide=False,extra=''):
    nav=''.join(f'<a href="{h}"{" class=on" if h==fn else ""}>{t}</a>' for h,t in NAV)
    k='<link rel="stylesheet" href="assets/katex/katex.min.css">' if katex else ''
    s=f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – Nội suy hàm số – Nhóm 20</title>
<link rel="stylesheet" href="assets/style.css">{k}{extra}</head>
<body>
<header class="top"><div class="bar"><a class="brand" href="index.html"><span>Nội suy hàm số</span><small>IT4110 · Nhóm 20</small></a>
<input type="checkbox" id="mn"><label for="mn" class="burger">☰</label>
<nav>{nav}<a href="{GH}" class="gh">GitHub ↗</a></nav></div></header>
<main class="{"wide" if wide else ""}">
{body}
</main>
<footer>Nhóm 20 · Tính toán khoa học (IT4110) · Trường CNTT&amp;TT, Đại học Bách khoa Hà Nội · GVHD: TS. Tạ Duy Hoàng<br>
<a href="{GH}">Mã nguồn trên GitHub</a> · Báo cáo gốc LaTeX: <a href="{GH}/blob/main/bao-cao/main.tex">main.tex</a> · <a href="bao-cao.pdf">PDF</a></footer>
</body></html>'''
    open(f'{D}/{fn}','w').write(s)

STYLE=r'''
:root{--navy:#00376F;--navy2:#0a4a8f;--red:#C00000;--bg:#f5f6f8;--card:#fff;--line:#e3e6ea;--mut:#5b6573}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif;color:#1b1f24;background:var(--bg)}
a{color:var(--navy2)}a:hover{color:var(--red)}
.top{position:sticky;top:0;z-index:50;background:var(--navy);color:#fff;box-shadow:0 2px 6px #0003}
.bar{max-width:1240px;margin:0 auto;display:flex;align-items:center;gap:1rem;padding:.55rem 1rem}
.brand{color:#fff;text-decoration:none;display:flex;flex-direction:column;line-height:1.15;margin-right:auto}
.brand span{font-weight:700;font-size:1.08rem}.brand small{opacity:.8;font-size:.78rem}
nav{display:flex;gap:.2rem;flex-wrap:wrap}
nav a{color:#fff;text-decoration:none;padding:.4rem .75rem;border-radius:6px;font-size:.95rem}
nav a:hover{background:#ffffff22;color:#fff}nav a.on{background:#fff;color:var(--navy);font-weight:600}
nav a.gh{border:1px solid #ffffff66}
#mn,.burger{display:none}
@media(max-width:1080px){.burger{display:block;font-size:1.5rem;cursor:pointer;padding:0 .3rem}
 nav{display:none;position:absolute;top:100%;left:0;right:0;background:var(--navy);flex-direction:column;padding:.5rem}
 #mn:checked~nav{display:flex}}
main{max-width:980px;margin:1.5rem auto;padding:0 1rem}main.wide{max-width:1240px}
footer{text-align:center;color:var(--mut);font-size:.85rem;padding:2rem 1rem;border-top:1px solid var(--line);margin-top:2rem}
.card{background:var(--card);border-radius:12px;padding:1.3rem 1.5rem;margin:1.2rem 0;box-shadow:0 1px 3px #0000000f,0 0 0 1px #00000008}
h1,h2,h3{color:var(--navy);line-height:1.3}
.hero{background:linear-gradient(135deg,var(--navy),#145da0);color:#fff;border-radius:14px;padding:2rem 2rem 1.6rem;margin-top:1rem}
.hero h1{color:#fff;margin:.3rem 0 .4rem;font-size:2rem}.hero p{margin:.25rem 0;opacity:.92}
.btns{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1.1rem}
.btn{display:inline-block;padding:.55rem 1.05rem;border-radius:8px;text-decoration:none;font-weight:600;background:#fff;color:var(--navy);border:1px solid var(--navy)}
.btn:hover{background:var(--navy);color:#fff}.btn.red{background:var(--red);color:#fff;border-color:var(--red)}.btn.red:hover{background:#900;color:#fff}
.hero .btn{border-color:#fff}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem}
.tile{display:block;background:var(--card);border-radius:12px;padding:1.1rem 1.2rem;text-decoration:none;color:inherit;box-shadow:0 1px 3px #0000000f,0 0 0 1px #00000008;transition:transform .15s,box-shadow .15s}
.tile:hover{transform:translateY(-3px);box-shadow:0 6px 18px #00376f22;color:inherit}
.tile b{display:block;color:var(--navy);font-size:1.05rem;margin-bottom:.25rem}.tile span{color:var(--mut);font-size:.92rem}
table{border-collapse:collapse;margin:.8rem auto;font-size:.93rem;max-width:100%}
.tw{overflow-x:auto}
th,td{padding:.38rem .65rem;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
thead th,tr.header th{border-bottom:2px solid var(--navy);color:var(--navy)}
caption{caption-side:bottom;font-size:.88rem;color:var(--mut);padding-top:.4rem;text-align:left}
figure{margin:1.2rem 0;text-align:center}figure img,figure p img{max-width:100%;max-height:560px;border-radius:6px;background:#fff}
figure p{display:flex;gap:.6rem;justify-content:center;flex-wrap:wrap;margin:0}figure p img{max-width:49%;min-width:260px;flex:1}
figcaption{font-size:.9rem;color:var(--mut);margin-top:.4rem;text-align:left}
img.zoomable{cursor:zoom-in}
.lb{position:fixed;inset:0;background:#000d;display:none;align-items:center;justify-content:center;z-index:99;cursor:zoom-out}
.lb img{max-width:96vw;max-height:94vh;background:#fff;border-radius:6px}
.hl{color:var(--red);font-weight:600}.mut{color:var(--mut)}
/* báo cáo */
.doc{display:grid;grid-template-columns:270px 1fr;gap:2rem;align-items:start}
.toc{position:sticky;top:76px;max-height:calc(100vh - 90px);overflow:auto;font-size:.9rem;background:var(--card);border-radius:10px;padding:1rem;box-shadow:0 0 0 1px #00000010}
.toc a{display:block;text-decoration:none;color:#33404f;padding:.18rem .3rem;border-radius:4px}
.toc a.l2{padding-left:1.1rem;font-size:.86rem;color:var(--mut)}.toc a:hover,.toc a.act{background:#00376f12;color:var(--navy)}
.toc .t{font-weight:700;color:var(--navy);margin-bottom:.4rem}
@media(max-width:960px){.doc{grid-template-columns:1fr}.toc{position:static;max-height:none}}
article{background:var(--card);border-radius:12px;padding:1.6rem 2.1rem;box-shadow:0 0 0 1px #00000010;min-width:0}
article h1{font-size:1.5rem;border-bottom:2px solid var(--navy);padding-bottom:.3rem;margin-top:2.2rem}
article h2{font-size:1.22rem;margin-top:1.8rem}article>section:first-child h1{margin-top:0}
.header-section-number{color:var(--red);margin-right:.35rem}
.dn,.dl,.hq,.vd{border-left:4px solid var(--navy);background:#00376f08;padding:.5rem 1rem;margin:1rem 0;border-radius:0 8px 8px 0}
.proof{padding:0 1rem;border-left:2px dotted #b0b8c4;margin:.6rem 0 1rem}
.ytuong{border:1.5px solid var(--navy);border-radius:10px;padding:.2rem 1.1rem .4rem;background:#eef3fa;margin:1rem 0}
.ytuong::before{content:"Ý chính";display:block;font-weight:700;color:var(--navy);margin:.4rem 0 -.2rem}
.loinoi{border-left:4px solid #b85c00;background:#fff5ea;padding:.1rem 1.1rem;margin:1rem 0;border-radius:0 8px 8px 0}
.loinoi>p:first-child::before{content:"Diễn giải bằng lời. ";font-weight:700}
.thuattoan{border:1.5px solid #555;border-radius:10px;padding:.2rem 1.1rem .4rem;background:#f7f7f7;margin:1rem 0}
.thuattoan::before{content:"Thuật toán 1: Nội suy barycentric";display:block;font-weight:700;margin:.4rem 0 -.2rem}
.katex-display{overflow-x:auto;overflow-y:hidden;padding:.2rem 0}
.cite a{text-decoration:none}ol.refs li{margin:.35rem 0;font-size:.93rem}ol.refs li:target{background:#fff3c4}
.pdfbar{display:flex;gap:.6rem;flex-wrap:wrap;margin-bottom:1rem}
/* slide */
.viewer{background:#111;border-radius:10px;overflow:hidden;position:relative}
.viewer img{display:block;width:100%;height:auto;cursor:zoom-in}
.ctl{display:flex;align-items:center;justify-content:center;gap:.8rem;margin:.8rem 0}
.ctl button{font:inherit;padding:.45rem 1.1rem;border-radius:8px;border:1px solid var(--navy);background:#fff;color:var(--navy);cursor:pointer}
.ctl button:hover{background:var(--navy);color:#fff}
.thumbs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:.6rem}
.thumbs button{border:2px solid transparent;padding:0;border-radius:6px;overflow:hidden;cursor:pointer;background:none;position:relative}
.thumbs button.on{border-color:var(--red)}.thumbs img{width:100%;display:block}
.thumbs i{position:absolute;left:4px;bottom:4px;background:#000a;color:#fff;font-style:normal;font-size:.75rem;padding:0 .35rem;border-radius:4px}
.thumbs .bk i{background:var(--red)}
/* thí nghiệm */
.exp h2{display:flex;gap:.6rem;align-items:baseline}.exp h2 .tag{background:var(--navy);color:#fff;border-radius:6px;padding:.05rem .5rem;font-size:.9rem}
.links{font-size:.9rem;margin-top:.6rem}.links a{margin-right:.9rem}
.chips{display:flex;gap:.4rem;flex-wrap:wrap;margin:.6rem 0}.chips a{background:#fff;border:1px solid var(--line);border-radius:20px;padding:.2rem .75rem;text-decoration:none;font-size:.9rem}
/* code */
.code,code,pre{font-family:"DejaVu Sans Mono","Noto Sans Mono",Consolas,"Liberation Mono",monospace}
.code{background:#fbfbfc;border:1px solid var(--line);border-radius:10px;overflow:auto;font-size:.86rem}
.code pre{margin:0;padding:1rem;line-height:1.5}
.code .linenos{color:#9aa3ad;user-select:none;padding-right:.8rem}
.code span[id^="L"]:target{background:#fff3c4}
/* vấn đáp */
details{background:var(--card);border-radius:10px;margin:.5rem 0;box-shadow:0 0 0 1px #00000012}
summary{cursor:pointer;padding:.7rem 1rem;font-weight:600;list-style:none}summary::-webkit-details-marker{display:none}
summary::before{content:"▸";color:var(--navy);margin-right:.5rem;display:inline-block;transition:transform .15s}
details[open] summary::before{transform:rotate(90deg)}
details .ans{padding:0 1rem .8rem 2.2rem}
kbd{background:#fff;border:1px solid var(--line);border-bottom-width:2px;border-radius:4px;padding:0 5px;font-family:inherit;font-size:.85em}
.kichban{background:var(--card);border-radius:10px;padding:.4rem 1.2rem 1rem;box-shadow:0 0 0 1px #00000012}.kichban h3{color:var(--navy);margin:1.3rem 0 .4rem}.kichban hr{border:0;border-top:1px solid var(--line)}
.star{color:#d48b00}
.qtools{display:flex;gap:.6rem;flex-wrap:wrap;align-items:center;margin:.8rem 0}
.qtools button{font:inherit;padding:.35rem .9rem;border-radius:8px;border:1px solid var(--navy);background:#fff;color:var(--navy);cursor:pointer}
.qtools button.on{background:var(--navy);color:#fff}
body.onlystar details:not(.st){display:none}
@media print{.top,.toc,footer,.pdfbar{display:none}.doc{display:block}article{box-shadow:none}}
'''
os.makedirs(D+'/assets',exist_ok=True); open(D+'/assets/style.css','w').write(STYLE)

LIGHTBOX='''<div class="lb" id="lb" onclick="this.style.display='none'"><img alt=""></div>
<script>document.querySelectorAll('img.zoomable, article figure img').forEach(im=>{im.classList.add('zoomable');im.addEventListener('click',()=>{const lb=document.getElementById('lb');lb.querySelector('img').src=im.src;lb.style.display='flex';});});
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.getElementById('lb').style.display='none';});</script>'''

with open(REPO+'/tools/mo-phong.html', encoding='utf-8') as lab:
    page('mo-phong.html', 'Mô phỏng', lab.read(), extra='<link rel="stylesheet" href="assets/lab.css">')

# ================= BÁO CÁO =================
TOCJS='''<script>
const links=[...document.querySelectorAll('.toc a')];const secs=links.map(a=>document.getElementById(decodeURIComponent(a.hash.slice(1))));
const ob=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.remove('act'));const k=secs.indexOf(e.target);if(k>=0)links[k].classList.add('act');}})},{rootMargin:'-70px 0px -75% 0px'});
secs.forEach(s=>s&&ob.observe(s));
</script>'''
shutil.copy(REPO+'/bao-cao/main.pdf',D+'/bao-cao.pdf')
h,toc,_=bao_cao.build()
h=h.replace('href="#sec:phuluc">A.2</a>', 'href="#a.2.-phân-kỳ-trên-lưới-đều-với-hàm-runge">A.2</a>')
toc_html='<div class="t">Mục lục</div>'+''.join(f'<a href="#{i}" class="l{l}">{html.escape(t)}</a>' for i,l,t in toc)
body=f'''<div class="pdfbar"><a class="btn" href="bao-cao.pdf">Xem bản PDF gốc</a><a class="btn" href="{GH}/blob/main/bao-cao/main.tex">Mã nguồn LaTeX</a><a class="btn" href="thi-nghiem.html">Kết quả thí nghiệm →</a></div>
<div class="doc"><aside class="toc" id="toc">{toc_html}</aside>
<article>
<div style="text-align:center;margin-bottom:1.2rem"><h1 style="border:0;margin:0;font-size:1.7rem">Nội suy hàm số: sai số, tốc độ hội tụ và ứng dụng</h1>
<p class="mut" style="margin:.3rem 0">Báo cáo bài tập lớn IT4110 · Mục 5.5 <em>Function Interpolation</em> (M. H. Holmes) · GVHD: TS. Tạ Duy Hoàng · Nhóm 20</p>
<p style="font-size:.93rem">Đỗ Quang Vinh (202516941) · Nguyễn Thanh Tùng (202516937) · Trần Minh Phú (202526876) · Nguyễn Trần Nam Trung (202516925)</p></div>
{h}
</article></div>
{LIGHTBOX}'''+TOCJS
# bọc bảng cho cuộn ngang trên điện thoại
body=re.sub(r'(<table[\s\S]*?</table>)',r'<div class="tw">\1</div>',body)
for src in ['dist/katex.min.js','LICENSE']:
    shutil.copy(REPO+'/tools/node_modules/katex/'+src,D+'/assets/katex/')
body += open(REPO+'/tools/notes.html', encoding='utf8').read()
page('bao-cao.html','Báo cáo',body,katex=True,wide=True,
     extra='<link rel="stylesheet" href="assets/notes.css">')

# ================= SLIDE =================
TIT=['Bìa: tên đề tài, GVHD, thành viên','I. Bài toán: bảng tra và nội suy','II.1 Định lý sai số','II.2 Hiện tượng Runge','II.2b Đồ thị q(x): cách đều và Chebyshev','II.3a Nút Chebyshev: đặt nút ở đâu','II.3b Chebyshev tối ưu đại lượng nào?','II.4 Thuật toán barycentric','III.1 Bậc hội tụ','III.2 Khí quyển chuẩn 1976','III.3 Độ phức tạp, thời gian chạy','Kết luận','Cảm ơn, nhận câu hỏi','Mục lục các trang dự phòng','Dự phòng 1: chứng minh ĐL 5.2','Dự phòng 2a: Chebyshev, ta được chọn gì','Dự phòng 2b: ví dụ 2 nút, vì sao không nhỏ hơn 1/2','Dự phòng 2c: ví dụ 3 nút','Dự phòng 2d: đa thức T_k','Dự phòng 2e: công thức nút và trung điểm các cung','Dự phòng 2f: nút = nghiệm T_{n+1}','Dự phòng 2g: chứng minh tối ưu','Dự phòng 2h: đoạn [a,b], cận sai số','Dự phòng 2i: bảng số hàm Runge','Dự phòng 2j: thầy hỏi vặn (1/2)','Dự phòng 2k: thầy hỏi vặn (2/2)','Dự phòng 3: Chebyshev vs spline, |x|','Dự phòng 4: dữ liệu, môi trường']
SEC=['','#sec:bai-toan','#sec:runge','#sec:runge','#sec:runge','#sec:cheb','#sec:cheb','#sec:bary','#sec:tol','#sec:atm','#sec:t8','#sec:conclusion','','van-dap.html#kich-ban','#sec:runge','#sec:phuluc','#sec:phuluc','#sec:phuluc','#sec:phuluc','#sec:phuluc','#sec:phuluc','#sec:phuluc','#sec:cheb','#sec:phuluc','van-dap.html#kich-ban','van-dap.html#kich-ban','#sec:sosanh','#sec:atm-app']
thumbs=''.join(f'<button data-k="{k}" class="{"bk" if k>=14 else ""}" title="{html.escape(TIT[k-1])}"><img loading="lazy" src="slide/s-{k:02d}.webp" alt="Trang {k}"><i>{k}</i></button>' for k in range(1,NSL+1))
import json
body=f'''<h1>Slide thuyết trình</h1>
<p>12 trang chính (khoảng 8 phút rưỡi) và 15 trang dự phòng (từ trang 14) để trả lời câu hỏi; trang 14 là mục lục dự phòng, 11 trang giải thích chi tiết nút Chebyshev có <a href="van-dap.html#kich-ban">kịch bản nói sẵn</a>. Mỗi trang có liên kết sang đúng mục trong báo cáo.</p>
<div class="btns" style="margin:.2rem 0 1rem"><a class="btn red" id="present" href="trinh-chieu.html">▶ Trình chiếu (đủ {NSL} trang, bấm được liên kết)</a><a class="btn" href="slide.pdf" download>Tải bản PDF</a><a class="btn" href="{GH}/blob/main/slide/slide.tex">Mã nguồn Beamer</a></div>
<p class="mut" style="margin:-.4rem 0 1rem;font-size:.92rem">Trình chiếu dùng trình xem PDF.js của Mozilla, mở thẳng file PDF của slide nên giữ mọi liên kết trong slide (mục lục dự phòng, nút quay về). Trong trình xem, mở nút <b>»</b> (Công cụ) ở góc phải, chọn <b>Chế độ trình chiếu</b>, hoặc bấm <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>P</kbd> để toàn màn hình; mũi tên hoặc chuột trái để sang trang, <kbd>Esc</kbd> để thoát.</p>
<div class="viewer"><img id="sl" src="slide/s-01.webp" alt="Trang 1"></div>
<div class="ctl"><button id="prev">← Trước</button><b id="num"></b><button id="next">Sau →</button></div>
<p style="text-align:center;margin:-.3rem 0 1rem" id="cap"></p>
<div class="thumbs">{thumbs}</div>
<script>
const N={NSL},T={json.dumps(TIT,ensure_ascii=False)},S={json.dumps(SEC,ensure_ascii=False)};let i=Math.min(N,Math.max(1,parseInt(location.hash.slice(1))||1));
const im=document.getElementById('sl'),num=document.getElementById('num'),cap=document.getElementById('cap'),bs=[...document.querySelectorAll('.thumbs button')];
function go(k){{i=Math.min(N,Math.max(1,k));im.src='slide/s-'+String(i).padStart(2,'0')+'.webp';num.textContent=i+' / '+N;
 cap.innerHTML='<b>'+T[i-1]+'</b>'+(S[i-1]?(S[i-1].startsWith('#')?' · <a href="bao-cao.html'+S[i-1]+'">Đọc phần này trong báo cáo →</a>':' · <a href="'+S[i-1]+'">Xem kịch bản nói →</a>'):'');
 bs.forEach((b,j)=>b.classList.toggle('on',j===i-1));document.getElementById('present').href='trinh-chieu.html#'+i;history.replaceState(null,'','#'+i);}}
document.getElementById('prev').onclick=()=>go(i-1);document.getElementById('next').onclick=()=>go(i+1);
bs.forEach(b=>b.onclick=()=>{{go(+b.dataset.k);window.scrollTo({{top:0,behavior:'smooth'}});}});
im.onclick=()=>location.href='trinh-chieu.html#'+i;
document.addEventListener('keydown',e=>{{if(e.key==='ArrowLeft')go(i-1);if(e.key==='ArrowRight')go(i+1);}});
go(i);
</script>'''
page('slide.html','Slide',body,wide=True)

# ================= TRÌNH CHIẾU =================
# Dùng trình xem PDF.js (Mozilla, Apache-2.0, vendored ở docs/pdfjs) mở thẳng slide.pdf: đủ trang, giữ liên kết nội bộ.
shutil.copy(REPO+'/slide/slide.pdf',D+'/slide.pdf')
VIEW='pdfjs/web/viewer.html?file=../../slide.pdf'
open(D+'/trinh-chieu.html','w').write(f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><title>Trình chiếu – Nội suy hàm số – Nhóm 20</title>
<script>var n=parseInt(location.hash.slice(1))||1;location.replace('{VIEW}#page='+n+'&zoom=page-fit&pagemode=none');</script>
</head><body><p>Đang mở trình xem slide… Nếu không tự mở, bấm <a href="{VIEW}#page=1&zoom=page-fit&pagemode=none">vào đây</a>.</p></body></html>''')

# ================= THÍ NGHIỆM =================
def rcsv(n): return list(csv.reader(open(f'{REPO}/code/bang/{n}.csv',encoding='utf8')))
def fmt(x):
    try: v=float(x)
    except: return html.escape(x)
    if v==int(v) and abs(v)<1e6 and 'e' not in x: return str(int(v))
    if 1e-2<=abs(v)<1e4: return (f'{v:.4g}').replace('.',',')
    m,e=f'{v:.2e}'.split('e'); return f'{m.replace(".",",")}·10<sup>{int(e)}</sup>'
def tbl(rows,hdr,cap=''):
    t='<div class="tw"><table><thead><tr>'+''.join(f'<th>{c}</th>' for c in hdr)+'</tr></thead><tbody>'
    for r in rows[1:]: t+='<tr>'+''.join(f'<td>{fmt(c) if c else "—"}</td>' for c in r)+'</tr>'
    return t+'</tbody>'+(f'<caption>{cap}</caption>' if cap else '')+'</table></div>'
def fig(f,c): return f'<figure><img class="zoomable" loading="lazy" src="hinh/{f}" alt="{html.escape(c)}"><figcaption>{c}</figcaption></figure>'
def L(fn,txt): return f'<a href="ma-nguon.html#{fn}">{txt}</a>'
E=[]
E.append(('T1','Ví dụ mở đầu: cos(2πx) với 6 điểm', 'So sánh ba cách nội suy từng khúc trên cùng 6 điểm (Hình 5.14–5.15 trong sách). Spline kẹp sai ít hơn tuyến tính khoảng 20 lần.',
  fig('T1_cos_6_diem.png','Ba cách nội suy cos(2πx) qua 6 điểm.')+tbl(rcsv('T1'),['Phương pháp','Sai số lớn nhất','E (tích phân)','Chặn lý thuyết']),'#cùng-sáu-nút-khác-điều-kiện-biên-t1','t1'))
E.append(('T2','Bậc hội tụ trên đồ thị log–log','Bậc p là độ dốc khi hồi quy log sai số theo log h với h = 1/(N − 1). Hình vẽ dùng trục ngang N nên đường đi xuống khi sai số giảm. Đo được 1,97 / 2,03 / 4,03 cho tuyến tính / spline tự nhiên / spline kẹp; với cos(2πx), sai số Chebyshev giảm đến cỡ 10<sup>−15</sup>.',
  fig('T2_hoi_tu_loglog.png','Sai số lớn nhất theo số nút, f = cos(2πx) trên [0, 1].'),'#tăng-số-nút-t2','t2'))
E.append(('T3','Cần bao nhiêu nút cho sai số 10⁻⁴?','Câu trả lời cho bài toán bảng tra. Với cos(2πx), cột đo ghi số nút đầu tiên đạt dung sai trên 10.001 điểm. Cột lý thuyết ghi số nút đủ trên toàn đoạn.',
  tbl(rcsv('T3'),['Phương pháp','Đo thực tế','Theo chặn lý thuyết']),'#cần-bao-nhiêu-nút-để-đạt-dung-sai-t3','t3'))
E.append(('T4','Hiện tượng Runge','f = 1/(1+25x²), 13 nút: nút cách đều sai 3,66; đổi sang nút Chebyshev (vẫn 13 nút) chỉ còn 0,069.',
  fig('T4_runge.png','Đa thức nội suy bậc 12: nút cách đều và nút Chebyshev.'),'#sec:positions','t4'))
E.append(('T5','Chebyshev so với spline','Đo bằng sai số tích phân E. Chebyshev duy trì lợi thế từ 69 nút với Runge và 385 nút với tanh trong các cỡ đã đo.',
  '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:.8rem">'+fig('T5_Runge.png','Hàm Runge.')+fig('T5_tanh.png','Hàm tanh(100x − 30).')+'</div>','#sec:sosanh','t5'))
E.append(('T6','Khi giả thiết bị vi phạm: |x|','Với |x| và N chẵn, ba phương pháp có bậc đo gần 1. Nếu N lẻ trên lưới đều, 0 là nút và nội suy tuyến tính khớp đúng |x|.',
  fig('T6_abs.png','Nội suy |x|.'),'#độ-trơn-và-ảnh-hưởng-của-điều-kiện-biên','t6'))
E.append(('T7','Sai số theo vị trí: spline tự nhiên và kẹp','21 nút, cos(2πx): ở giữa đoạn hai spline sai như nhau (2,6·10⁻⁵), sát hai đầu spline tự nhiên sai 4,9·10⁻³, gấp khoảng 191 lần, vì đạo hàm cấp hai của cos(2πx) khác 0 ở hai đầu.',
  fig('T7_spline_vi_tri.png','Sai số theo x.'),'#độ-trơn-và-ảnh-hưởng-của-điều-kiện-biên','t7'))
t8=rcsv('T8'); t8s=[t8[0]]+[r for r in t8[1:] if r[0] in ('10','39','100','251','399','1003','2522','4000')]
E.append(('T8','Thời gian chạy: kiểm chứng độ phức tạp','Dựng hàm nội suy rồi tính tại m = 1000 điểm, mỗi cấu hình chạy 3 lần lấy thời gian nhỏ nhất (giây). Với 100 nút, tỷ số thời gian Lagrange trực tiếp so với barycentric Chebyshev là 56,7 trên máy ảo và 57,3 trên Dragon. Bảng dưới dùng số đo máy ảo.',
  fig('T8_thoi_gian.png','Thời gian theo số nút (log–log).')+tbl(t8s,['n','Lagrange trực tiếp','Barycentric O(n²)','Bary. Chebyshev O(n)','Spline (SciPy)','Tuyến tính (NumPy)'],'Ô trống: bỏ qua vì quá chậm.'),'#sec:t8','t8'))
E.append(('T9','Thừa số q<sub>n+1</sub>(x): vì sao chọn nút Chebyshev','q<sub>n+1</sub>(x) = ∏(x − x<sub>i</sub>) chỉ phụ thuộc vị trí nút. 13 nút cách đều: |q| sát biên gấp 305 lần ở giữa. Nút Chebyshev: mọi đỉnh bằng đúng 2<sup>−n</sup>, nhỏ nhất có thể (ĐL 5.9).',
  fig('T9_q_n1.png','Trái: q₁₃(x) với nút cách đều và Chebyshev. Phải: max|q| theo số nút.'),'#sec:positions','t9'))
E.append(('T10a','Mô hình chuẩn: mật độ không khí trong tầng đối lưu','0–11 km, ρ là hàm trơn: mô hình cho đúng các bậc lý thuyết dự đoán. Chebyshev chạm 10⁻¹⁵ chỉ với khoảng 12 nút.',
  fig('T10a_tang_doi_luu.png','Sai số tương đối lớn nhất của ρ theo số nút.')+tbl(rcsv('T10a'),['Phương pháp','Bậc đo được'],'Dấu gạch ngang ở hàng Chebyshev cho biết nhóm không ước lượng một bậc cố định khi sai số chạm ngưỡng làm tròn.'),'#nội-suy-trong-một-tầng-t10a','t10a'))
E.append(('T10b','Bảng tra khí quyển 0–80 km','Nội suy ln ρ rồi lấy hàm mũ. A dùng lưới đều, B bổ sung mép tầng. C giữ đúng tập nút của B và dựng spline riêng từng tầng. Tại bước 1 km, cả ba dùng 81 nút. Sai số tương đối lớn nhất của C nhỏ hơn B khoảng 5.114 lần.',
  fig('T10b_ABC.png','Sai số trên 80.001 điểm. A và B trùng nhau ở hai lưới mịn.')+
  tbl(rcsv('T10b_ABC'),['Bước (km)','N của A','N của B, C','A','B','C','A/B','B/C','A/C'],'Tỷ số tính trước khi làm tròn.')+
  fig('T10b_theo_do_cao.png','Sai số tương đối theo độ cao, bảng bước 1 km; nét đứt là mép tầng.')+tbl(rcsv('T10b'),['Bước (km)','Số nút','ρ tuyến tính','ρ spline','ln ρ tuyến tính','ln ρ spline','<span class="hl">ln ρ spline từng tầng</span>','T tuyến tính (K)','T spline (K)'],'Số nút ghi cho lưới đều. Spline từng tầng dùng thêm 4 nút ở bước 4 và 2 km. Sai số của ρ là tương đối, của T là tuyệt đối (K).'),'#đối-chứng-trên-toàn-dải-080-km-t10b','t10b'))
chips=''.join(f'<a href="#{e[0]}">{e[0]}</a>' for e in E)
cards=''.join(f'''<section class="card exp" id="{e[0]}"><h2><span class="tag">{e[0]}</span>{e[1]}</h2><p>{e[2]}</p>{e[3]}
<div class="links"><a href="bao-cao.html{e[4]}">Phân tích trong báo cáo →</a>{L(e[5],"Mã nguồn của thí nghiệm →")}</div></section>''' for e in E)
body=f'''<h1>Thí nghiệm và kết quả</h1>
<div class="card"><b>Môi trường:</b> máy ảo Intel Xeon 2,10 GHz (4 lõi ảo), RAM 15 GiB, Ubuntu 24.04, Python 3.13, NumPy 2.5, SciPy 1.18, Matplotlib 3.11.<br>
<b>Dữ liệu:</b> hàm thử theo sách Holmes; mô hình tham chiếu là <i>U.S. Standard Atmosphere, 1976</i> (NOAA-S/T 76-1562, NASA-TM-X-74335), nhóm cài lại mô hình (<a href="ma-nguon.html#khi_quyen">khi_quyen.py</a>) và đối chiếu với bảng gốc, lệch tối đa 3·10⁻⁶.<br>
<b>Chạy lại:</b> <code>cd code && pip install -r requirements.txt && python thi_nghiem.py --output lan-do-01</code></div>
<div class="chips">{chips}</div>{cards}{LIGHTBOX}'''
page('thi-nghiem.html','Thí nghiệm',body)

# ================= MÃ NGUỒN =================
FILES=[('loi','loi.py','Phần lõi: nút Chebyshev, Lagrange trực tiếp, thuật toán barycentric (nhóm tự cài).'),
       ('khi_quyen','khi_quyen.py','Mô hình khí quyển chuẩn 1976: nhiệt độ, áp suất, mật độ theo độ cao.'),
       ('thi_nghiem','thi_nghiem.py','Các thí nghiệm T0–T10, sinh hình và bảng số liệu.')]
fm=HtmlFormatter(linenos='inline',lineanchors='L',anchorlinenos=False,cssclass='hlc',nobackground=True)
open(D+'/assets/style.css','a').write(fm.get_style_defs('.hlc')+'\n.hlc .linenos{color:#9aa3ad;padding-right:.9rem;user-select:none}\n')
parts=[]; idx=''
for key,fn,desc in FILES:
    src=open(f'{REPO}/code/{fn}',encoding='utf8').read()
    lines=src.split('\n')
    fm2=HtmlFormatter(linenos='inline',lineanchors=key,cssclass='hlc',nobackground=True)
    code=highlight(src,PythonLexer(),fm2)
    defs=[(n+1,m.group(1)) for n,l in enumerate(lines) for m in [re.match(r'def (\w+)',l)] if m]
    # neo theo tên hàm: <span id="tên"> trước dòng
    for ln,name in defs:
        code=re.sub(fr'<(?:a|span) id="{key}-{ln}"',lambda m:f'<span id="{name}"></span>'+m[0],code,count=1)
    fl=' '.join(f'<a href="#{n}"><code>{n}()</code></a>' for _,n in defs if not n.startswith('_'))
    parts.append(f'<section class="card" id="{key}"><h2>{fn}</h2><p>{desc} <a href="{GH}/blob/main/code/{fn}">Xem trên GitHub ↗</a></p><p style="font-size:.9rem">Hàm: {fl}</p><div class="code">{code}</div></section>')
    idx+=f'<a href="#{key}">{fn}</a>'
body=f'''<h1>Mã nguồn</h1><p>Mã Python của nhóm, tô màu cú pháp, có số dòng. Bấm tên hàm để nhảy tới. Nhánh chính: <a href="{GH}/tree/main/code">github.com/…/code</a>.</p>
<div class="chips">{idx}<a href="{GH}/blob/main/code/requirements.txt">requirements.txt</a></div>{"".join(parts)}'''
page('ma-nguon.html','Mã nguồn',body,wide=True)

# ================= VẤN ĐÁP =================
KB=subprocess.run(['pandoc','-f','markdown+hard_line_breaks','-t','html',f'{REPO}/van-dap/kich-ban-du-phong-chebyshev.md'],capture_output=True,text=True,check=True).stdout
KB=re.sub(r'<h1[^>]*>.*?</h1>','',KB,flags=re.S).replace('<h2','<h3').replace('</h2>','</h3>')
md=open(f'{REPO}/van-dap/cau-hoi-van-dap.md',encoding='utf8').read()
def inl(s):
    s=html.escape(s); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); s=re.sub(r'`(.+?)`',r'<code>\1</code>',s); s=re.sub(r'(?<!\w)\*(.+?)\*(?!\w)',r'<i>\1</i>',s)
    return s.replace('★','<span class="star">★</span>')
# Mục gần nhất giải thích từng câu hỏi trong báo cáo.
refs = {
    **dict.fromkeys(range(1,5), 'sec:nhaclai'), 5:'ước-lượng-bậc-hội-tụ',
    **dict.fromkeys(range(6,12), 'sec:runge'), 12:'a.2.-phân-kỳ-trên-lưới-đều-với-hàm-runge',
    13:'chặn-sai-số-và-tốc-độ-hội-tụ', 14:'sec:runge',
    **dict.fromkeys(range(15,20), 'sec:spline-error'), 18:'sec:phuluc-b',
    **dict.fromkeys(range(20,24), 'sec:cheb'), 24:'sec:sosanh', 25:'tăng-số-nút-t2',
    **dict.fromkeys(range(26,32), 'sec:bary'), 32:'sec:spline-error', 33:'sec:t8',
    **dict.fromkeys(range(34,40), 'sec:atm'), 40:'sec:choice', 41:'sec:tol',
    42:'giới-hạn-của-nghiên-cứu-và-hướng-phát-triển',
    43:'tách-ảnh-hưởng-của-số-nút-và-cách-ghép-spline',
    44:'vì-sao-mật-độ-liên-tục-nhưng-độ-dốc-thay-đổi-tại-mép-tầng',
    45:'sec:spline-error', 46:'sec:phuluc',
    47:'chứng-minh-công-thức-trọng-số-chebyshev', 48:'cần-bao-nhiêu-nút-để-đạt-dung-sai-t3'
}
out=''; nq=0; ns=0
blocks=re.split(r'\n(?=## )',md)
intro=blocks[0].split('\n',2)[2] if len(blocks[0].split('\n',2))>2 else ''
intro=intro.replace('---','').strip()
for b in blocks[1:]:
    title,rest=b.split('\n',1); out+=f'<h2>{inl(title[3:])}</h2>'
    for q in re.findall(r'\*\*(\d+\..*?)\*\*\n(.*?)(?=\n\n\*\*\d+\.|\Z)',rest,re.S):
        nq+=1; st='★' in q[0]; ns+=st
        ans='<br>'.join(inl(x) for x in q[1].strip().split('\n'))
        out+=f'<details class="{"st" if st else ""}"><summary>{inl(q[0])}</summary><div class="ans">{ans}<br><a href="bao-cao.html#{refs[int(q[0].split(".")[0])]}">Đọc phần liên quan trong báo cáo →</a></div></details>'
body=f'''<h1>Bộ câu hỏi vấn đáp</h1><p>{inl(intro)}</p>
<div class="qtools"><button id="all">Mở tất cả</button><button id="none">Đóng tất cả</button><button id="star">Chỉ câu <span class="star">★</span> ({ns})</button><span class="mut">{nq} câu</span></div>
{out}
<h2 id="kich-ban">Kịch bản nói: nút Chebyshev (trang II.3a, II.3b và dự phòng)</h2>
<div class="kichban">{KB}</div>
<script>
const ds=[...document.querySelectorAll('details')];
document.getElementById('all').onclick=()=>ds.forEach(d=>d.open=true);
document.getElementById('none').onclick=()=>ds.forEach(d=>d.open=false);
document.getElementById('star').onclick=e=>{{document.body.classList.toggle('onlystar');e.currentTarget.classList.toggle('on');}};
</script>'''
page('van-dap.html','Vấn đáp',body)

# ================= TRANG CHỦ =================
body=f'''<section class="hero">
<p>Đại học Bách khoa Hà Nội · Trường CNTT&amp;TT · Tính toán khoa học (IT4110)</p>
<h1>Nội suy hàm số: sai số, tốc độ hội tụ và ứng dụng</h1>
<p>Mục 5.5 <em>Function Interpolation</em>, sách của M. H. Holmes · GVHD: TS. Tạ Duy Hoàng · Nhóm 20</p>
<div class="btns"><a class="btn red" href="trinh-chieu.html">▶ Trình chiếu</a><a class="btn" href="bao-cao.html">Đọc báo cáo</a><a class="btn" href="slide.html">Xem slide</a></div>
</section>
<div class="card"><h2 style="margin-top:0">Câu hỏi của đề tài</h2>
<p>Chỉ biết giá trị của hàm tại một số <b>nút</b>; dựng hàm dễ tính đi qua đúng các điểm đó rồi dùng nó ở giữa các nút. Sai số lớn cỡ nào? Tăng số nút thì sai số giảm nhanh cỡ nào? Nên chọn phương pháp nào và đặt nút ở đâu?</p>
<p>Ngoài phần đã học (Lagrange, spline), nhóm trình bày: <a href="bao-cao.html#sec:runge">định lý sai số và chứng minh</a>, <a href="bao-cao.html#sec:runge">hiện tượng Runge</a>, <a href="bao-cao.html#sec:cheb">nút Chebyshev</a>, <a href="bao-cao.html#sec:bary">thuật toán barycentric</a>, và kiểm chứng trên <a href="thi-nghiem.html#T10b">dữ liệu khí quyển chuẩn 1976</a>.</p></div>
<div class="tiles">
<a class="tile" href="bao-cao.html"><b>Báo cáo</b><span>Đầy đủ 4 phần, công thức, chứng minh, bảng, hình; có mục lục.</span></a>
<a class="tile" href="slide.html"><b>Slide</b><span>28 trang (12 chính, 1 cảm ơn, 1 mục lục và 14 dự phòng), mỗi trang dẫn tới mục báo cáo.</span></a>
<a class="tile" href="trinh-chieu.html"><b>Trình chiếu</b><span>Mở slide PDF trong trình xem PDF.js, đủ mọi trang và liên kết, có chế độ toàn màn hình.</span></a>
<a class="tile" href="thi-nghiem.html"><b>Thí nghiệm</b><span>11 thí nghiệm T1–T10: hình, bảng số liệu, phân tích.</span></a>
<a class="tile" href="mo-phong.html"><b>Mô phỏng tương tác</b><span>Thay số nút, so sánh các đường nội suy và xem đối chứng khí quyển.</span></a>
<a class="tile" href="ma-nguon.html"><b>Mã nguồn</b><span>Python tô màu, có số dòng, nhảy theo tên hàm.</span></a>
<a class="tile" href="{GH}/blob/main/tai-lieu/noi-suy-ham.pdf"><b>Bài giảng nền tảng</b><span>14 trang PDF: đi từ nghiệm đa thức, Rolle tới Runge, spline, Chebyshev.</span></a>
<a class="tile" href="van-dap.html"><b>Vấn đáp</b><span>{nq} câu hỏi ôn tập kèm trả lời ngắn.</span></a>
</div>
<div class="card"><h2 style="margin-top:0">Kết quả chính</h2><ul>
<li>Cận sai số đa thức nội suy = <b>(phần do hàm)</b> × <b>(phần do vị trí nút)</b>. Từ đó giải thích Runge, nội suy từng khúc và nút Chebyshev. <a href="bao-cao.html#sec:runge">Chi tiết</a></li>
<li>Bậc hội tụ đo được khớp lý thuyết: 1,97 / 2,03 / 4,03 (lý thuyết 2 / 2 / 4). <a href="thi-nghiem.html#T2">T2</a></li>
<li>Barycentric: O(n) mỗi điểm thay cho O(n²), nhanh hơn 56,7 lần trên máy ảo và 57,3 lần trên Dragon với 100 nút và 1.000 điểm. <a href="thi-nghiem.html#T8">T8</a></li>
<li>Với cùng 81 nút, chia spline của ln ρ theo tầng giảm sai số tương đối lớn nhất khoảng <span class="hl">5.114 lần</span>. <a href="thi-nghiem.html#T10b">T10b</a></li></ul></div>
<div class="card"><h2 style="margin-top:0">Thành viên</h2><div class="tw"><table style="margin:0">
<thead><tr><th>Họ và tên</th><th>MSSV</th></tr></thead><tbody>
<tr><td>Đỗ Quang Vinh</td><td>202516941</td></tr><tr><td>Nguyễn Thanh Tùng</td><td>202516937</td></tr>
<tr><td>Trần Minh Phú</td><td>202526876</td></tr><tr><td>Nguyễn Trần Nam Trung</td><td>202516925</td></tr></tbody></table></div></div>'''
page('index.html','Trang chủ',body)
print('ok', nq, ns)
