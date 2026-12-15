# Kịch bản nói về nút Chebyshev: trang chính II.3a, II.3b và các trang dự phòng

Các trang dự phòng nằm sau trang "Cảm ơn" (từ trang 14 của slide), không tính vào thời gian trình bày. Chỉ mở khi thầy hỏi về Chebyshev. Trang 14 là mục lục dự phòng: bấm tên trang để nhảy tới, và mỗi trang dự phòng có nút "↑ mục lục" ở góc trên bên phải để quay lại.

Cách dùng: mỗi trang có một đoạn **Nói** khoảng 30 giây, đọc thành lời được, và vài cặp **Thầy hỏi / Đáp**. Nếu thầy chỉ hỏi một ý, mở đúng trang đó, nói đoạn **Nói** rồi dừng. Nếu thầy hỏi "vì sao Chebyshev tối ưu" từ đầu, đi lần lượt 2a → 2b → 2c → 2d → 2e → 2f → 2g (khoảng 4 phút). Nếu thầy chỉ cho 1 phút, nói 2a rồi 2b: ví dụ 2 nút đã chứa đủ ý chứng minh.

Tóm tắt một câu cần thuộc: *Trong công thức sai số, chỉ có tích q(x) = (x − x₀)…(x − xₙ) là do mình chọn nút; đặt nút ở nghiệm của Tₙ₊₁ làm mọi đỉnh của q bằng nhau và bằng 2⁻ⁿ, và không đa thức hệ số đầu 1 nào có đỉnh thấp hơn.*

---

## Trang 6 · II.3a Nút Chebyshev: đặt nút ở đâu? (phần chính, khoảng 40 giây)

**Nói:** "Định lý sai số có thừa số q(x), là tích các (x − xᵢ). Đây là phần duy nhất mình chọn được, vì nó chỉ phụ thuộc vị trí nút. Cách đặt nút của Chebyshev là như hình: chia nửa đường tròn thành n + 1 cung bằng nhau, lấy điểm giữa mỗi cung, rồi chiếu thẳng xuống trục. Ví dụ 3 nút: ba cung 60 độ, điểm giữa ở 30, 90 và 150 độ, chiếu xuống được 0,866; 0 và −0,866. Nhìn hình thấy nút dày ở hai đầu, đúng chỗ mà đa thức trên nút cách đều bị lỗi trong hiện tượng Runge."

Nếu thầy hỏi công thức nút: mở dự phòng 2e. Hỏi trên đoạn [a, b]: 2h. Hỏi Tₖ là gì: 2d.

## Trang 7 · II.3b Vì sao Chebyshev tốt nhất, và được gì? (phần chính, khoảng 40 giây)

**Nói:** "Vì sao cách này tốt nhất? Chebyshev chứng minh mọi cách đặt n + 1 nút đều làm max |q| ít nhất là 2 mũ trừ n, và nút Chebyshev đạt đúng mức đó, mọi đỉnh của |q| bằng nhau. Ví dụ đơn giản nhất là 2 nút: đặt ở ±1 thì q = x² − 1, đỉnh bằng 1; kéo vào ±0,707 thì q = x² − ½, ba đỉnh đều bằng ½, và không cách nào thấp hơn được. Được gì: với hàm giải tích trên [a, b], sai số giảm theo hàm mũ. Với hàm Runge 13 nút, chỉ đổi chỗ đặt nút, sai số giảm từ 3,66 còn 0,069, khoảng 50 lần."

Nếu thầy hỏi "chứng minh đi": dự phòng 2b (2 nút), rồi 2g (tổng quát). Hỏi số liệu: 2i.

* * *

## Trang 14 · Mục lục dự phòng

**Nói:** "Dạ, phần này nhóm em để ở trang dự phòng, em mở đúng trang ạ."

Chọn trang theo câu hỏi:

- Hỏi "vì sao tối ưu", "chứng minh đi": 2a, rồi 2b (2 nút, chứng minh trọn vẹn bằng một đường thẳng), cần tổng quát thì 2g.
- Hỏi "công thức nút ở đâu ra", "sao lại là trung điểm cung": 2e.
- Hỏi "T_k là gì": 2d.
- Hỏi "trên đoạn [a, b] thì sao", "cận sai số": 2h.
- Hỏi "có số liệu không": 2i.
- Hỏi vặn kiểu "vậy luôn tốt nhất à", "sao không dùng điểm khác": 2j, 2k.

