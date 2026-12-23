# Bộ câu hỏi vấn đáp – Nhóm 20, Nội suy hàm số (Holmes 5.5)

Ký hiệu giống báo cáo: n là bậc tối đa của đa thức, số nút là n+1, z là biến trên đoạn [−1, 1]. Mỗi bạn che phần trả lời, tự trả lời thành tiếng trong 30 giây, rồi mở ra so. Câu đánh dấu ★ là câu thầy dễ hỏi xoáy nhất. **Ai cũng phải trả lời được mọi câu**, không chỉ phần mình nói.

---

## A. Bài toán và khái niệm

**1. Nội suy khác hồi quy (xấp xỉ bình phương tối thiểu) ở đâu?**
Nội suy bắt buộc đi qua đúng mọi điểm: g(x_i) = y_i. Hồi quy chỉ cần gần các điểm, tổng bình phương phần dư nhỏ nhất. Dữ liệu có nhiễu đo thì nên hồi quy, vì nội suy sẽ "học" luôn cả nhiễu.

**2. Vì sao phải xét sai số ngoài các nút?**
Tại nút thì g đúng trong số học chính xác. Sai số có thể xuất hiện tại các điểm ngoài nút, kể cả từ đầu đoạn đến nút Chebyshev ngoài cùng.

**3. ★ Đa thức nội suy có duy nhất không? Chứng minh.**
Có. Nếu p và q cùng bậc ≤ n và cùng qua n+1 điểm thì p − q có bậc ≤ n nhưng có n+1 nghiệm, nên p − q ≡ 0.

**4. ★ Vậy Lagrange, Newton, Vandermonde, barycentric khác gì nhau?**
Cùng ra MỘT đa thức (do duy nhất). Chỉ khác chi phí tính và độ ổn định khi làm tròn số.

**5. h là gì, "bậc hội tụ α" là gì?**
Trên lưới đều, h = (b − a)/n. Sai số ≈ C·h^α: giảm h đi 2 lần thì sai số giảm 2^α lần (bậc 2 → 4 lần, bậc 4 → 16 lần).

## B. Định lý sai số (ĐL 5.2)

**6. ★ Phát biểu định lý sai số.**
f ∈ C^{n+1} thì f(x) − p_n(x) = f^{(n+1)}(η)/(n+1)! · q_{n+1}(x), với q_{n+1}(x) = (x − x_1)…(x − x_{n+1}).

**7. ★ Chứng minh trong 1 phút.**
Nếu x là nút, sai số bằng 0. Nếu x khác các nút, giữ x cố định, đặt c = (f(x) − p_n(x))/q_{n+1}(x) và F(u) = f(u) − p_n(u) − c·q_{n+1}(u). F có n+2 nghiệm (n+1 nút cộng điểm x). Áp dụng Rolle n+1 lần thì F^{(n+1)}(η) = 0. Mà p_n^{(n+1)} = 0 và q_{n+1}^{(n+1)} = (n+1)!, nên c = f^{(n+1)}(η)/(n+1)!.

**8. Vì sao phải xét riêng trường hợp x là nút?**
Khi đó q_{n+1}(x) = 0 nên không chia được để định nghĩa c. Nhưng hai vế đều bằng 0 nên đúng hiển nhiên.

**9. Vì sao q_{n+1}^{(n+1)} = (n+1)!?**
q_{n+1} là đa thức bậc n+1 có hệ số cao nhất bằng 1: x^{n+1} + (bậc thấp hơn). Đạo hàm n+1 lần thì chỉ còn (n+1)!.

**10. ★ Ý nghĩa của hai thừa số?**
Điểm η có thể phụ thuộc cả x và bộ nút. Sau khi lấy cận, với cùng hàm, đoạn và bậc, ta điều khiển được chuẩn cực đại của đa thức nút. Chebyshev tối ưu đại lượng này.

## C. Hiện tượng Runge

