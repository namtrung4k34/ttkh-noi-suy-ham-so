# Bộ câu hỏi vấn đáp – Nhóm 20, Nội suy hàm số (Holmes 5.5)

Cách dùng: mỗi bạn che phần trả lời, tự trả lời thành tiếng trong 30 giây, rồi mở ra so. Câu đánh dấu ★ là câu thầy dễ hỏi xoáy nhất. **Ai cũng phải trả lời được mọi câu**, không chỉ phần mình nói.

---

## A. Bài toán và khái niệm

**1. Nội suy khác hồi quy (xấp xỉ bình phương tối thiểu) ở đâu?**
Nội suy bắt buộc đi qua đúng mọi điểm: g(x_i) = y_i. Hồi quy chỉ cần gần các điểm, sai số tổng nhỏ nhất. Dữ liệu có nhiễu đo thì nên hồi quy, vì nội suy sẽ "học" luôn cả nhiễu.

**2. Vì sao chỉ hỏi sai số ở giữa các nút?**
Tại nút thì g đúng tuyệt đối theo định nghĩa. Sai số chỉ xuất hiện ở khoảng giữa.

**3. ★ Đa thức nội suy có duy nhất không? Chứng minh.**
Có. Nếu p và q cùng bậc ≤ n và cùng qua n+1 điểm thì p − q có bậc ≤ n nhưng có n+1 nghiệm, nên p − q ≡ 0.

**4. ★ Vậy Lagrange, Newton, Vandermonde, barycentric khác gì nhau?**
Cùng ra MỘT đa thức (do duy nhất). Chỉ khác chi phí tính và độ ổn định khi làm tròn số.

**5. h là gì, "bậc hội tụ p" là gì?**
h là khoảng cách giữa hai nút liền nhau. Sai số ≈ C·h^p: giảm h đi 2 lần thì sai số giảm 2^p lần (bậc 2 → 4 lần, bậc 4 → 16 lần).

## B. Định lý sai số (ĐL 5.2)

**6. ★ Phát biểu định lý sai số.**
f ∈ C^{n+1} thì f(x) − p_n(x) = f^{(n+1)}(η)/(n+1)! · q_{n+1}(x), với q_{n+1}(x) = (x − x_1)…(x − x_{n+1}).

**7. ★ Chứng minh trong 1 phút.**
Đặt c = (f(x) − p_n(x))/q_{n+1}(x), F(z) = f − p_n − c·q_{n+1}. F có n+2 nghiệm (n+1 nút cộng điểm x). Áp dụng Rolle n+1 lần thì F^{(n+1)}(η) = 0. Mà p_n^{(n+1)} = 0 và q_{n+1}^{(n+1)} = (n+1)!, nên c = f^{(n+1)}(η)/(n+1)!.

**8. Vì sao phải xét riêng trường hợp x là nút?**
Khi đó q_{n+1}(x) = 0 nên không chia được để định nghĩa c. Nhưng hai vế đều bằng 0 nên đúng hiển nhiên.

**9. Vì sao q_{n+1}^{(n+1)} = (n+1)!?**
q_{n+1} là đa thức bậc n+1 có hệ số cao nhất bằng 1: x^{n+1} + (bậc thấp hơn). Đạo hàm n+1 lần thì chỉ còn (n+1)!.

**10. ★ Ý nghĩa của hai thừa số?**
Thừa số f^{(n+1)}/(n+1)! do hàm quyết định, ta không chọn được. q_{n+1} do vị trí nút quyết định, ta chọn được. Mọi phương pháp đều là cách làm nhỏ một trong hai thừa số.

## C. Hiện tượng Runge

**11. ★ Hiện tượng Runge là gì? Số liệu?**
Với f = 1/(1+25x²) và nút cách đều, tăng số nút thì sai số lại tăng: 0,44 (5 nút), 3,66 (13 nút), 59,8 (21 nút). Sai số dồn ở hai đầu đoạn.