## 2a · Ta được chọn cái gì?

**Nói:** "Thưa thầy, công thức sai số có hai thừa số. Thừa số đầu là đạo hàm bậc n+1 của f chia (n+1) giai thừa, cái này do hàm quyết định, mình không đổi được. Thừa số thứ hai là tích (x − x₀)…(x − xₙ), em gọi là q, nó chỉ phụ thuộc chỗ mình đặt nút. Muốn sai số nhỏ ở mọi x thì phải làm đỉnh cao nhất của |q| trên đoạn nhỏ nhất. Đây là bài toán minimax. Ràng buộc duy nhất là q có bậc n+1 và hệ số đầu bằng 1, vì nhân các thừa số (x − xᵢ) ra thì luôn được xⁿ⁺¹ cộng các bậc thấp hơn."

**Thầy hỏi:** Sao lại lấy max |q| mà không lấy trung bình?
**Đáp:** Vì yêu cầu nội suy là sai số nhỏ ở mọi điểm, tức sai số lớn nhất. Trung bình nhỏ vẫn có thể có một chỗ sai lớn, như hiện tượng Runge ở hai đầu đoạn.

**Thầy hỏi:** η phụ thuộc x, sao tách riêng được?
**Đáp:** Mình không biết η, nên chặn thừa số đầu bằng max |f⁽ⁿ⁺¹⁾| / (n+1)!. Khi đó cận sai số bằng hằng số đó nhân max |q|, và chỉ max |q| là mình còn điều khiển được.

## 2b · Ví dụ 2 nút: vì sao không thể nhỏ hơn ½

**Nói:** "Em làm với 2 nút trước cho dễ thấy. Đặt nút ở −a và a thì q = x² − a². Nó có hai chỗ cao: ở giữa, |q(0)| = a², và ở hai đầu, q(±1) = 1 − a². Nếu đặt nút ngay ở hai đầu, a = 1, thì q = x² − 1, đỉnh ở giữa cao tới 1. Kéo nút vào trong thì chỗ giữa hạ xuống nhưng hai đầu vồng lên. Tốt nhất là lúc hai chỗ bằng nhau: a² = 1 − a², tức a = 1/√2 ≈ 0,707. Khi đó q = x² − ½, đỉnh chỉ còn ½. Đây chính là ½ T₂, và hai nút ±0,707 chính là nút Chebyshev."

"Vì sao không cách nào xuống dưới ½? Giả sử có q̃ = x² + bx + c mà |q̃| < ½ trên cả đoạn. Lấy hiệu d = (x² − ½) − q̃. Hai số hạng x² triệt nhau, nên d là một đường thẳng. Tại x = −1, 0, 1, x² − ½ bằng +½, −½, +½, còn q̃ bị kẹt giữa −½ và ½. Nên d dương, rồi âm, rồi dương. Một đường thẳng không đổi dấu hai lần được, nên vô lý."

**Thầy hỏi:** Sao dấu của d lại là +, −, +?
**Đáp:** Tại x = −1: d = ½ − q̃(−1), mà q̃(−1) < ½ nên d > 0. Tại x = 0: d = −½ − q̃(0), mà q̃(0) > −½ nên d < 0. Tại x = 1 giống x = −1.

**Thầy hỏi:** Ví dụ này liên quan gì đến trường hợp tổng quát?
**Đáp:** Y hệt, chỉ to hơn. Với n + 1 nút, đa thức Chebyshev chạm ±2⁻ⁿ luân phiên n + 2 lần; hiệu d có bậc tối đa n nhưng đổi dấu n + 1 lần, tức có n + 1 nghiệm, nên vô lý. Ở đây n = 1: d bậc 1 (đường thẳng) mà đổi dấu 2 lần. Trang 2g làm với 3 nút và tổng quát.

## 2c · Ví dụ 3 nút