**11. ★ Hiện tượng Runge là gì? Số liệu?**
Với f = 1/(1+25x²) và nút cách đều, tăng số nút thì sai số lại tăng: 0,44 (5 nút), 3,66 (13 nút), 59,8 (21 nút). Sai số dồn ở hai đầu đoạn.

**12. ★ Giải thích bằng định lý sai số.**
Với 13 nút đều, đỉnh của |q| sát biên cao gấp khoảng 305 lần ở giữa. Với k chẵn, |f⁽ᵏ⁾(0)|/k! = 5ᵏ. Cận tăng chưa đủ để kết luận sai số thật tăng, nhưng số đo cho thấy đúng như vậy: 5, 13, 21 nút sai tới 0,44; 3,66; 59,8. Runge đã chỉ ra hiện tượng này năm 1901.

**13. Hàm Runge trơn mọi cấp mà vẫn không hội tụ, vậy điều kiện thật là gì?**
Một điều kiện đủ là tích của chuẩn đạo hàm cấp n+1 chia (n+1)! với chuẩn đa thức nút tiến về 0. Nếu cận này không về 0, riêng cận ấy chưa cho phép kết luận.

**14. Vì sao 5^k? (câu khó)**
Khai triển 1/(1+25x²) = Σ(−25)^j x^{2j} với |x| < 1/5. Hệ số của x^{2j} là f^{(2j)}(0)/(2j)!, có độ lớn 25^j = 5^{2j}.

## D. Nội suy từng khúc và spline

**15. ★ Vì sao nội suy tuyến tính từng khúc hội tụ với f ∈ C²?**
Trên mỗi khúc chỉ là đa thức bậc 1, nên đạo hàm trong chặn luôn là f'' (không tăng bậc như Runge). Chặn sai số h²/8·‖f''‖ → 0 khi h → 0.

**16. Suy ra h²/8.**
Theo ĐL 5.2 với n = 1: |f − L| ≤ ‖f''‖/2 · (x − x_i)(x_{i+1} − x). Hai thừa số có tổng bằng h nên tích lớn nhất khi chúng bằng nhau, tức ở trung điểm, và bằng h²/4. Nhân lại được h²/8.

**17. Spline tự nhiên khác spline kẹp ở đâu?**
Tự nhiên: s''(a) = s''(b) = 0. Kẹp: s'(a) = f'(a), s'(b) = f'(b). Với f ∈ C⁴ và lưới đều, sai số spline kẹp dùng đúng đạo hàm biên bị chặn bởi (5/384)h⁴‖f⁽⁴⁾‖. Spline tự nhiên có cận O(h²) trên cả đoạn và O(h⁴) ở miền trong. Báo cáo phát biểu hai kết quả này theo Holmes (ĐL 5.5, 5.6), không chứng minh lại, và kiểm chứng bằng số ở Bảng 4.

**18. ★ Vì sao spline tự nhiên tụt xuống bậc 2?**
Điều kiện s'' = 0 ở biên nói chung là sai (cos 2πx có f''(0) = −4π² ≠ 0). Đo trên 21 nút, cứ đi vào trong một nút thì sai lệch do biên chỉ còn khoảng 27% (Hình 10 của báo cáo). Thí nghiệm T7: sát biên sai số gấp khoảng 190 lần ở giữa.

**19. Nếu không biết f'(a) thì dùng gì?**
Not-a-knot (đã học): ép đạo hàm bậc 3 liên tục tại nút thứ 2 và nút áp chót. Với f ∈ C⁴ trên lưới đều đủ mịn, sai số có bậc O(h⁴) mà không cần nhập đạo hàm biên. Báo cáo chỉ nêu định lý cho spline kẹp và tự nhiên, còn not-a-knot được đo bằng số ở Bảng 4.

## E. Nút Chebyshev

**20. ★ Định nghĩa đa thức Chebyshev và dạng cos.**
T_0 = 1, T_1 = z, T_{k+1} = 2z·T_k − T_{k−1}. Trên [−1, 1] thì T_k(z) = cos(k·arccos z). Chứng minh: đặt z = cos θ, công thức cộng cho cos((k+1)θ) + cos((k−1)θ) = 2cos θ·cos(kθ), tức cùng công thức truy hồi.

