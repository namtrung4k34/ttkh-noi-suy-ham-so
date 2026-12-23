# Nội suy hàm số: sai số, tốc độ hội tụ và ứng dụng

Bài tập lớn học phần **Tính toán khoa học (IT4110)**, Trường Công nghệ Thông tin và Truyền thông, Đại học Bách khoa Hà Nội.
Chủ đề: mục 5.5 *Function Interpolation* trong sách M. H. Holmes, *Introduction to Scientific Computing and Data Analysis* (Springer, 2016).

**Giảng viên hướng dẫn:** TS. Tạ Duy Hoàng · **Nhóm 20**

| Họ và tên | MSSV |
|---|---|
| Đỗ Quang Vinh | 202516941 |
| Nguyễn Thanh Tùng | 202516937 |
| Trần Minh Phú | 202526876 |
| Nguyễn Trần Nam Trung | 202516925 |

**Trang web:** https://vylkdajia.github.io/ttkh-noi-suy-ham-so/ (báo cáo HTML, slide, trình chiếu, thí nghiệm, mã nguồn, vấn đáp; không cần tải file)

[Mô phỏng nội suy](https://vylkdajia.github.io/ttkh-noi-suy-ham-so/mo-phong.html) cho phép thay đổi số nút, so sánh sai số và xem lại đối chứng khí quyển T10b.

Trong báo cáo, slide và vấn đáp, n là bậc tối đa của đa thức, số nút là n + 1, và z là biến trên đoạn [−1, 1]. Riêng trong các hàm Python, tham số n đếm số nút.

[Sổ ghi chú](notes/README.md) hỗ trợ đánh dấu trên báo cáo HTML, lưu riêng và cấu hình thảo luận nhóm. Báo cáo hiện tại (23/12) trình bày thực nghiệm ngắn gọn, số liệu đầy đủ nằm trong `code/bang/`; [bản đọc 19/12](https://vylkdajia.github.io/ttkh-noi-suy-ham-so/bao-cao-2026-12-19.html) giữ các đoạn cũ để xem lại ghi chú trước khi sửa.

## Nội dung

- [`bao-cao/main.pdf`](bao-cao/main.pdf): báo cáo (LaTeX: `bao-cao/main.tex`)
- [`slide/slide.pdf`](slide/slide.pdf): slide thuyết trình Beamer (LaTeX: `slide/slide.tex`)
- `code/`: mã nguồn thí nghiệm
  - `loi.py`: nút Chebyshev, Lagrange trực tiếp, **thuật toán barycentric** (nhóm tự cài)
  - `khi_quyen.py`: mô hình khí quyển chuẩn Hoa Kỳ 1976 (U.S. Standard Atmosphere, NOAA-S/T 76-1562), đối chiếu với bảng gốc
  - `minh_hoa_bao_cao.py`: sinh ba hình minh họa chứng minh và chia miền (không chạy lại benchmark)
  - `minh_hoa_bo_sung.py`: sinh mười hình minh họa của báo cáo: hàm cơ sở Lagrange, Runge, định lý cực tiểu, trọng số Chebyshev, chi phí, độ uốn, ba cách nối, ảnh hưởng biên, mép tầng và Phụ lục A.2
  - `thi_nghiem.py`: các thí nghiệm T0–T10 (gồm T9: đồ thị q_{n+1}(x)), sinh hình vào `code/hinh/` và bảng số liệu vào `code/bang/`
- `docs/`: trang web GitHub Pages; `tools/`: công cụ sinh trang web; `docs/pdfjs/`: trình xem PDF.js của Mozilla (Apache-2.0, không sửa) dùng để trình chiếu `docs/slide.pdf`
- [`tai-lieu/noi-suy-ham.pdf`](tai-lieu/noi-suy-ham.pdf): bài giảng nền tảng 14 trang (đọc trước báo cáo nếu chưa nắm Rolle, Runge, Chebyshev)
- `van-dap/cau-hoi-van-dap.md`: 48 câu hỏi ôn vấn đáp của nhóm
- `van-dap/kich-ban-du-phong-chebyshev.md`: lời nói sẵn cho hai trang chính II.3a, II.3b và cách đáp cho 11 trang dự phòng về nút Chebyshev (slide từ trang 14)

## Chạy lại thí nghiệm

```bash
cd code
pip install -r requirements.txt
python -m unittest discover -s .
python thi_nghiem.py --output lan-do-01
```

Môi trường đã dùng: Python 3.13, NumPy 2.5, SciPy 1.18, Matplotlib 3.11, máy ảo Intel Xeon 2,10 GHz (4 lõi ảo), RAM 15 GiB. Thời gian chạy (T8) phụ thuộc máy.

## Biên dịch LaTeX

Cần XeLaTeX (TeX Live) với các gói `tcolorbox`, `appendix`, `tocbibind` và font Latin Modern:

```bash
cd bao-cao && xelatex main.tex && xelatex main.tex
cd ../slide && xelatex slide.tex && xelatex slide.tex
```

## Kết quả chính

- Bậc hội tụ đo được khớp lý thuyết: tuyến tính 1,97 (lý thuyết 2), spline tự nhiên 2,03 (2), spline kẹp 4,03 (4); với cos(2πx), sai số nội suy Chebyshev giảm đến cỡ 10⁻¹⁵. Với |x| và số nút chẵn, bậc quan sát chỉ khoảng 0,98.
- Barycentric giảm chi phí tính đa thức nội suy từ O(n²) xuống O(n) mỗi điểm (đo: nhanh hơn 56,7 lần trên máy ảo và 57,3 lần trên Dragon với 100 nút và 1.000 điểm).
- Dữ liệu khí quyển chuẩn có chỗ gãy tại mép các tầng: với cùng 81 nút, tách spline của ln ρ theo tầng giảm sai số tương đối lớn nhất của mật độ khoảng 5.114 lần so với spline toàn miền. Xem [bảng đối chứng](code/bang/T10b_ABC.csv).