**Nói:** "Em lấy ví dụ 3 nút đối xứng −a, 0, a. Khi đó q = x(x² − a²). Nó có hai loại đỉnh: bướu ở bên trong, cao 2a³/(3√3), và giá trị ở đầu mút, bằng 1 − a². Nút cách đều là a = 1: bướu cao 0,385, đầu mút bằng 0. Kéo nút vào trong thì bướu hạ xuống nhưng đầu mút vồng lên. Kéo quá thì đầu mút thành đỉnh cao nhất. Tốt nhất là lúc hai đỉnh bằng nhau, a = √3/2 ≈ 0,866, đỉnh còn 0,25, giảm 35% so với cách đều. Lúc đó q = x³ − ¾x, có bốn đỉnh −¼, +¼, −¼, +¼ luân phiên. Đây chính là ý chính: tối ưu khi mọi đỉnh bằng nhau và đổi dấu luân phiên."

**Thầy hỏi:** Sao biết bướu cao 2a³/(3√3)?
**Đáp:** Đạo hàm q′ = 3x² − a² = 0 cho x = a/√3. Thay vào: |q| = (a/√3)(a² − a²/3) = 2a³/(3√3).

**Thầy hỏi:** Sao không đặt nút lệch, không đối xứng?
**Đáp:** Đoạn [−1, 1] đối xứng nên nếu một cách đặt lệch là tốt thì ảnh gương của nó cũng tốt như vậy. Ví dụ này chỉ để thấy ý "cân bằng các đỉnh"; trang 2g chứng minh cho mọi cách đặt, kể cả lệch.

## 2d · Đa thức Chebyshev T_k

**Nói:** "Câu hỏi là có đa thức nào mà mọi đỉnh bằng nhau không. Có, đó là Tₖ. Đặt x = cos θ thì Tₖ(x) = cos(kθ). Nó là đa thức vì có công thức cos((k+1)θ) + cos((k−1)θ) = 2cos θ cos(kθ), suy ra truy hồi Tₖ₊₁ = 2x Tₖ − Tₖ₋₁, bắt đầu từ T₀ = 1, T₁ = x. Vì là cos nên |Tₖ| ≤ 1, chạm ±1 luân phiên tại k+1 điểm, có k nghiệm, và mỗi bước truy hồi nhân thêm 2x nên hệ số đầu là 2ᵏ⁻¹. Ví dụ T₃ = 4x³ − 3x, chia 4 ra đúng x³ − ¾x ở trang trước."

**Thầy hỏi:** Sao cos(kθ) lại là đa thức theo cos θ?
**Đáp:** Quy nạp bằng truy hồi: T₀, T₁ là đa thức; nếu Tₖ và Tₖ₋₁ là đa thức thì Tₖ₊₁ = 2xTₖ − Tₖ₋₁ cũng là đa thức. Công thức truy hồi lấy từ cộng hai công thức cos(kθ ± θ).

**Thầy hỏi:** Nghiệm của Tₖ ở đâu?
**Đáp:** cos(kθ) = 0 khi kθ = (2i − 1)π/2, nên xᵢ = cos((2i − 1)π/(2k)), i = 1, …, k. Hình học: chia nửa đường tròn thành k cung bằng nhau, lấy trung điểm mỗi cung rồi chiếu xuống trục hoành (trang 2e).

**Thầy hỏi:** Các điểm cực trị ở đâu?
**Đáp:** cos(kθ) = ±1 khi θ = jπ/k, nên x = cos(jπ/k), j = 0, …, k. Có k+1 điểm, gồm cả hai đầu mút ±1.

## 2e · Từ công thức nút đến hình: trung điểm các cung

**Nói:** "Công thức nút là xᵢ = cos θᵢ với θᵢ = (2i − 1)π / (2(n + 1)). Em viết lại θᵢ = (i − ½) · π/(n + 1). Đọc theo ba bước. Một: chia nửa đường tròn, góc từ 0 đến π, thành n + 1 cung bằng nhau, mỗi cung π/(n + 1); cung thứ i đi từ (i − 1)·π/(n + 1) đến i·π/(n + 1). Hai: (i − ½)·π/(n + 1) nằm đúng giữa hai số đó, nên θᵢ là trung điểm cung thứ i. Ba: điểm trên đường tròn ở góc θ có tọa độ (cos θ, sin θ), chiếu thẳng xuống trục x thì được cos θ, chính là nút."