**21. ★ Tính chất cực tiểu (minimax) là gì, chứng minh?**
Mọi đa thức Q bậc n+1 có hệ số đầu bằng 1 đều có max|Q| ≥ 2^{−n} trên [−1, 1]. Phản chứng: giả sử có Q thấp hơn. Đặt D = 2^{−n}T_{n+1} − Q. D có bậc ≤ n vì hai hệ số đầu triệt tiêu. Tại n+2 đỉnh z̄_j = cos(jπ/(n+1)), 2^{−n}T_{n+1} bằng ±2^{−n} luân phiên còn |Q| nhỏ hơn, nên D đổi dấu n+1 lần và có n+1 nghiệm. Vậy D ≡ 0, trái với D(1) > 0.

**22. ★ Vì sao nghiệm của T_{n+1} là nút tối ưu?**
q_{n+1} có hệ số đầu bằng 1, nên theo tính chất cực tiểu thì ‖q_{n+1}‖ ≥ 2^{−n}. Dấu bằng xảy ra khi q_{n+1} = 2^{−n}T_{n+1}, tức các nút là nghiệm của T_{n+1}.
Nói cho dễ hình dung: sai số bằng f^{(n+1)}(η)/(n+1)! nhân q_{n+1}(x), và chỉ q_{n+1} là ta chọn được qua vị trí nút, nên ta muốn đỉnh cao nhất của |q_{n+1}| thấp nhất. Ví dụ ba nút: cách đều −1, 0, 1 cho z³ − z, đỉnh 0,385; nút Chebyshev 0, ±√3/2 cho z³ − 0,75z = T_3/4, bốn đỉnh bằng nhau 0,25 tại −1, −½, ½, 1. Nếu một đa thức monic bậc 3 nằm hoàn toàn trong dải (−0,25; 0,25), hiệu với T₃/4 buộc đổi dấu ba lần tại bốn cực trị nhưng có bậc không quá 2. Mâu thuẫn; đây là ví dụ của lập luận câu 21. Hàm Runge 13 nút: sai số 3,66 (cách đều) so với 0,069 (Chebyshev). Giải thích từng bước ở mục 2.3 của báo cáo.

**23. Công thức nút trên [a, b]? Hình dung?**
x_i = (a+b)/2 + r·cos θ_i, với r = (b−a)/2, θ_i = (2i−1)π/(2(n+1)). Chia nửa đường tròn thành các góc bằng nhau rồi chiếu xuống trục hoành: nút dày ở hai đầu, đúng chỗ Runge bị phình.

**24. Chebyshev có luôn tốt hơn spline không?**
Không. Trong T5, Chebyshev có sai số tích phân nhỏ hơn ở mọi cỡ đã đo từ 69 nút với Runge và 385 nút với tanh. Đó là mốc lấy mẫu. Với tanh, thứ tự còn đảo giữa 4 và 5 nút.

**25. Đồ thị Chebyshev đi ngang ở khoảng 10⁻¹⁵, vì sao?**
Đó là giới hạn làm tròn của số thực 64 bit (machine epsilon ≈ 2,2·10⁻¹⁶), không phải sai số của phương pháp.

## F. Barycentric và độ phức tạp

**26. ★ Vì sao tính Lagrange trực tiếp tốn O(n²) mỗi điểm?**
Có n+1 hàm ℓ_i, mỗi hàm là tích n thừa số. Với m điểm thì tổng là O(m·n²).

**27. ★ Suy ra công thức barycentric.**
w_i = 1/Π_{j≠i}(x_i − x_j), khi đó ℓ_i(x) = q(x)·w_i/(x − x_i). Viết công thức này cho f ≡ 1 (được nội suy đúng) thì 1 = q(x)·Σw_i/(x − x_i). Chia hai đẳng thức cho nhau, q triệt tiêu: p(x) = Σ[w_i y_i/(x − x_i)] / Σ[w_i/(x − x_i)].

