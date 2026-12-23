"""Chuyển bao-cao/main.tex -> mảnh HTML cho trang bao-cao.html (pandoc + hậu xử lý)."""
import re, subprocess, html, os
SRC=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/bao-cao/main.tex'

def danh_so_phu_luc(body):
    """pandoc không biết môi trường appendices, nên đổi về mục không số và tự ghi A, A.1, ..."""
    m=re.search(r'\\begin\{appendices\}(.*?)\\end\{appendices\}',body,re.S)
    if not m: return body
    so={}; ra=[]; t=re.sub(r'\\addtocontents\{toc\}\{.*\}\n','',m[1]); chuong=muc=cuoi=0
    for d in re.finditer(r'\\(section|subsection)\{',t):
        i=d.end(); sau=1
        while sau: sau+={'{':1,'}':-1}.get(t[i],0); i+=1       # ngoặc đóng khớp với tên mục
        if d[1]=='section': chuong+=1; muc=0; n=chr(64+chuong); ten='Phụ lục '+n
        else: muc+=1; n=ten=f'{chr(64+chuong)}.{muc}'
        nhan=re.match(r'\\label\{([^}]+)\}',t[i:])
        if nhan: so[nhan[1]]=n
        ra.append(t[cuoi:d.start()]+f'\\{d[1]}*{{{ten}. {t[d.end():i-1]}}}'); cuoi=i
    body=body[:m.start()]+''.join(ra)+t[cuoi:]+body[m.end():]
    return re.sub(r'\\ref\{([^}]+)\}',lambda r:f'\\hyperref[{r[1]}]{{{so[r[1]]}}}' if r[1] in so else r[0],body)

def build():
    t=open(SRC,encoding='utf8').read()
    body=t[t.index('\\begin{document}')+len('\\begin{document}'):t.index('\\end{document}')]
    pre=t[:t.index('\\begin{document}')]
    body=re.sub(r'\\begin\{titlepage\}.*?\\end\{titlepage\}','',body,flags=re.S)
    body=body.replace('\\tableofcontents','').replace('\\newpage','')
    body=danh_so_phu_luc(body)
    # khung thuật toán: in tên và số, kèm neo để nhắc tới
    alg={}
    def thuat_toan(m):
        n=len(alg)+1; alg[m[1] or f'alg:{n}']=n
        return '\\begin{thuattoan}\\hypertarget{%s}{\\textbf{Thuật toán %d: %s}}\n\n'%(m[1] or f'alg:{n}',n,m[2])
    body=re.sub(r'\\begin\{thuattoan\}(?:\[label=([^\]]+)\])?\{([^}]*)\}',thuat_toan,body)
    body=re.sub(r'\\ref\{(alg:[^}]+)\}',lambda m:'\\hyperref[%s]{%d}'%(m[1],alg[m[1]]),body)
    body=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',lambda m:r'''\begin{itemize}
