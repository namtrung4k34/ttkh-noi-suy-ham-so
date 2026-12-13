"""Chuyển bao-cao/main.tex -> mảnh HTML cho trang bao-cao.html (pandoc + hậu xử lý)."""
import re, subprocess, html, os
SRC=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/bao-cao/main.tex'

def build():
    t=open(SRC,encoding='utf8').read()
    body=t[t.index('\\begin{document}')+len('\\begin{document}'):t.index('\\end{document}')]
    pre=t[:t.index('\\begin{document}')]
    body=re.sub(r'\\begin\{titlepage\}.*?\\end\{titlepage\}','',body,flags=re.S)
    body=body.replace('\\tableofcontents','').replace('\\newpage','')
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
    open('/tmp/_bc.tex','w').write(doc)
    h=subprocess.run(['pandoc','/tmp/_bc.tex','-f','latex','-t','html5','--katex','--section-divs','--number-sections'],capture_output=True,text=True,check=True).stdout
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
        if p.startswith('<table'):
            tab+=1; res+=p+f'\x00TAB{tab}\x00'; continue
        res+=p
    h=res
    h=re.sub(r'\x00THM([\d.]+)\x00(\s*<p>)<strong>(Định nghĩa|Định lý|Hệ quả|Ví dụ) \d+</strong>',r'\2<strong>\3 \1</strong>',h)
    h=re.sub(r'\x00FIG(\d+)\x00([\s\S]*?)<figcaption>',r'\2<figcaption><b>Hình \1.</b> ',h)
    h=re.sub(r'\x00TAB(\d+)\x00([\s\S]*?)<caption>',r'\2<caption><b>Bảng \1.</b> ',h)
    h=re.sub(r'\x00(THM|FIG|TAB)[\d.]+\x00','',h)
    # nhãn bảng: pandoc gắn \label vào caption -> tìm theo thứ tự
    for lab_,n in re.findall(r'<caption><b>Bảng (\d+)\.</b>[\s\S]*?</caption>',h) and []: pass
    tabs=re.findall(r'\\caption\{.*?\}\\label\{(tab:[^}]+)\}',body,re.S)
    for k,lab_ in enumerate(re.findall(r'\\label\{(tab:[^}]+)\}',body)):
        # thứ tự bảng có nhãn trong tex
        pass
    order=[]
    for m in re.finditer(r'\\begin\{table\}.*?\\end\{table\}',body,re.S):
        l=re.search(r'\\label\{(tab:[^}]+)\}',m.group(0)); order.append(l.group(1) if l else None)
    for k,l in enumerate(order):
        if l: num[l]=str(k+1)
    def fixref(m):
        ref=m.group(2); return m.group(1)+num.get(ref,m.group(3))+'</a>'
    h=re.sub(r'(<a\s+href="#([^"]+)"[^>]*data-reference-type="ref"[^>]*>)([^<]*)</a>',fixref,h)
    h=h.replace('<em>Proof.</em>','<em>Chứng minh.</em>')
    # trích dẫn
    def cite(m):
        ks=m.group(1).split()
        return '<span class="cite">['+', '.join(f'<a href="#ref-{k}">{keys.index(k)+1}</a>' for k in ks)+']</span>'
    h=re.sub(r'<span class="citation" data-cites="([^"]+)"></span>',cite,h)
    # danh sách TLTK: thêm id
    a=h.rfind('<ol'); b=h.find('</ol>',a)
    seg=h[a:b]; c=iter(keys)
    seg=re.sub(r'<li>',lambda m:f'<li id="ref-{next(c)}">',seg); seg=seg.replace('<ol','<ol class="refs"',1)
    h=h[:a]+seg+h[b:]
    h=re.sub(r'<img src="([^"/]+\.png)"',r'<img loading="lazy" src="hinh/\1"',h)
    h=h.replace(' alt="image"',' alt=""')
    # mục lục
    toc=[]
    for m in re.finditer(r'<(h[12]) data-number="([\d.]+)"><span class="header-section-number">[\d.]+</span> (.*?)</\1>',h):
        pass
    for m in re.finditer(r'<section id="([^"]+)" class="level([12])[^"]*"[^>]*>\s*<h[12][^>]*>(.*?)</h[12]>',h,re.S):
        txt=re.sub(r'<[^>]+>',' ',m.group(3)); txt=re.sub(r'\s+',' ',txt).strip()
        toc.append((m.group(1),int(m.group(2)),txt))
    return h,toc,len(eqn)

if __name__=='__main__':
    h,toc,_=build(); open('/tmp/_bc.html','w').write(h); print(toc)