**28. ★ Độ phức tạp của barycentric?**
Bước 1 (tính w_i, làm một lần): O(n²). Với nút Chebyshev có công thức đóng (−1)^i sin θ_i với θ_i = (2i−1)π/(2(n+1)), nên chỉ O(n). Bước 2: O(n) mỗi điểm. Tổng O(n² + mn), hoặc O(mn) với Chebyshev.

**29. Nhân mọi w_i với một hằng số có sao không?**
Dạng hai giữ nguyên khi nhân mọi trọng số với cùng một hằng số khác 0. Hệ số đó triệt tiêu giữa tử và mẫu.

**30. Khi x trùng nút thì sao?**
Trả trực tiếp y_k khi x = x_k. Chỉ tính thương barycentric ở các điểm khác nút.

**31. Vì sao tính w_i bằng tổng logarit?**
Với n lớn, tích của n hiệu số có thể tràn số (quá lớn) hoặc về 0. Cộng ln rồi trừ đi giá trị lớn nhất trước khi lấy mũ thì không bị tràn.

**32. ★ Độ phức tạp của spline?**
Dựng: giải hệ ba đường chéo bằng thuật toán Thomas, O(n). Tính tại 1 điểm: tìm khúc chứa điểm bằng tìm kiếm nhị phân O(ln n), rồi tính đa thức bậc 3 O(1).

**33. Kết quả đo thời gian khớp lý thuyết thế nào?**
Với 100 nút và 1.000 điểm, Lagrange trực tiếp tốn 31,59 ms so với 0,5572 ms của barycentric Chebyshev trên máy ảo, gấp 56,7 lần. Trên Dragon tỷ số là 57,3. T8 tính cả dựng và đánh giá, gồm sắp xếp cho các phương pháp từng khúc.

## G. Mô hình khí quyển chuẩn

**34. ★ Nguồn dữ liệu? Vì sao tin được?**
Nhóm dùng U.S. Standard Atmosphere 1976, NASA-TM-X-74335. Sai lệch tương đối của áp suất tính tại bảy đáy tầng so với các mốc tra trong mã dưới 3·10⁻⁶.

**35. Vì sao dùng mô hình chứ không dùng số đo trực tiếp?**
Mô hình cho giá trị tham chiếu giữa các nút. Nhờ đó ta đo riêng sai số nội suy. Kết quả chưa đánh giá độ phù hợp với khí quyển thực vào một thời điểm cụ thể.

**36. ★ Vì sao spline toàn miền có thể kém tuyến tính ở lưới mịn?**
Tại mép tầng, đạo hàm mật độ có thể nhảy nhưng spline toàn miền ép nối trơn. Ở bước 0,5 km, spline trực tiếp trên mật độ sai 1,39·10⁻³, tuyến tính sai 8,73·10⁻⁴. Thứ tự có thể đổi ở bước khác.

**37. ★ Cách sửa và hiệu quả?**
Giữ cùng 81 nút, nội suy ln ρ rồi lấy hàm mũ. Dựng spline riêng từng tầng giảm sai số tương đối lớn nhất từ 2,65·10⁻³ xuống 5,18·10⁻⁷, khoảng 5.114 lần. Từ 1 xuống 0,5 km, bậc quan sát là 3,91.

**38. Vì sao nội suy ln ρ chứ không phải ρ?**
ρ giảm gần như theo hàm mũ khi lên cao, nên ln ρ gần tuyến tính, dễ nội suy hơn.

**39. Vì sao nội suy tuyến tính nhiệt độ T với bước 1 km lại đúng đến sai số làm tròn?**
T tuyến tính từng khúc, và mọi mép tầng (11, 20, 32, 47, 51, 71 km) đều là số nguyên km nên trở thành nút. Nội suy tuyến tính khi đó trùng khớp T. Spline thì sai tới 0,55 K vì bị ép phải trơn qua chỗ gãy.

