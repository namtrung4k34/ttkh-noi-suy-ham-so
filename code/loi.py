"""Phần lõi: điểm Chebyshev và đa thức nội suy Lagrange.

Đọc kèm Holmes tr.187 (Lagrange, (5.29)–(5.30)) và tr.209–214 (ĐL 5.7, 5.10).
"""
import numpy as np


def chebyshev_points(a, b, n):
    """n điểm Chebyshev trên [a, b] theo (5.32)–(5.33).

    Sách dùng n+1 điểm cho đa thức bậc n; ở đây tham số n là SỐ ĐIỂM.
    z_i = cos((2i − 1)π / (2n)) là nghiệm của T_n(z) = cos(n·arccos z) trên [−1, 1]
    (ĐL 5.10), rồi đổi biến tuyến tính z ∈ [−1, 1] → x ∈ [a, b].
    """
    i = np.arange(1, n + 1)
    z = np.cos((2 * i - 1) * np.pi / (2 * n))
    return 0.5 * (a + b + (b - a) * z)


def lagrange_eval(x, y, xx):
    """Đa thức nội suy Lagrange p(xx) = Σ y_i ℓ_i(xx), ℓ_i = Π_{j≠i} (xx − x_j)/(x_i − x_j).

    Chi phí O(n²) phép tính cho MỖI điểm xx. Dạng barycentric (scipy dùng) tính sẵn
    trọng số w_i = 1/Π_{j≠i}(x_i − x_j) một lần, sau đó mỗi điểm chỉ tốn O(n)
    và ổn định số hơn khi n lớn.
    """
    x = np.asarray(x, float)
    xx = np.asarray(xx, float)
    p = np.zeros_like(xx)
    for i in range(len(x)):
        li = np.ones_like(xx)
        for j in range(len(x)):
            if j != i:
                li *= (xx - x[j]) / (x[i] - x[j])
        p += y[i] * li
    return p


# ---------- Dạng barycentric (Berrut & Trefethen 2004), phần "chưa học" ----------
def bary_weights(x):
    """Trọng số w_i = 1 / Π_{j≠i} (x_i − x_j).  Chi phí O(n²), chỉ tính MỘT lần.
    Mọi w_i cùng nhân một hằng số thì công thức dạng 2 không đổi."""
    x = np.asarray(x, float)
    if len(np.unique(x)) != len(x):
        raise ValueError("Các nút nội suy phải phân biệt")
    d = x[:, None] - x[None, :]
    np.fill_diagonal(d, 1.0)
    # tích của n−1 hiệu có thể tràn số (n lớn) nên cộng log rồi mới mũ lên
    dau = np.prod(np.sign(d), axis=1)
    logw = -np.sum(np.log(np.abs(d)), axis=1)
    return dau * np.exp(logw - logw.max())      # chia chung e^{max}: công thức dạng 2 không đổi


def bary_weights_cheb(n):
    """Trọng số đóng cho n điểm Chebyshev loại 1 (nghiệm của T_n): w_i = (−1)^i sin((2i−1)π/(2n)),
    i = 1..n, theo đúng thứ tự của chebyshev_points. Chi phí O(n)."""
    i = np.arange(1, n + 1)
    return (-1.0) ** i * np.sin((2 * i - 1) * np.pi / (2 * n))


def bary_eval(x, y, w, xx):
    """Công thức barycentric dạng 2:
        p(t) = Σ w_i y_i / (t − x_i)  /  Σ w_i / (t − x_i).
    Chi phí O(n) cho mỗi điểm t. Nếu t trùng một nút thì trả đúng y_i."""
    x = np.asarray(x, float); y = np.asarray(y, float); xx = np.atleast_1d(np.asarray(xx, float))
    d = xx[:, None] - x[None, :]                 # ma trận (số điểm) × n
    trung = d == 0
    hang, cot = np.nonzero(trung)
    if not hang.size:
        c = w / d
        return (c @ y) / c.sum(axis=1)
    # Tại nút trả trực tiếp dữ liệu, chỉ tính thương cho các hàng còn lại.
    p = np.empty(len(xx))
    p[hang] = y[cot]
    khac = ~trung.any(axis=1)
    if khac.any():
        c = w / d[khac]
        p[khac] = (c @ y) / c.sum(axis=1)
    return p