"Ví dụ 3 nút: mỗi cung 60°, trung điểm ở 30°, 90°, 150°, chiếu xuống được 0,866; 0; −0,866, đúng ±√3/2 và 0 ở trang 2c. Ví dụ 4 nút: mỗi cung 45°, trung điểm ở 22,5°, 67,5°, 112,5°, 157,5°, chiếu xuống được ±0,924 và ±0,383."

**Thầy hỏi:** Sao nút dồn về hai đầu?
**Đáp:** Cung bằng nhau nhưng bóng của cung trên trục x thì không. Với 4 cung, bóng dài 0,29; 0,71; 0,71; 0,29. Gần hai đầu, cung gần như dựng đứng nên bóng ngắn; ở giữa cung nằm ngang nên bóng dài. Nút dày ở biên là để kéo đỉnh của q ở biên xuống, đúng chỗ hiện tượng Runge xảy ra.

**Thầy hỏi:** Sao trung điểm cung lại đúng là nghiệm của Tₙ₊₁?
**Đáp:** Tₙ₊₁(cos θ) = cos((n + 1)θ). Tại đầu các cung, θ = jπ/(n + 1), nên (n + 1)θ = jπ và cos bằng ±1: đó là các đỉnh. Tại trung điểm, (n + 1)θ = (i − ½)π và cos bằng 0: đó là nghiệm. Vậy đầu cung chiếu xuống thành đỉnh của q, giữa cung chiếu xuống thành nút.

**Thầy hỏi:** Có công thức nào dùng i từ 0 không?
**Đáp:** Có, xₖ = cos((2k + 1)π / (2(n + 1))), k = 0, …, n. Chỉ là đánh số lại, k = i − 1, ra cùng các nút.

## 2f · Chọn nút bằng nghiệm của Tₙ₊₁

**Nói:** "Tₙ₊₁ có hệ số đầu 2ⁿ, nên 2⁻ⁿTₙ₊₁ có hệ số đầu 1. Nếu em đặt n+1 nút đúng bằng n+1 nghiệm của Tₙ₊₁ thì q và 2⁻ⁿTₙ₊₁ cùng bậc, cùng hệ số đầu, cùng nghiệm, nên bằng nhau. Suy ra max |q| = 2⁻ⁿ, và mọi đỉnh của q đều bằng 2⁻ⁿ. Kiểm tra: 3 nút ra ¼, khớp ví dụ ở trang 2c. 5 nút ra 1/16 = 0,0625, cách đều là 0,113. 13 nút ra 2⁻¹² ≈ 2,4·10⁻⁴, nhỏ hơn cách đều 16 lần."

**Thầy hỏi:** Sao "cùng bậc, cùng hệ số đầu, cùng nghiệm" thì bằng nhau?
**Đáp:** Hiệu của chúng có bậc ≤ n vì hệ số đầu triệt tiêu, nhưng lại có n+1 nghiệm. Đa thức bậc ≤ n có n+1 nghiệm thì phải bằng 0.

## 2g · Không cách đặt nút nào tốt hơn

**Nói:** "Em chứng minh với 3 nút trước. Giả sử có cách đặt 3 nút mà max |q| nhỏ hơn ¼. Xét D = ¼T₃ − q. Hai cái cùng hệ số đầu 1 nên x³ triệt tiêu, D có bậc tối đa 2. Tại 4 điểm −1, −½, ½, 1, ¼T₃ lần lượt bằng −¼, +¼, −¼, +¼, mà |q| < ¼ nên D có dấu −, +, −, + y như ¼T₃. D đổi dấu 3 lần nên có 3 nghiệm, nhưng bậc tối đa 2, nên D ≡ 0, tức q = ¼T₃, max |q| = ¼. Mâu thuẫn. Trường hợp tổng quát y hệt: dùng n+2 điểm cực trị của Tₙ₊₁, D có bậc ≤ n nhưng đổi dấu n+1 lần."

**Thầy hỏi:** Sao dấu của D lại giống dấu của ¼T₃?
**Đáp:** Tại các điểm đó |¼T₃| = ¼ còn |q| < ¼. Lấy ¼ trừ một số nhỏ hơn ¼ thì dương; lấy −¼ trừ một số lớn hơn −¼ thì âm.