## H. Câu tổng hợp

**40. ★ Nếu phải chọn một phương pháp cho bài toán thật, nhóm chọn gì?**
Xét điểm gãy trước rồi chọn cách nội suy từng miền. Nếu được chọn nút trên miền trơn, thử Chebyshev và barycentric. Nếu nút cố định, cân nhắc spline kẹp khi biết đạo hàm biên, nếu không thì thử tự nhiên hoặc not-a-knot. Kiểm tra lại dung sai và chi phí.

**41. Bảng tra tuyến tính cho cos(2πx) cần bao nhiêu nút để sai số dưới 10⁻⁴?**
Cận h²‖f″‖/8 với h = 1/n cho n ≥ π/(√2·10⁻²) ≈ 222,1, nên n = 223, tức 224 nút là đủ. T3 cũng đạt ở 224 nút trên lưới đo. Việc cận chặt cho một số hàm không bảo đảm hai con số luôn trùng.

**42. Hướng phát triển?**
Giữ tổng số nút cố định rồi thay một số nút đều bằng các mép tầng. Cách này tách ảnh hưởng của vị trí lấy mẫu khỏi việc tăng số mẫu. Có thể lặp lại với áp suất và lưới đo mịn hơn.

## I. Câu hỏi về chứng minh và đối chứng

**43. ★ Vì sao phải thêm trường hợp B?**
A dùng lưới đều, B thêm các mép tầng và vẫn dùng một spline, C giữ nguyên nút của B rồi chia tầng. Với bước 4 km có 21 và 25 nút, với 2 km có 41 và 45 nút. Chỉ B và C luôn có đầu vào giống nhau.

**44. ★ Tại sao ln ρ vẫn có điểm gãy?**
Trong từng tầng, (ln ρ)′ = −g₀M₀/(R*T) − β/T, với β là gradient nhiệt độ. Tại mép, nhiệt độ liên tục nhưng β đổi, nên đạo hàm nhảy một lượng −(β₊−β₋)/T. Báo cáo chỉ vẽ bước nhảy này (Hình 14), công thức dùng khi thầy hỏi thêm.

**45. Có thể dùng cận 5/384 cho T10b không?**
Không áp dụng trực tiếp. Cận đó dành cho spline kẹp đúng đạo hàm trên lưới đều. T10b dùng not-a-knot và một số lưới được bổ sung nút.

**46. Vì sao đa thức cực tiểu là duy nhất?**
Báo cáo chỉ chứng minh không đa thức nào thấp hơn, phần này để đáp khi thầy hỏi thêm. Giả sử Q monic bậc n+1 cũng có max|Q| = 2^{−n}, đặt D = 2^{−n}T_{n+1} − Q. D có bậc không quá n nên hệ số của z^{n+1} bằng 0. Khai triển Lagrange của D ở n+2 đỉnh viết hệ số này thành tổng các số không âm, nên từng số bằng 0. Vậy D bằng 0 tại n+2 đỉnh mà bậc không quá n, suy ra D ≡ 0 và Q = 2^{−n}T_{n+1}.

**47. ★ Trọng số Chebyshev xuất phát từ đâu?**
Lấy nghịch đảo đạo hàm của đa thức nút tại từng nghiệm. Từ T_{n+1}(cos θ) = cos((n+1)θ) suy ra T′_{n+1}(cos θ) = (n+1) sin((n+1)θ)/sin θ. Tại nghiệm, sin((n+1)θ) luân phiên ±1. Bỏ hệ số chung khác 0 trong dạng hai cho trọng số (−1)ⁱ sin θᵢ.

**48. Vì sao sai số đo dưới dung sai chưa bảo đảm đúng trên cả đoạn?**
Lưới kiểm tra hữu hạn có thể bỏ sót đỉnh hẹp. Muốn bảo đảm trên toàn miền cần một cận hợp lệ. T3 với cosin đạt trên lưới đo ở 9 nút Chebyshev, còn cận lý thuyết bảo đảm từ 10 nút.
