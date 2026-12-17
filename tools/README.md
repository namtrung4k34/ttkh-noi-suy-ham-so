# Công cụ dựng trang web (docs/)

Sinh lại trang web GitHub Pages từ báo cáo LaTeX, ảnh slide, mã nguồn và bộ câu hỏi.

Cần: `pandoc` (≥ 3), Python 3 + `pygments`, Node.js, `poppler-utils` (pdftoppm), Pillow.

```bash
cd tools
npm install katex@0.16          # một lần
# ảnh slide 2560px (chạy khi slide.pdf đổi):
pdftoppm -scale-to-x 2560 -scale-to-y -1 -png ../slide/slide.pdf /tmp/s && \
  python3 -c "from PIL import Image;import glob;[Image.open(f).save('../docs/slide/'+f.split('/')[-1][:-4]+'.webp',quality=92,method=6) for f in glob.glob('/tmp/s-*.png')]"
python3 mo_phong.py             # cần các gói trong code/requirements.txt, cập nhật dữ liệu mô phỏng
python3 site.py                 # sinh docs/*.html
node render.js ../docs/bao-cao.html   # dựng sẵn công thức bằng KaTeX
```
`docs/trinh-chieu.html` viết tay, không do `site.py` sinh.