\item Có điểm gãy đã biết: chia miền và xét từng đoạn trơn.
\item Nếu được chọn nút trên đoạn trơn, thử Chebyshev kết hợp barycentric.
\item Với lưới cố định, dùng spline kẹp khi biết đạo hàm biên. Nếu chưa biết, xét spline tự nhiên hoặc not-a-knot.
\end{itemize}''',body,flags=re.S)
    body=re.sub(r', tr\.~\\pageref\{[^}]+\}', '', body)
    body=body.replace(r'\clearpage','')
    # pandoc in nguyên tham số của \cmidrule, nên thay bằng \midrule: hàng trên vẫn là đầu bảng
    body=re.sub(r'(?:\\cmidrule(?:\([a-z]+\))?\{[^}]+\})+',r'\\midrule',body)
    # pandoc bỏ mất nhãn A, B, C khi danh sách có tùy chọn
    body=re.sub(r'\\begin\{description\}\[[^\]]*\]',r'\\begin{description}',body)
    # pandoc chỉ hiểu kiểu đánh số (a), (b) khi viết gọn
    body=re.sub(r'\\begin\{enumerate\}\[[^\]]*label=\(\\alph\*\)[^\]]*\]',lambda m:r'\begin{enumerate}[(a)]',body)
    # KaTeX thiếu metric cho chữ Việt trong nhãn cột công thức; dùng ký hiệu tổng tương đương.
    body=body.replace(r'\text{Tổng}',r'\sum')
    # đánh số phương trình
    eqn={}
    def lab(m):
        k=m.group(1); eqn[k]=len(eqn)+1; return '\\tag{%d}'%eqn[k]
    body=re.sub(r'\\label\{(eq:[^}]+)\}',lab,body)
    body=re.sub(r'\\eqref\{(eq:[^}]+)\}',lambda m:'(%d)'%eqn[m.group(1)],body)
    # tài liệu tham khảo -> danh sách đánh số
    bib=re.search(r'\\begin\{thebibliography\}\{99\}\\small(.*?)\\end\{thebibliography\}',body,re.S)
    keys=re.findall(r'\\bibitem\{([^}]+)\}',bib.group(1))
    items=re.sub(r'\\bibitem\{[^}]+\}','\\\\item ',bib.group(1))
    body=body.replace(bib.group(0),'\\section*{Tài liệu tham khảo}\\label{tltk}\n\\begin{enumerate}'+items+'\\end{enumerate}')
    # giữ macro + định lý của preamble
    keep='\n'.join(l for l in pre.splitlines() if l.startswith(('\\newcommand','\\newtheorem','\\theoremstyle')))
    doc='\\documentclass{article}\n'+keep+'\n\\begin{document}\n'+body+'\n\\end{document}\n'
    h=subprocess.run(['pandoc','-f','latex','-t','html5','--katex','--section-divs','--number-sections'],input=doc,capture_output=True,text=True,check=True).stdout
    # ----- hậu xử lý -----
    num={}
    names={'dn':'Định nghĩa','dl':'Định lý','hq':'Hệ quả','vd':'Ví dụ'}
    out=[]; sec=0; cnt=0; fig=0; tab=0
    tok=re.split(r'(<h1[^>]*>|<div(?: id="[^"]*")? class="(?:dn|dl|hq|vd)">|<figure[^>]*>|<table[^>]*>|<div id="tab:[^"]*")',h)
    i=0
    res=''
    for p in tok:
        if p.startswith('<h1') and 'unnumbered' not in p:
            sec+=1; cnt=0; res+=p; continue
        m=re.match(r'<div(?: id="([^"]*)")? class="(dn|dl|hq|vd)">',p)
        if m:
            cnt+=1; n=f'{sec}.{cnt}'
            if m.group(1): num[m.group(1)]=n
            res+=p; res+=f'\x00THM{n}\x00'; continue
        if p.startswith('<figure'):
            fig+=1; idm=re.search(r'id="([^"]+)"',p)
            if idm: num[idm.group(1)]=str(fig)
            res+=p+f'\x00FIG{fig}\x00'; continue
        res+=p
    h=res
    h=re.sub(r'\x00THM([\d.]+)\x00(\s*<p>)<strong>(Định nghĩa|Định lý|Hệ quả|Ví dụ) \d+</strong>',r'\2<strong>\3 \1</strong>',h)
    h=re.sub(r'\x00FIG(\d+)\x00([\s\S]*?)<figcaption>',r'\2<figcaption><b>Hình \1.</b> ',h)
    # Chỉ đánh số bảng có chú thích, theo thứ tự in trong PDF.
    def caption(m):
        nonlocal tab
        tab += 1
        if m[2]:
            num[m[2]]=str(tab)
        return m[1]+f'<b>Bảng {tab}.</b> '
    h=re.sub(r'(<table\b(?:[^>]*?id="([^"]+)")?[^>]*>\s*<caption>)',caption,h)
    h=re.sub(r'\x00(THM|FIG)[\d.]+\x00','',h)
    def fixref(m):
        ref=m.group(2); return m.group(1)+num.get(ref,m.group(3))+'</a>'
    h=re.sub(r'(<a\s+href="#([^"]+)"[^>]*data-reference-type="ref"[^>]*>)([^<]*)</a>',fixref,h)
    h=h.replace('<em>Proof.</em>','<em>Chứng minh.</em>')
    # trích dẫn
    def cite(m):
        ks=m.group(1).split()
        return '<span class="cite">['+', '.join(f'<a href="#ref-{k}">{keys.index(k)+1}</a>' for k in ks)+']</span>'
    h=re.sub(r'<span\s+class="citation"\s+data-cites="([^"]+)"\s*></span>',cite,h)   # pandoc có thể xuống dòng giữa thẻ
    # danh sách TLTK: thêm id
    a=h.rfind('<ol'); b=h.find('</ol>',a)
    seg=h[a:b]; c=iter(keys)
    seg=re.sub(r'<li>',lambda m:f'<li id="ref-{next(c)}">',seg); seg=seg.replace('<ol','<ol class="refs"',1)
    h=h[:a]+seg+h[b:]
    h=re.sub(r'<img\s+src="([^"/]+\.png)"',r'<img loading="lazy" src="hinh/\1"',h)
    h=h.replace(' alt="image"',' alt=""')
    # mục lục
    toc=[]
    for m in re.finditer(r'<(h[12]) data-number="([\d.]+)"><span class="header-section-number">[\d.]+</span> (.*?)</\1>',h):
        pass
    for m in re.finditer(r'<section\s+id="([^"]+)"\s+class="level([12])[^"]*"[^>]*>\s*<h[12][^>]*>(.*?)</h[12]>',h,re.S):   # thẻ dài bị xuống dòng
        txt=re.sub(r'<[^>]+>',' ',m.group(3)); txt=re.sub(r'\s+',' ',txt).strip()
        toc.append((m.group(1),int(m.group(2)),txt))
    return h,toc,len(eqn)

if __name__=='__main__':
    h,toc,_=build(); open('/tmp/_bc.html','w').write(h); print(toc)