**12. ★ Giải thích bằng định lý sai số.**
(a) |q_{n+1}| sát biên lớn gấp khoảng 300 lần ở giữa (13 nút), vì ở đầu đoạn thì các nút ở đầu kia rất xa. (b) Đạo hàm của hàm Runge tăng như k!·5^k, nên ‖f^{(k)}‖/k! ≥ 5^k tăng theo cấp số nhân.

**13. Hàm Runge trơn mọi cấp mà vẫn không hội tụ, vậy điều kiện thật là gì?**
Trơn là chưa đủ. Cần đạo hàm cấp cao không lớn quá nhanh. Ví dụ cos(2πx) có ‖f^{(k)}‖ = (2π)^k, bị k! ở mẫu áp đảo nên vẫn hội tụ.

**14. Vì sao 5^k? (câu khó)**
Khai triển 1/(1+25x²) = Σ(−25)^m x^{2m} với |x| < 1/5. Hệ số của x^{2m} là f^{(2m)}(0)/(2m)!, có độ lớn 25^m = 5^{2m}.

## D. Nội suy từng khúc và spline

**15. ★ Vì sao nội suy tuyến tính từng khúc luôn hội tụ?**
Trên mỗi khúc chỉ là đa thức bậc 1, nên đạo hàm trong chặn luôn là f'' (không tăng bậc như Runge). Chặn sai số h²/8·‖f''‖ → 0 khi h → 0.

**16. Suy ra h²/8.**
Theo ĐL 5.2 với n = 1: |f − g| ≤ ‖f''‖/2 · max|(x − x_i)(x − x_i − h)|. Max đạt tại trung điểm, bằng h²/4. Nhân lại được h²/8.

**17. Spline tự nhiên khác spline kẹp ở đâu?**
Tự nhiên: s''(a) = s''(b) = 0. Kẹp: s'(a) = f'(a), s'(b) = f'(b). Kẹp đạt bậc 4 (5/384·h⁴‖f⁽⁴⁾‖). Tự nhiên chỉ đạt bậc 2 trên cả đoạn, nhưng bậc 4 ở bên trong.

**18. ★ Vì sao spline tự nhiên tụt xuống bậc 2?**
Điều kiện s'' = 0 ở biên nói chung là sai (cos 2πx có f''(0) = −4π² ≠ 0). Lỗi này chỉ ảnh hưởng vài khúc sát biên, nhưng sai số LỚN NHẤT nằm đúng ở đó. Thí nghiệm T7: sát biên sai số gấp khoảng 190 lần ở giữa.

**19. Nếu không biết f'(a) thì dùng gì?**
Not-a-knot (đã học): ép đạo hàm bậc 3 liên tục tại nút thứ 2 và nút áp chót. Vẫn đạt bậc 4 mà không cần biết đạo hàm.

## E. Nút Chebyshev

**20. ★ Định nghĩa đa thức Chebyshev và dạng cos.**
T_0 = 1, T_1 = x, T_{k+1} = 2x·T_k − T_{k−1}. Trên [−1, 1] thì T_k(x) = cos(k·arccos x). Chứng minh: đặt x = cos θ, công thức cộng cho cos((k+1)θ) + cos((k−1)θ) = 2cos θ·cos(kθ), tức cùng công thức truy hồi.

**21. ★ Tính chất cực tiểu (minimax) là gì, chứng minh?**
Mọi đa thức bậc k có hệ số đầu bằng 1 đều có max|P| ≥ 2^{1−k} trên [−1, 1]. Phản chứng: nếu có P nhỏ hơn thì D = 2^{1−k}T_k − P có bậc ≤ k−1 nhưng đổi dấu k lần tại các điểm cos(jπ/k), nên có k nghiệm, suy ra D ≡ 0, mâu thuẫn.