**Thầy hỏi:** Nếu max |q| đúng bằng ¼ chứ không nhỏ hơn thì sao?
**Đáp:** Thì nó không tốt hơn, nên không mâu thuẫn với kết luận "không nhỏ hơn ¼". Định lý trong Holmes còn nói thêm Chebyshev là cách duy nhất đạt ¼, nhưng nhóm em chỉ cần ý "không ai nhỏ hơn".

**Thầy hỏi:** Ý trực quan là gì?
**Đáp:** Đường của 2⁻ⁿTₙ₊₁ chạm trần và sàn luân phiên n+2 lần. Đường nào thấp hơn hẳn thì phải cắt nó giữa mỗi cặp đỉnh liền nhau, tức cắt n+1 lần, nhiều hơn bậc của hiệu cho phép.

## 2h · Đoạn [a, b] bất kỳ và cận sai số

**Nói:** "Với đoạn [a, b], em đổi biến x = (a+b)/2 + (b−a)/2 · t, với t trong [−1, 1]. Mỗi thừa số x − xᵢ thành (b−a)/2 nhân (t − tᵢ). Vậy nút là ảnh của nút Chebyshev qua phép co giãn này, và max |q| = ((b−a)/2)ⁿ⁺¹ · 2⁻ⁿ = 2((b−a)/4)ⁿ⁺¹. Thay vào định lý sai số ra cận 2/(n+1)! · ((b−a)/4)ⁿ⁺¹ · max |f⁽ⁿ⁺¹⁾|. Ví dụ 3 nút trên [0, 1]: nút 0,067; 0,5; 0,933, max |q| = 1/32 ≈ 0,031, cách đều là 0,048."

**Thầy hỏi:** Cận này giảm nhanh cỡ nào?
**Đáp:** Có (n+1)! ở mẫu và (b−a)/4 mũ n+1. Nếu đạo hàm bậc cao của f không tăng quá nhanh, ví dụ cos hay eˣ, thì sai số giảm nhanh hơn mọi hᵖ, nên trên hình T2 đường Chebyshev cong xuống chứ không thẳng như spline.

**Thầy hỏi:** Phép đổi biến có làm hỏng tính tối ưu không?
**Đáp:** Không. Phép đổi biến tuyến tính chỉ nhân mọi q với cùng hằng số ((b−a)/2)ⁿ⁺¹, nên thứ tự tốt xấu giữa các cách đặt nút giữ nguyên.

## 2i · Kiểm chứng bằng số với hàm Runge

**Nói:** "Đây là số đo thật với hàm 1/(1 + 25x²). Cột max |q|: cách đều lớn hơn Chebyshev 1,8 lần ở 5 nút, tới 245 lần ở 21 nút. Cột sai số: cách đều tăng từ 0,44 lên gần 60, còn Chebyshev giảm từ 0,40 xuống 0,015. Với Runge, đạo hàm bậc cao chia giai thừa vẫn lớn dần, nên chỉ khi q nhỏ đủ nhanh, tức là đặt nút Chebyshev, thì sai số mới giảm. Cứ thêm 8 nút sai số giảm khoảng 5 lần, 45 nút còn 1,3·10⁻⁴."

**Thầy hỏi:** Sao tỉ số sai số không bằng đúng tỉ số max |q|?
**Đáp:** Vì η trong công thức khác nhau ở hai cách đặt nút, và cận là cận trên chứ không phải đẳng thức. Cột max |q| chỉ là phần mình điều khiển được.

**Thầy hỏi:** Sao Runge lại giảm chậm hơn cos?
**Đáp:** Hàm Runge có cực ở ±i/5 trong mặt phẳng phức, gần đoạn [−1, 1]. Tốc độ hội tụ của Chebyshev phụ thuộc khoảng cách tới điểm kỳ dị đó; ở đây hệ số giảm mỗi nút khoảng 1,22, nên 8 nút giảm khoảng 1,22⁸ ≈ 5 lần. Hàm cos không có điểm kỳ dị nên giảm nhanh hơn nhiều.

## 2j · Thầy hỏi vặn (1/2)

