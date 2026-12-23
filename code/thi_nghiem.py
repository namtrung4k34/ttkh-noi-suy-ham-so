"""Project TTKH – Holmes 5.5 Function Interpolation: thí nghiệm T0–T10.

Phần lõi (chebyshev_points, lagrange_eval) nằm trong loi.py.
File này chỉ lo: tạo dữ liệu, gọi các phương pháp, đo sai số, vẽ hình vào hinh/.
Chạy:  python3 thi_nghiem.py --output lan-do-01  (cần numpy, scipy, matplotlib)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import BarycentricInterpolator, CubicSpline

import argparse
import csv
import time

from khi_quyen import mat_do, nhiet_do, dao_ham_mat_do, H_B
from loi import chebyshev_points, lagrange_eval, bary_weights, bary_weights_cheb, bary_eval

HINH = Path(__file__).with_name("hinh")

BANG = Path(__file__).with_name("bang")      # bảng số dạng CSV để dán vào báo cáo

plt.rcParams.update({"font.size": 13, "axes.titlesize": 14, "legend.fontsize": 11,
                     "savefig.dpi": 300})

def phay(v, dang):
    """Viết số thập phân bằng dấu phẩy để đặt lên hình."""
    return format(v, dang).replace(".", ",")

def truc_phay(ax):
    """Trục tuyến tính: nhãn dùng dấu phẩy thập phân."""
    for truc in (ax.xaxis, ax.yaxis):
        if truc.get_scale() == "linear":
            truc.set_major_formatter(lambda v, _: f"{v:.4g}".replace(".", ",").replace("-", "−"))

# ---------- hàm thử ----------
def f_cos(x):  return np.cos(2 * np.pi * x)
def df_cos(x): return -2 * np.pi * np.sin(2 * np.pi * x)
def f_runge(x): return 1.0 / (1.0 + 25.0 * x**2)
def df_runge(x): return -50.0 * x / (1.0 + 25.0 * x**2) ** 2
def f_tanh(x): return np.tanh(100 * x - 30)
def df_tanh(x): return 100.0 / np.cosh(100 * x - 30) ** 2

# ---------- các phương pháp: trả về hàm g(xx) ----------
def pl(f, df, a, b, n):
    x = np.linspace(a, b, n); y = f(x)
    return lambda xx: np.interp(xx, x, y)

def spline_natural(f, df, a, b, n):
    x = np.linspace(a, b, n)
    return CubicSpline(x, f(x), bc_type="natural")

def spline_clamped(f, df, a, b, n):
    x = np.linspace(a, b, n)
    return CubicSpline(x, f(x), bc_type=((1, df(a)), (1, df(b))))

def poly_equal(f, df, a, b, n):
    x = np.linspace(a, b, n)
    return BarycentricInterpolator(x, f(x))

def poly_cheb(f, df, a, b, n):
    x = chebyshev_points(a, b, n)          # n điểm
    return BarycentricInterpolator(x, f(x))

# ---------- đo sai số ----------
def sai_so(f, g, a, b, m=10_001):
    xx = np.linspace(a, b, m)
    e = np.abs(f(xx) - g(xx))
    return e.max(), np.trapezoid(e, xx)      # (max, E theo (5.38))

def bac_hoi_tu(ns, errs):
    """Độ dốc log-log của sai số theo h = (b-a)/(n-1): ~ bậc hội tụ."""
    h = 1.0 / (np.asarray(ns) - 1)
    return np.polyfit(np.log(h), np.log(errs), 1)[0]

# ---------- T0: kiểm tra phần lõi của nhóm với thư viện ----------
def t0_kiem_tra_loi():
    a, b, n = -1.0, 1.0, 30
    x = chebyshev_points(a, b, n)
    y = f_runge(x)
    xx = np.linspace(a, b, 201)
    chuan = BarycentricInterpolator(x, y)(xx)
    lech_lag = np.max(np.abs(lagrange_eval(x, y, xx) - chuan))
    lech_bary = np.max(np.abs(bary_eval(x, y, bary_weights(x), xx) - chuan))
    print(f"T0  {n} nút Chebyshev, hàm Runge, lệch so với scipy (mong đợi < 1e-12):")
    print(f"T0    Lagrange trực tiếp: {lech_lag:.2e}")
    print(f"T0    barycentric:        {lech_bary:.2e}")
    print(f"T0  điểm Chebyshev n=7: {np.round(np.sort(chebyshev_points(a, b, 7)), 4)}")

# ---------- T1: Hình 5.14, 5.15 (cos, 6 điểm) ----------
def t1():
    a, b, n = 0.0, 1.0, 6
    xx = np.linspace(a, b, 1001)
    dong_t1 = []
    fig, ax = plt.subplots(3, 1, figsize=(7, 8), sharex=True)
    for k, (ten, pp) in enumerate([("Tuyến tính từng khúc", pl),
                                   ("Spline tự nhiên", spline_natural),
                                   ("Spline kẹp", spline_clamped)]):
        g = pp(f_cos, df_cos, a, b, n)
        emax, E = sai_so(f_cos, g, a, b)
        ax[k].plot(xx, f_cos(xx), "k", label="f(x) = cos(2πx)")
        ax[k].plot(xx, g(xx), "--", label=ten)
        ax[k].plot(np.linspace(a, b, n), f_cos(np.linspace(a, b, n)), "o")
        ax[k].set_title(f"{ten}: sai số lớn nhất = {phay(emax, '.3g')}")
        ax[k].legend(loc="upper center")
        truc_phay(ax[k])
        print(f"T1  {ten:22s} max = {emax:.4g}")
        dong_t1.append((ten, emax, E))
    print("T1  chặn lý thuyết: PL π²/50 ≈ %.3g, kẹp π⁴/3000 ≈ %.3g" % (np.pi**2/50, np.pi**4/3000))
    chan = {"Tuyến tính từng khúc": np.pi**2 / 50, "Spline kẹp": np.pi**4 / 3000}
    with open(BANG / "T1.csv", "w", encoding="utf-8") as fo:
        fo.write("phuong_phap,sai_so_max,E,chan_ly_thuyet\n")
        for ten, emax, E in dong_t1:
            c = chan.get(ten)
            fo.write(f"{ten},{emax:.4g},{E:.4g},{'' if c is None else f'{c:.4g}'}\n")
    fig.tight_layout(); fig.savefig(HINH / "T1_cos_6_diem.png")

# ---------- T2: sai số theo n, log-log ----------
def t2():
    a, b = 0.0, 1.0
    ns = np.unique(np.logspace(np.log10(5), np.log10(1000), 25).astype(int))
    fig, ax = plt.subplots(figsize=(7, 6))
    for ten, pp in [("Tuyến tính từng khúc", pl), ("Spline tự nhiên", spline_natural),
                    ("Spline kẹp", spline_clamped)]:
        errs = [sai_so(f_cos, pp(f_cos, df_cos, a, b, n), a, b)[0] for n in ns]
        ax.loglog(ns, errs, "o-", ms=3, label=f"{ten} (bậc ≈ {phay(bac_hoi_tu(ns, errs), '.2f')})")
    nc = np.arange(3, 40)
    errs = [max(sai_so(f_cos, poly_cheb(f_cos, df_cos, a, b, n), a, b)[0], 1e-17) for n in nc]
    ax.loglog(nc, errs, "s-", ms=3, label="Chebyshev")
    ax.set_xlabel("số nút"); ax.set_ylabel("sai số lớn nhất"); ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=10); ax.grid(True, which="both", alpha=.3)
    ax.set_title("cos(2πx) trên [0, 1]: tốc độ hội tụ")
    fig.tight_layout(); fig.savefig(HINH / "T2_hoi_tu_loglog.png")

# ---------- T3: số điểm thực sự cần để sai số ≤ 1e-4 ----------
def t3(tol=1e-4):
    if not np.isfinite(tol) or tol <= 0:
        raise ValueError("Dung sai phải dương và hữu hạn")
    a, b = 0.0, 1.0
    fo = open(BANG / "T3.csv", "w", encoding="utf-8")
    fo.write("phuong_phap,so_diem_thuc_te,so_diem_ly_thuyet\n")
    n_cheb, bound = 2, np.pi**2 / 4
    while bound > tol:
        n_cheb += 1
        bound *= np.pi / (2 * n_cheb)
    for ten, pp, ly_thuyet in [
        ("Tuyến tính từng khúc", pl, 1 + int(np.ceil(np.pi / np.sqrt(2 * tol)))),
        ("Spline kẹp", spline_clamped, 1 + int(np.ceil((5 * np.pi**4 / (24 * tol))**0.25))),
        ("Chebyshev", poly_cheb, n_cheb),
    ]:
        n = 2
        while sai_so(f_cos, pp(f_cos, df_cos, a, b, n), a, b)[0] > tol:
            n += 1
        print(f"T3  {ten:22s} cần {n:5d} điểm (chặn lý thuyết: {ly_thuyet})")
        fo.write(f"{ten},{n},{ly_thuyet}\n")
    fo.close()

# ---------- T4: Runge, cách đều vs Chebyshev (Hình 5.5, 5.17) ----------
def t4(n=13):
    a, b = -1.0, 1.0
    xx = np.linspace(a, b, 2001)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(xx, f_runge(xx), "k", label="Hàm Runge 1/(1 + 25x²)")
    for ten, pp in [("Đa thức, nút cách đều", poly_equal), ("Đa thức, nút Chebyshev", poly_cheb)]:
        g = pp(f_runge, df_runge, a, b, n)
        ax.plot(xx, g(xx), "--", label=f"{ten} (sai tới {phay(sai_so(f_runge, g, a, b)[0], '.3g')})")
    ax.legend(loc="lower center", fontsize=10); ax.set_title(f"Hàm Runge, {n} nút"); truc_phay(ax)
    fig.tight_layout(); fig.savefig(HINH / "T4_runge.png")

# ---------- T5: Chebyshev vs spline (Hình 5.19, 5.21) ----------
def t5():
    ns = np.unique(np.logspace(np.log10(4), np.log10(1000), 30).astype(int))
    rows = []
    for ten_f, f, df, a, b in [("Runge", f_runge, df_runge, -1.0, 1.0),
                               ("tanh(100x-30)", f_tanh, df_tanh, 0.0, 1.0)]:
        fig, ax = plt.subplots(figsize=(7, 4.5))
        curves = []
        for ten, pp in [("Spline tự nhiên", spline_natural), ("Chebyshev", poly_cheb)]:
            E = [sai_so(f, pp(f, df, a, b, n), a, b)[1] for n in ns]
            curves.append(E)
            ax.loglog(ns, E, "o-", ms=3, label=ten)
        rows.extend((ten_f, *row) for row in zip(ns, *curves))
        ax.set_xlabel("số nút"); ax.set_ylabel("$E_1$ = ∫|f − g| dx"); ax.legend()
        ax.grid(True, which="both", alpha=.3); ax.set_title({"Runge": "Hàm Runge"}.get(ten_f, "tanh(100x − 30)"))
        fig.tight_layout(); fig.savefig(HINH / f"T5_{ten_f.split('(')[0]}.png")

    with (BANG / "T5.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["ham", "so_nut", "E_spline_tu_nhien", "E_chebyshev"])
        writer.writerows(rows)


# ---------- T6: hàm không trơn |x| làm mất bậc hội tụ ----------
def t6():
    a, b = -1.0, 1.0
    f = np.abs
    df = lambda x: np.sign(x)
    # chỉ lấy n chẵn: với n lẻ, x = 0 là một nút nên nội suy tuyến tính đúng tuyệt đối (sai số 0)
    ns = np.unique(2 * (np.logspace(np.log10(3), np.log10(500), 20).astype(int)))
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for ten, pp in [("Tuyến tính từng khúc", pl), ("Spline tự nhiên", spline_natural),
                    ("Chebyshev", poly_cheb)]:
        errs = [sai_so(f, pp(f, df, a, b, n), a, b)[0] for n in ns]
        ax.loglog(ns, errs, "o-", ms=3, label=f"{ten} (bậc ≈ {phay(bac_hoi_tu(ns, errs), '.2f')})")
    ax.set_xlabel("số nút"); ax.set_ylabel("sai số lớn nhất"); ax.legend(); ax.grid(True, which="both", alpha=.3)
    ax.set_title("f(x) = |x|: không trơn tại 0 nên bậc chỉ còn khoảng 1")
    fig.tight_layout(); fig.savefig(HINH / "T6_abs.png")

# ---------- T7: sai số theo vị trí x – spline tự nhiên vs kẹp (ĐL 5.6) ----------
def t7(n=21):
    a, b = 0.0, 1.0
    xx = np.linspace(a, b, 4001)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for ten, pp in [("Spline tự nhiên", spline_natural), ("Spline kẹp", spline_clamped)]:
        g = pp(f_cos, df_cos, a, b, n)
        error = np.abs(f_cos(xx) - g(xx))
        print(f"T7 {ten}: toàn miền {error.max():.6e}, giữa {error[(xx >= .25) & (xx <= .75)].max():.6e}")
        ax.semilogy(xx, error + 1e-17, label=ten)
    ax.set_xlabel("x"); ax.set_ylabel("|f(x) − s(x)|"); ax.set_ylim(1e-9, 1e-2)
    ax.legend(); ax.grid(True, which="both", alpha=.3)
    ax.set_title(f"cos(2πx), {n} nút: spline tự nhiên sai nhiều nhất ở hai đầu"); truc_phay(ax)
    fig.tight_layout(); fig.savefig(HINH / "T7_spline_vi_tri.png")

# ---------- T8: thời gian chạy theo n (kiểm chứng độ phức tạp) ----------
def _do(fn, lap=3):
    best = 1e9
    for _ in range(lap):
        t = time.perf_counter(); fn(); best = min(best, time.perf_counter() - t)
    return best

def t8(m=1000):
    """Dựng + tính tại m điểm. Lý thuyết (n nút):
       Lagrange trực tiếp O(n²) mỗi điểm → O(m n²); barycentric: trọng số O(n²) + O(m n);
       barycentric Chebyshev: trọng số O(n) + O(m n); spline: O(n) + O(m log n); tuyến tính: O(m log n)."""
    a, b = -1.0, 1.0
    xx = np.linspace(a, b, m)
    ns = np.unique(np.logspace(1, np.log10(4000), 14).astype(int))
    pp = {
        "Lagrange trực tiếp": lambda x, y: lagrange_eval(x, y, xx),
        "Barycentric (trọng số O(n²))": lambda x, y: bary_eval(x, y, bary_weights(x), xx),
        "Barycentric Chebyshev (trọng số O(n))": lambda x, y: bary_eval(x, y, bary_weights_cheb(len(x)), xx),
        "Spline bậc ba (scipy)": lambda x, y: CubicSpline(np.sort(x), y[np.argsort(x)])(xx),
        "Tuyến tính (numpy)": lambda x, y: np.interp(xx, np.sort(x), y[np.argsort(x)]),
    }
    kq = {k: [] for k in pp}
    fo = open(BANG / "T8.csv", "w", encoding="utf-8")
    fo.write("n," + ",".join(pp) + "\n")
    for n in ns:
        x = chebyshev_points(a, b, n); y = f_runge(x)
        dong = []
        for k, fn in pp.items():
            if k == "Lagrange trực tiếp" and n > 600:      # quá chậm, bỏ
                kq[k].append(np.nan); dong.append(""); continue
            t = _do(lambda: fn(x, y)); kq[k].append(t); dong.append(f"{t:.3e}")
        fo.write(f"{n}," + ",".join(dong) + "\n")
    fo.close()
    fig, ax = plt.subplots(figsize=(7, 5.5))
    for k, v in kq.items():
        v = np.array(v); ok = ~np.isnan(v)
        sl = np.polyfit(np.log(ns[ok][-5:]), np.log(v[ok][-5:]), 1)[0]
        ax.loglog(ns[ok], v[ok], "o-", ms=3, label=f"{k} (độ dốc ≈ {sl:.1f})")
        print(f"T8  {k:40s} độ dốc cuối ≈ {sl:.2f}")
    ax.set_xlabel("số nút"); ax.set_ylabel(f"thời gian dựng + tính {m} điểm (giây)")
    ax.grid(True, which="both", alpha=.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=1, fontsize=10)
    ax.set_title("Thời gian chạy theo số nút")
    fig.tight_layout(); fig.savefig(HINH / "T8_thoi_gian.png")

# ---------- T9: đồ thị q_{n+1}(x) = Π(x − x_i), nút cách đều vs Chebyshev (ĐL 5.2, 5.9) ----------
def _q(nut, xx):
    """q_{n+1}(xx) = Π_i (xx − x_i): thừa số của sai số chỉ phụ thuộc vị trí nút."""
    return np.prod(xx[:, None] - np.asarray(nut)[None, :], axis=1)


def t9(so_nut=13):
    a, b = -1.0, 1.0
    xx = np.linspace(a, b, 4001)
    deu = np.linspace(a, b, so_nut)
    cheb = chebyshev_points(a, b, so_nut)
    q_deu, q_cheb = _q(deu, xx), _q(cheb, xx)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8))
    ax1.plot(xx, q_deu, label=f"Nút cách đều (max = {np.abs(q_deu).max():.2e})")
    ax1.plot(xx, q_cheb, label=f"Nút Chebyshev (max = {np.abs(q_cheb).max():.2e})")
    ax1.plot(deu, 0 * deu, "o", ms=4, color="C0"); ax1.plot(cheb, 0 * cheb, "s", ms=4, color="C1")
    ax1.axhline(2.0 ** (1 - so_nut), color="k", ls=":", lw=1)
    ax1.axhline(-2.0 ** (1 - so_nut), color="k", ls=":", lw=1, label=r"$\pm 2^{-n}$ (cực tiểu, ĐL 5.9)")
    ax1.set_title(f"$q_{{n+1}}(x)$ với {so_nut} nút trên [−1, 1]"); ax1.set_xlabel("x"); ax1.legend(fontsize=10)
    # bên phải: max|q| theo số nút, thang log
    ns = np.arange(2, 41)
    m_deu = [np.abs(_q(np.linspace(a, b, k), xx)).max() for k in ns]
    m_cheb = [np.abs(_q(chebyshev_points(a, b, k), xx)).max() for k in ns]
    ax2.semilogy(ns, m_deu, "o-", ms=3, label="Nút cách đều")
    ax2.semilogy(ns, m_cheb, "s-", ms=3, label="Nút Chebyshev")
    ax2.semilogy(ns, 2.0 ** (1 - ns), "k:", label=r"$2^{-n}$")
    ax2.set_xlabel("số nút"); ax2.set_title(r"$\|q_{n+1}\|_\infty$ theo số nút"); ax2.legend()
    fig.tight_layout(); fig.savefig(HINH / "T9_q_n1.png")
    # tỉ số max|q| sát biên / ở khúc giữa (báo cáo mục Runge dẫn số này)
    giua = np.abs(xx) <= (b - a) / (so_nut - 1) / 2 + 1e-12
    print(f"T9  {so_nut} nút: max|q| cách đều = {np.abs(q_deu).max():.3e}, Chebyshev = {np.abs(q_cheb).max():.3e} "
          f"(= 2^-n: {2.0**(1-so_nut):.3e}); cách đều biên/giữa = {np.abs(q_deu).max()/np.abs(q_deu[giua]).max():.0f} lần")
    with open(BANG / "T9.csv", "w") as f:
        f.write("so_nut,max_q_cach_deu,max_q_chebyshev,2^-n\n")
        for k, u, v in zip(ns, m_deu, m_cheb):
            f.write(f"{k},{u:.6e},{v:.6e},{2.0**(1-k):.6e}\n")

# ---------- T10: dữ liệu thật – Khí quyển chuẩn Hoa Kỳ 1976 (xem khi_quyen.py) ----------
def t10a():
    """Tầng đối lưu 0–11 km: ρ(H) trơn (giải tích) trong một tầng → kiểm chứng các bậc hội tụ."""
    a, b = 0.0, 11000.0
    xx = np.linspace(a, b, 20001); ref = mat_do(xx)
    sai = lambda g: np.max(np.abs(g(xx) - ref) / ref)           # sai số tương đối lớn nhất
    ns = np.unique(np.logspace(np.log10(5), np.log10(400), 16).astype(int))
    pp = {"Tuyến tính từng khúc": [], "Spline tự nhiên": [], "Spline kẹp": [], "Chebyshev": []}
    da, db = dao_ham_mat_do(a, 0), dao_ham_mat_do(b, 0)
    for n in ns:
        x = np.linspace(a, b, n); y = mat_do(x)
        pp["Tuyến tính từng khúc"].append(sai(lambda t: np.interp(t, x, y)))
        pp["Spline tự nhiên"].append(sai(CubicSpline(x, y, bc_type="natural")))
        pp["Spline kẹp"].append(sai(CubicSpline(x, y, bc_type=((1, da), (1, db)))))
        xc = chebyshev_points(a, b, n)
        pp["Chebyshev"].append(max(sai(lambda t: bary_eval(xc, mat_do(xc), bary_weights_cheb(n), t)), 1e-17))
    fig, ax = plt.subplots(figsize=(7, 5.5))
    fo = open(BANG / "T10a.csv", "w", encoding="utf-8"); fo.write("phuong_phap,bac_do_duoc\n")
    for k, v in pp.items():
        if k == "Chebyshev":
            ax.loglog(ns, v, "s-", ms=3, label=k); fo.write(f"{k},\n")
        else:
            bac = bac_hoi_tu(ns, v); ax.loglog(ns, v, "o-", ms=3, label=f"{k} (bậc ≈ {bac:.2f})")
            fo.write(f"{k},{bac:.2f}\n"); print(f"T10a {k:22s} bậc ≈ {bac:.2f}")
    fo.close()
    ax.set_xlabel("số nút"); ax.set_ylabel("sai số tương đối lớn nhất của ρ")
    ax.grid(True, which="both", alpha=.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2, fontsize=10)
    ax.set_title("Mật độ không khí, tầng đối lưu 0–11 km")
    fig.tight_layout(); fig.savefig(HINH / "T10a_tang_doi_luu.png")


def _spline_tung_tang(x, xx, f):
    """Spline riêng trên từng tầng: mép tầng luôn được thêm làm nút, không spline nào đi qua chỗ gãy."""
    g = np.empty_like(xx)
    for k in range(len(H_B) - 1):
        lo, hi = H_B[k], min(H_B[k + 1], xx.max())
        if lo >= xx.max(): break
        m = (xx >= lo) & (xx <= hi)
        xk = np.union1d(x[(x >= lo) & (x <= hi)], [lo, hi])
        g[m] = CubicSpline(xk, f(xk))(xx[m])
    return g


def t10b(b=80000.0):
    """Bảng tra 0–80 km với bước h: chỗ gãy ở mép tầng (11, 20, 32, 47, 51, 71 km) làm hỏng spline."""
    a = 0.0
    xx = np.linspace(a, b, 80001); rho = mat_do(xx); T = nhiet_do(xx)
    log_rho = lambda H: np.log(mat_do(H))
    fo = open(BANG / "T10b.csv", "w", encoding="utf-8")
    fo.write("buoc_km,so_nut,rho_tuyen_tinh,rho_spline,ln_rho_tuyen_tinh,ln_rho_spline,ln_rho_spline_tung_tang,T_tuyen_tinh_K,T_spline_K\n")
    rows = []
    for hkm in (4, 2, 1, 0.5):
        x = np.append(np.arange(a, b, hkm * 1000), b); y = mat_do(x)
        r = lambda g: np.max(np.abs(g - rho) / rho)
        # B và C dùng đúng cùng tập nút, kể cả mép tầng ngoài lưới đều.
        z = np.union1d(x, H_B[(H_B >= a) & (H_B <= b)])
        ea = r(np.exp(CubicSpline(x, np.log(y))(xx)))
        global_augmented = np.exp(CubicSpline(z, log_rho(z))(xx))
        eb = r(global_augmented)
        segmented = np.exp(_spline_tung_tang(z, xx, log_rho))
        ec = r(segmented)
        if hkm == 1 and b == 80000:
            point = 10500
            print("T10b 10,5 km (mô hình, tuyến tính, A=B, C):",
                  rho[point], np.interp(point, x, y),
                  global_augmented[point],
                  segmented[point])
        rows.append((hkm, len(x), len(z), ea, eb, ec, ea / eb, eb / ec, ea / ec))
        dong = [r(np.interp(xx, x, y)), r(CubicSpline(x, y)(xx)),
                r(np.exp(np.interp(xx, x, np.log(y)))), ea, ec,
                np.max(np.abs(np.interp(xx, x, nhiet_do(x)) - T)), np.max(np.abs(CubicSpline(x, nhiet_do(x))(xx) - T))]
        fo.write(f"{hkm},{len(x)}," + ",".join(f"{v:.2e}" for v in dong) + "\n")
        print(f"T10b h={hkm} km: " + "  ".join(f"{v:.1e}" for v in dong))
    fo.close()
    # Giữ cấu trúc T10b.csv cho website. Tỷ số dùng giá trị chưa làm tròn.
    with (BANG / "T10b_ABC.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["buoc_km", "N_A", "N_BC", "A", "B", "C", "A_B", "B_C", "A_C"])
        writer.writerows(rows)
    fig, ax = plt.subplots(figsize=(8, 4.8))
    labels = ["A · Lưới đều, toàn miền", "B · Thêm mép tầng, toàn miền",
              "C · Cùng nút với B, từng tầng"]
    for i, (name, style) in enumerate(zip(labels, ["o-", "s--", "^-"])):
        ax.semilogy([str(row[0]) for row in rows], [row[3+i] for row in rows],
                    style, label=name, ms=9-i, markerfacecolor="none" if i == 0 else None)
    ax.set_xlabel("Bước lưới ban đầu (km)")
    ax.set_ylabel("Sai số tương đối lớn nhất của ρ")
    ax.grid(True, which="both", alpha=.25)
    ax.legend(loc="lower left", fontsize=10)
    ax.set_title("Nội suy ln ρ trên 0–80 km")
    fig.tight_layout()
    fig.savefig(HINH / "T10b_ABC.png")
    # hình: sai số theo độ cao, bảng bước 1 km
    x = np.append(np.arange(a, b, 1000.0), b)
    e1 = np.abs(np.exp(CubicSpline(x, np.log(mat_do(x)))(xx)) - rho) / rho
    e2 = np.abs(np.exp(_spline_tung_tang(x, xx, log_rho)) - rho) / rho
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.semilogy(xx / 1000, e1 + 1e-17, lw=1, label="Spline ln ρ trên cả dải 0–80 km")
    ax.semilogy(xx / 1000, e2 + 1e-17, lw=1, label="Spline ln ρ riêng từng tầng")
    for hb in H_B[1:-1]:
        ax.axvline(hb / 1000, color="gray", ls="--", lw=.8)
    ax.set_ylim(1e-12, 1e-1); ax.set_xlabel("độ cao địa thế vị H (km)"); ax.set_ylabel("sai số tương đối của ρ")
    ax.legend(fontsize=10, loc="upper left"); ax.grid(True, which="both", alpha=.3)
    ax.set_title("Bảng tra bước 1 km: sai số dồn về mép các tầng (nét đứt)")
    fig.tight_layout(); fig.savefig(HINH / "T10b_theo_do_cao.png")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, help="Thư mục riêng cho bang/ và hinh/")
    args = parser.parse_args()
    if args.output:
        HINH, BANG = args.output / "hinh", args.output / "bang"
    for directory in (HINH, BANG):
        directory.mkdir(parents=True, exist_ok=True)
    np.random.seed(0)  # Cố định thứ tự nhân khi SciPy dùng bộ sinh số ngẫu nhiên mặc định.
    t0_kiem_tra_loi(); t1(); t2(); t3(); t4(); t5(); t6(); t7(); t8(); t9(); t10a(); t10b()
    print("Đã lưu hình vào", HINH)