**22. ★ Vì sao nghiệm của T_{n+1} là nút tối ưu?**
q_{n+1} có hệ số đầu bằng 1, nên theo tính chất cực tiểu thì ‖q_{n+1}‖ ≥ 2^{−n}. Dấu bằng xảy ra khi q_{n+1} = 2^{−n}T_{n+1}, tức các nút là nghiệm của T_{n+1}.
Nói cho dễ hình dung: sai số bằng f^{(n+1)}(η)/(n+1)! nhân q_{n+1}(x), và chỉ q_{n+1} là ta chọn được qua vị trí nút, nên ta muốn đỉnh cao nhất của |q_{n+1}| thấp nhất. Ví dụ ba nút: cách đều −1, 0, 1 cho q = x³ − x, đỉnh 0,385; nút Chebyshev 0, ±√3/2 cho q = x³ − 0,75x = T_3/4, bốn đỉnh bằng nhau 0,25 tại −1, −½, ½, 1. Còn đỉnh nào cao hơn thì xê dịch nút để hạ nó xuống được; khi mọi đỉnh bằng nhau và đổi dấu luân phiên thì hết cách, và đó chính là điều chứng minh ở câu 21 dùng. Hàm Runge 13 nút: sai số 3,66 (cách đều) so với 0,069 (Chebyshev). Giải thích từng bước ở Phụ lục A cuối báo cáo.

**23. Công thức nút trên [a, b]? Hình dung?**
x_i = (a+b)/2 + (b−a)/2 · cos((2i−1)π/(2(n+1))). Chia nửa đường tròn thành các góc bằng nhau rồi chiếu xuống trục hoành: nút dày ở hai đầu, đúng chỗ Runge bị phình.

**24. Chebyshev có luôn tốt hơn spline không?**
Không. Với ít nút thì spline tốt hơn. Hàm Runge: Chebyshev vượt từ khoảng 60 nút. Hàm tanh(100x − 30) có đoạn dốc đứng: phải khoảng 350–400 nút. Và Chebyshev đòi được chọn vị trí nút, còn bảng số liệu có sẵn trên lưới đều thì không chọn được.

**25. Đồ thị Chebyshev đi ngang ở khoảng 10⁻¹⁵, vì sao?**
Đó là giới hạn làm tròn của số thực 64 bit (machine epsilon ≈ 2,2·10⁻¹⁶), không phải sai số của phương pháp.

## F. Barycentric và độ phức tạp

**26. ★ Vì sao tính Lagrange trực tiếp tốn O(n²) mỗi điểm?**
Có n+1 hàm ℓ_i, mỗi hàm là tích n thừa số. Với m điểm thì tổng là O(m·n²).

**27. ★ Suy ra công thức barycentric.**
w_i = 1/Π_{j≠i}(x_i − x_j), khi đó ℓ_i(x) = q(x)·w_i/(x − x_i). Viết công thức này cho f ≡ 1 (được nội suy đúng) thì 1 = q(x)·Σw_i/(x − x_i). Chia hai đẳng thức cho nhau, q triệt tiêu: p(x) = Σ[w_i y_i/(x − x_i)] / Σ[w_i/(x − x_i)].

**28. ★ Độ phức tạp của barycentric?**
Bước 1 (tính w_i, làm một lần): O(n²). Với nút Chebyshev có công thức đóng w_i = (−1)^i sin((2i−1)π/(2(n+1))), nên chỉ O(n). Bước 2: O(n) mỗi điểm. Tổng O(n² + mn), hoặc O(mn) với Chebyshev.

**29. Nhân mọi w_i với một hằng số có sao không?**
Không sao, vì hằng số xuất hiện ở cả tử và mẫu nên triệt tiêu. Nhờ vậy mới được bỏ hằng số chung trong công thức Chebyshev, và được chia cho w lớn nhất để tránh tràn số.

**30. Khi t trùng nút thì sao?**
Chia cho 0. Phải kiểm tra trước: nếu t = x_k thì trả về y_k luôn.

**31. Vì sao tính w_i bằng tổng logarit?**
Với n lớn, tích của n hiệu số có thể tràn số (quá lớn) hoặc về 0. Cộng log rồi trừ đi giá trị lớn nhất trước khi lấy mũ thì không bị tràn.

**32. ★ Độ phức tạp của spline?**
Dựng: giải hệ ba đường chéo bằng thuật toán Thomas, O(n). Tính tại 1 điểm: tìm khúc chứa điểm bằng tìm kiếm nhị phân O(log n), rồi tính đa thức bậc 3 O(1).