**Thầy hỏi:** "Tối ưu" nghĩa là sai số nhỏ nhất à?
**Đáp:** Không ạ. Tối ưu cho thừa số max |q|, tức là cho cận sai số khi mình chỉ biết cận của đạo hàm bậc n+1. Với một hàm cụ thể có thể có bộ nút khác cho sai số thật nhỏ hơn một chút, nhưng phải biết trước hàm mới tìm được.

**Thầy hỏi:** Sao lấy nghiệm của Tₙ₊₁, không lấy các điểm cực trị (có cả hai đầu mút)?
**Đáp:** Nút phải là nghiệm của q, nên muốn q = 2⁻ⁿTₙ₊₁ thì nút phải là nghiệm của Tₙ₊₁. Điểm cực trị (Chebyshev loại 2, hay Chebyshev–Lobatto) cũng tốt: 13 điểm cho max |q| ≈ 4,8·10⁻⁴, gấp đôi tối ưu nhưng vẫn nhỏ hơn cách đều khoảng 8 lần. Dùng khi bắt buộc có nút ở đầu mút.

**Thầy hỏi:** Nút Chebyshev có hội tụ với mọi hàm không?
**Đáp:** Không. Định lý Faber (1914) nói không có bộ nút nào hội tụ với mọi hàm liên tục. Cần f đủ trơn, ví dụ khả vi liên tục là đủ. Với |x| (gãy ở 0) vẫn hội tụ nhưng chỉ bậc 1: 21 nút sai 2,8·10⁻², 41 nút 1,5·10⁻², gấp đôi nút thì sai số giảm một nửa.

**Thầy hỏi:** Nút ngoài cùng có nằm ở đầu mút không?
**Đáp:** Không. 3 nút là ±0,866 và 0; 4 nút là ±0,924 và ±0,383. "Dày ở hai đầu" nghĩa là khoảng cách giữa các nút gần biên nhỏ hơn ở giữa (0,54 so với 0,77 với 4 nút), chứ không có nút ở đúng ±1.

## 2k · Thầy hỏi vặn (2/2)

**Thầy hỏi:** Dữ liệu đo sẵn trên lưới cách đều thì làm sao?
**Đáp:** Khi đó không chọn được nút nên không dùng được Chebyshev. Nên dùng nội suy từng khúc như spline, sai số O(h²) hoặc O(h⁴) không phụ thuộc vị trí nút. Chebyshev chỉ dùng khi mình được chọn chỗ đo hoặc chỗ tính hàm.

**Thầy hỏi:** Ngoài sai số, nút Chebyshev còn lợi gì?
**Đáp:** Ổn định khi dữ liệu có sai số. Hằng số Lebesgue cho biết sai số trong dữ liệu có thể bị khuếch đại tối đa bao nhiêu lần. Với 13 nút, cách đều là 89, Chebyshev là 2,6. Với 21 nút, cách đều khoảng 11 000, Chebyshev 2,9. Với nút Chebyshev nó chỉ tăng như logarit của n.

**Thầy hỏi:** Vì sao Tₖ là đa thức và hệ số đầu là 2ᵏ⁻¹?
**Đáp:** Từ cos((k+1)θ) + cos((k−1)θ) = 2cos θ cos(kθ) ra truy hồi Tₖ₊₁ = 2xTₖ − Tₖ₋₁. Mỗi bước nhân thêm 2x, bắt đầu từ T₁ = x có hệ số đầu 1, nên sau k − 1 bước hệ số đầu là 2ᵏ⁻¹.

**Thầy hỏi:** Sao đường Chebyshev trên hình T2 đi ngang ở khoảng 10⁻¹⁵?
**Đáp:** Đó là sai số làm tròn của số thực 64 bit (machine epsilon khoảng 2,2·10⁻¹⁶), không phải sai số của phương pháp, nên không giảm thêm được.

**Thầy hỏi:** Tóm tắt trong một câu?
**Đáp:** Chỉ có q là mình chọn được; đặt nút ở nghiệm của Tₙ₊₁ làm mọi đỉnh của q bằng nhau và bằng 2⁻ⁿ, và không có đa thức hệ số đầu 1 nào có đỉnh thấp hơn.