**33. Kết quả đo thời gian khớp lý thuyết thế nào?**
Trên log–log, độ dốc của Lagrange trực tiếp là 2,0 (khớp O(n²)), của barycentric Chebyshev khoảng 1 (khớp O(n)). Ở n = 100: 31,6 ms so với 0,6 ms. Spline gần như phẳng vì với n ≤ 4000 thì chi phí cố định áp đảo.

## G. Dữ liệu thật: khí quyển chuẩn

**34. ★ Nguồn dữ liệu? Vì sao tin được?**
U.S. Standard Atmosphere 1976 (NOAA-S/T 76-1562, NASA-TM-X-74335). Nhóm cài lại mô hình 7 tầng và đối chiếu với bảng gốc: lệch tối đa 3·10⁻⁶, tức đúng đến số chữ số được in.

**35. Vì sao dùng mô hình chứ không dùng số đo trực tiếp?**
Có mô hình thì biết giá trị đúng ở mọi độ cao, nên đo được sai số thật của từng cách nội suy. Số đo có nhiễu thì không biết đâu là giá trị đúng.

**36. ★ Vì sao spline trên cả dải 0–80 km không hơn tuyến tính?**
Nhiệt độ tuyến tính trong từng tầng nên bị gãy tại mép tầng, kéo theo dρ/dH nhảy. ρ không thuộc C⁴, vi phạm giả thiết của định lý spline, nên spline bậc ba tụt về bậc 1 (giống thí nghiệm |x|): bước 1 km → 0,5 km, sai số ρ chỉ giảm từ 3,0·10⁻³ xuống 1,4·10⁻³. Nội suy tuyến tính từng khúc vẫn giữ bậc 2 (3,5·10⁻³ xuống 8,7·10⁻⁴, giảm 4 lần), vì nó không ép đạo hàm liên tục và mọi mép tầng (11, 20, 32, 47, 51, 71 km) đều là nút.

**37. ★ Cách sửa và hiệu quả?**
Dựng spline riêng từng tầng, luôn có nút tại mép tầng. Với bảng bước 1 km, sai số giảm từ 2,6·10⁻³ xuống 5,2·10⁻⁷, tức khoảng 5000 lần, và lấy lại bậc 4.

**38. Vì sao nội suy ln ρ chứ không phải ρ?**
ρ giảm gần như theo hàm mũ khi lên cao, nên ln ρ gần tuyến tính, dễ nội suy hơn.

**39. Vì sao nội suy tuyến tính nhiệt độ T với bước 1 km lại đúng tuyệt đối?**
T tuyến tính từng khúc, và mọi mép tầng (11, 20, 32, 47, 51, 71 km) đều là số nguyên km nên trở thành nút. Nội suy tuyến tính khi đó trùng khớp T. Spline thì sai tới 0,55 K vì bị ép phải trơn qua chỗ gãy.

## H. Câu tổng hợp

**40. ★ Nếu phải chọn một phương pháp cho bài toán thật, nhóm chọn gì?**
Được chọn nút và hàm trơn: Chebyshev + barycentric. Dữ liệu cho sẵn trên lưới: spline bậc ba (kẹp hoặc not-a-knot). Dữ liệu có chỗ gãy: đặt nút tại chỗ gãy, nội suy từng đoạn. Không bao giờ dùng đa thức bậc cao với nút cách đều.

**41. Bảng tra tuyến tính cho cos(2πx) cần bao nhiêu nút để sai số dưới 10⁻⁴?**
Dùng chặn h²/8·‖f''‖ (Holmes, Định lý 5.4): h²/8·(2π)² ≤ 10⁻⁴ cho n ≥ 1 + π/(√2·10⁻²) ≈ 223,1, tức 224 nút. Thực nghiệm cũng đo được 224, vì chặn h²/8 đạt được (chặt).

**42. Hướng phát triển?**
Nội suy giữ tính đơn điệu, để hàm nội suy không vọt lố khi dữ liệu tăng hoặc giảm đều. Với dữ liệu có nhiễu thì chuyển sang hồi quy.
