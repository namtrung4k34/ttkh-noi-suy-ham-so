"""Mười hình minh họa bổ sung cho báo cáo: hàm cơ sở Lagrange, hiện tượng Runge, định lý cực tiểu, trọng số
Chebyshev, chi phí, độ uốn, ba cách nối, ảnh hưởng biên, mép tầng và Phụ lục A.2.

Mọi đường cong đều tính từ công thức thật, không vẽ phỏng và không chạy lại benchmark.
Chạy:  python3 minh_hoa_bo_sung.py --output lan-do-01   (bỏ --output thì ghi vào code/hinh/)
"""
import argparse
from math import atan, exp, log
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from khi_quyen import G0, H_B, L_B, M0, R_STAR, mat_do, nhiet_do
from thi_nghiem import f_cos, f_runge, df_cos, df_runge, pl, poly_equal, spline_clamped, spline_natural

HINH = Path(__file__).with_name("hinh")

# Cùng bảng màu với minh_hoa_bao_cao.py.
DEN, XAM, NHAT = "#17344b", "#6f6f6f", "#d9d9d9"
XANH, CAM, CAM_NHAT, LUC = "#1262a3", "#d45725", "#efb59c", "#00875f"
KIEU = {"font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 9.5, "axes.labelsize": 9,
        "legend.fontsize": 8.5, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "axes.edgecolor": XAM, "axes.linewidth": .7, "axes.titlepad": 7,
        "axes.spines.top": False, "axes.spines.right": False,
        "xtick.color": DEN, "ytick.color": DEN, "lines.linewidth": 1.6, "savefig.dpi": 300,
        "mathtext.fontset": "dejavusans"}
NUT = dict(marker="o", ls="none", ms=6, mec="white", mew=1.1, zorder=5)


def luu(fig, ten):
    fig.savefig(HINH / ten)
    plt.close(fig)
    print("Đã lưu", ten)


def so(v, k=3):
    """Số thập phân viết theo kiểu Việt Nam (dấu phẩy)."""
    return f"{v:.{k}g}".replace(".", ",")


# ---------- hàm cơ sở Lagrange với ba nút ----------
def lagrange():
    x = np.array([0., 1., 2.]); y = np.array([1., 3., 2.]); u = np.linspace(-.12, 2.12, 600)
    co_so = [np.prod([(u - x[j]) / (x[i] - x[j]) for j in range(3) if j != i], axis=0) for i in range(3)]
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.3)); fig.subplots_adjust(left=.05, right=.965, top=.87, bottom=.12, wspace=.22)
    mau = (XANH, CAM, LUC)
    for i in range(3):
        a.plot(u, co_so[i], color=mau[i]); a.plot([x[i]], [1], color=mau[i], **NUT)
        b.plot(u, y[i] * co_so[i], color=mau[i], lw=1.1, ls=(0, (5, 2)))
    for t, xy in zip((r"$\ell_1$", r"$\ell_2$", r"$\ell_3$"), ((.13, .93), (1.0, 1.13), (1.87, .93))): a.text(*xy, t, ha="center", fontsize=10)
    a.plot(x, 0 * x, ls="none", marker="o", ms=4, color=DEN, zorder=6)
    b.plot(u, sum(y[i] * co_so[i] for i in range(3)), color=DEN, lw=2.1); b.plot(x, y, color=DEN, **NUT)
    b.text(1.28, 3.28, "$p_2$", fontsize=10); b.text(.62, 1.62, r"$y_2\ell_2$"); b.text(.48, .52, r"$y_1\ell_1$"); b.text(1.52, 1.0, r"$y_3\ell_3$", ha="right")
    a.set_title("Ba hàm cơ sở"); b.set_title(r"$p_2=y_1\ell_1+y_2\ell_2+y_3\ell_3$")
    a.set_ylim(-.25, 1.32); b.set_ylim(-.6, 3.75)
    for c, ty in ((a, [0, 1]), (b, [0, 1, 2, 3])):
        c.axhline(0, color=XAM, lw=.7, zorder=0); c.set_xticks(x, ["$x_1$", "$x_2$", "$x_3$"]); c.set_yticks(ty)
    luu(fig, "minh_hoa_lagrange.png")


# ---------- định lý cực tiểu: đếm dấu tại các đỉnh ----------
def cuc_tieu_chuan(k=4):
    fig, a = plt.subplots(figsize=(6.3, 2.45)); fig.subplots_adjust(left=.075, right=.665, top=.99, bottom=.09)
    th = np.linspace(0, np.pi, 1441); tj = np.cos(np.arange(k + 1) * np.pi / k); r = .72
    a.axhspan(-r, r, color=NHAT, alpha=.55, lw=0); a.axhline(0, color=XAM, lw=.7)
    for s in (1, -1): a.axhline(s, color=XAM, lw=.9, ls=(0, (6, 4)))
    a.plot(np.cos(th), np.cos(k * th), color=CAM); a.plot(tj, np.cos(k * np.arccos(tj)), color=CAM, **NUT)
    for j, x in enumerate(tj):
        s = (-1) ** j
        a.annotate("", (x, s * .93), (x, s * r), arrowprops=dict(arrowstyle="-|>", color=DEN, lw=1.1, shrinkA=0, shrinkB=0, mutation_scale=9))
        a.text(x, s * 1.27, "$D>0$" if s > 0 else "$D<0$", ha="center", va="center", fontsize=9)
    a.set_ylim(-1.5, 1.5); a.set_xlim(-1.13, 1.13); a.set_yticks([1, 0, -1], ["$2^{-n}$", "0", "$-2^{-n}$"])
    a.set_xticks(tj, [rf"$\bar{{z}}_{j}$" for j in range(k + 1)]); a.tick_params(length=0)
    for s in ("left", "bottom"): a.spines[s].set_visible(False)
    kw = dict(transform=a.transAxes, fontsize=9, va="center", linespacing=1.35)
    a.text(1.03, .87, r"Đường cam: $\widetilde{T}_{n+1}$ với $n=3$", **kw)
    a.text(1.03, .61, "Dải xám: nơi chứa đồ thị $Q$\nnếu $Q$ có chuẩn nhỏ hơn", **kw)
    a.text(1.03, .27, "$D$ đổi dấu 4 lần nên có\nít nhất 4 nghiệm, trong khi\nbậc của $D$ không quá 3", **kw)
    luu(fig, "minh_hoa_cuc_tieu.png")


# ---------- nút và trọng số Chebyshev trên nửa đường tròn ----------
def trong_so(N=7):
    th = (2 * np.arange(1, N + 1) - 1) * np.pi / (2 * N); g = np.linspace(0, np.pi, 300)
    fig, a = plt.subplots(figsize=(6.3, 2.15)); fig.subplots_adjust(left=.01, right=.60, top=.99, bottom=.10)
    a.plot(np.cos(g), np.sin(g), color=XAM, lw=1.1); a.plot([-1.06, 1.06], [0, 0], color=XAM, lw=.8)
    for i, t in enumerate(th, 1):
        m = XANH if i % 2 == 0 else CAM
        a.plot([np.cos(t)] * 2, [0, np.sin(t)], color=m, lw=3, solid_capstyle="butt")
        a.plot([np.cos(t)], [0], marker="o", ls="none", ms=5, color=DEN, zorder=6); a.text(np.cos(t), -.13, f"$z_{i}$", ha="center", fontsize=9)
    a.set_aspect("equal"); a.axis("off"); a.set_ylim(-.2, 1.05)
    kw = dict(transform=a.transAxes, va="center", fontsize=9, linespacing=1.35, clip_on=False)
    a.text(1.05, .86, r"Hoành độ $z_i=\cos\theta_i$: nút", **kw); a.text(1.05, .68, r"Độ dài thanh $\sin\theta_i=|\widetilde{w}_i|$: trọng số", **kw)
    for y, m, s in ((.46, XANH, r"$\widetilde{w}_i>0$ ($i$ chẵn)"), (.30, CAM, r"$\widetilde{w}_i<0$ ($i$ lẻ)")):
        a.plot([1.05, 1.11], [y, y], transform=a.transAxes, color=m, lw=3, clip_on=False, solid_capstyle="butt"); a.text(1.14, y, s, **kw)
    luu(fig, "minh_hoa_trong_so.png")


# ---------- độ uốn J của hai spline qua cùng sáu nút ----------
def do_uon(n=6):
    u = np.linspace(0, 1, n); t = np.linspace(0, 1, 2001)
    fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.2), sharey=True); fig.subplots_adjust(left=.10, right=.985, top=.87, bottom=.17, wspace=.10)
    for a, ten, pp, m in ((ax[0], "Spline tự nhiên", spline_natural, XANH), (ax[1], "Spline kẹp", spline_clamped, CAM)):
        s = pp(f_cos, df_cos, 0, 1, n); m2 = s(u, 2); J = np.sum(np.diff(u) * (m2[1:]**2 + m2[1:]*m2[:-1] + m2[:-1]**2) / 3)
        a.fill_between(t, s(t, 2) ** 2, color=m, alpha=.16, lw=0); a.plot(t, s(t, 2) ** 2, color=m); a.set_title(ten)
        a.text(.5, .87, f"diện tích $J(s)\\approx{J:.0f}$", transform=a.transAxes, ha="center", fontsize=9)
        a.set_xticks([0, .5, 1], ["0", "0,5", "1"]); a.set_xlabel("$x$", labelpad=1); print(ten, "J =", round(J, 1))
    ax[0].set_ylabel("$(s'')^2$"); ax[0].set_ylim(0, 2400)
    luu(fig, "minh_hoa_do_uon.png")


# ---------- thêm nút cách đều trên hàm Runge ----------
def runge():
    fig, ax = plt.subplots(1, 3, figsize=(6.3, 2.15))
    fig.subplots_adjust(left=.065, right=.995, top=.80, bottom=.13, wspace=.27)
    t = np.linspace(-1, 1, 20001)
    for a, n in zip(ax, (5, 13, 21)):
        g = poly_equal(f_runge, df_runge, -1, 1, n)(t); e = np.abs(g - f_runge(t))
        a.plot(t, f_runge(t), color=DEN, lw=1.3, label="hàm Runge $f$")
        a.plot(t, g, color=CAM, lw=1.4, label="đa thức nội suy")
        u = np.linspace(-1, 1, n)
        a.plot(u, f_runge(u), color=CAM, **{**NUT, "ms": 4.5 if n < 21 else 3.4, "mew": .8 if n < 21 else .5})
        a.set_title(f"{n} nút, sai tới {so(e.max(), 3 if n > 5 else 2)}")
        a.set_xticks([-1, 0, 1]); a.margins(x=.03)
        a.set_yticks({5: [0, .5, 1], 13: [-3, -2, -1, 0, 1], 21: [-60, -40, -20, 0]}[n],
                     {5: ["0", "0,5", "1"], 13: ["−3", "−2", "−1", "0", "1"], 21: ["−60", "−40", "−20", "0"]}[n])
        print(f"{n} nút: sai số lớn nhất {e.max():.4g} tại |x| = {abs(t[e.argmax()]):.3f}, "
              f"|x| < 0,2: {e[np.abs(t) < .2].max():.2g}")
    h, l = ax[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(.53, 1.02))
    luu(fig, "minh_hoa_runge.png")


# ---------- đếm phép nhân của Lagrange trực tiếp và barycentric ----------
def chi_phi(N=8, m=3):
    fig, a = plt.subplots(figsize=(6.3, 1.72))
    fig.subplots_adjust(left=.005, right=.995, top=1, bottom=0)
    o, khe = .085, .014                                          # cạnh ô và khe hở
    def luoi(x0, y0, mau, cheo=True):
        for i in range(N):
            for j in range(N):
                if i == j and cheo: continue
                a.add_patch(plt.Rectangle((x0 + j * o, y0 - (i + 1) * o), o - khe, o - khe, color=mau, lw=0))
    def hang(x0, y0, mau):
        for j in range(N):
            a.add_patch(plt.Rectangle((x0 + j * o, y0 - o), o - khe, o - khe, color=mau, lw=0))
    W = N * o
    a.text(0, 1.10, "Lagrange trực tiếp", fontsize=9.5, weight="bold")
    for k in range(m):
        luoi(k * (W + .16), .84, XANH)
        a.text(k * (W + .16) + W / 2, .90, f"điểm $x^{{({k+1})}}$", ha="center", fontsize=9)
    x1 = m * (W + .16) + .22
    a.plot([x1 - .16] * 2, [-.06, 1.18], color=NHAT, lw=1)
    a.text(x1, 1.10, "Barycentric", fontsize=9.5, weight="bold")
    luoi(x1, .84, CAM); a.text(x1 + W / 2, .90, "tính $w_i$, một lần", ha="center", fontsize=9)
    x2 = x1 + W + .24
    for k in range(m):
        y = .84 - k * .235
        hang(x2, y, XANH); a.text(x2 + W + .05, y - o / 2, f"$x^{{({k+1})}}$", va="center", fontsize=9)
    a.text(x2 + W / 2, .90, "từng điểm", ha="center", fontsize=9)
    a.text(0, .015, f"Mỗi ô là một thừa số. Mỗi điểm cần $(n+1)\\,n={N*(N-1)}$ ô.", fontsize=9)
    a.text(x1, .015, f"Mỗi điểm mới chỉ cần $n+1={N}$ số hạng.", fontsize=9)
    a.set_xlim(-.03, x2 + W + .22); a.set_ylim(-.06, 1.21); a.set_aspect("equal"); a.axis("off")
    luu(fig, "minh_hoa_chi_phi.png")


# ---------- ba cách nối qua cùng sáu nút (số liệu T1) ----------
def ba_cach_noi(n=6):
    fig, ax = plt.subplots(2, 3, figsize=(6.3, 3.05), sharex=True, sharey="row",
                           gridspec_kw=dict(height_ratios=[1.25, 1]))
    fig.subplots_adjust(left=.095, right=.995, top=.86, bottom=.105, wspace=.10, hspace=.16)
    t = np.linspace(0, 1, 10001); u = np.linspace(0, 1, n)
    for a, (ten, pp) in zip(ax.T, [("Tuyến tính từng khúc", pl), ("Spline tự nhiên", spline_natural),
                                   ("Spline kẹp", spline_clamped)]):
        g = pp(f_cos, df_cos, 0, 1, n)(t); e = np.abs(g - f_cos(t))
        a[0].plot(t, f_cos(t), color=DEN, lw=1.2, label=r"$f(x)=\cos 2\pi x$")
        a[0].plot(t, g, color=CAM, lw=1.5, ls=(0, (5, 2)), label="hàm nội suy")
        a[0].plot(u, f_cos(u), color=CAM, **{**NUT, "ms": 5}); a[0].set_title(ten)
        a[1].fill_between(t, e, color=CAM, alpha=.13, lw=0); a[1].plot(t, e, color=CAM, lw=1.3)
        k = e.argmax()
        a[1].text(.5, .86, f"lớn nhất {so(e[k])}", transform=a[1].transAxes, ha="center", fontsize=8.5)
        print(f"{ten}: {e.max():.4g} tại x = {t[k]:.3f}")
        if pp is not pl:                                         # J = tích phân (s'')², s'' tuyến tính từng khúc
            m2 = pp(f_cos, df_cos, 0, 1, n)(u, 2)
            print(f"{ten}: J = {np.sum(np.diff(u) * (m2[1:]**2 + m2[1:]*m2[:-1] + m2[:-1]**2) / 3):.1f}")
    ax[0, 0].set_ylabel("giá trị"); ax[1, 0].set_ylabel("sai số"); ax[1, 0].set_ylim(0, .235)
    ax[1, 0].set_yticks([0, .1, .2], ["0", "0,1", "0,2"]); ax[0, 0].set_yticks([-1, 0, 1])
    for a in ax[1]: a.set_xticks([0, .5, 1], ["0", "0,5", "1"])
    h, l = ax[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(.54, 1.02))
    luu(fig, "minh_hoa_ba_cach_noi.png")


# ---------- mép tầng khí quyển và ba phương án A, B, C ----------
def mep_tang(buoc=4.0):
    H = np.linspace(0, 80, 8001); T = nhiet_do(H * 1000)
    k = np.clip(np.searchsorted(H_B, H * 1000, side="right") - 1, 0, 6)
    dln = (-G0 * M0 / (R_STAR * T) - L_B[k] / T) * 1000          # theo km
    fig = plt.figure(figsize=(6.3, 3.75))
    gs = fig.add_gridspec(2, 3, height_ratios=[1.55, 1], left=.075, right=.985, top=.93, bottom=.10, wspace=.30, hspace=.42)
    ax = [fig.add_subplot(gs[0, j]) for j in range(3)]
    mep = H_B[1:7] / 1000
    ax[0].plot(H, T, color=XANH); ax[0].set_title("Nhiệt độ $T$ (K)")
    ax[1].plot(H, np.log(mat_do(H * 1000)), color=XANH); ax[1].set_title(r"$\ln\rho$: nhìn như trơn")
    for lo, hi in zip(np.r_[0, mep], np.r_[mep, 80]):
        i = (H >= lo) & (H < hi); ax[2].plot(H[i], dln[i], color=XANH)
    ax[2].set_title(r"$(\ln\rho)'$: có bước nhảy")
    ax[1].set_yticks([0, -5, -10], ["0", "−5", "−10"]); ax[2].set_yticks([-.16, -.13, -.10], ["−0,16", "−0,13", "−0,10"])
    ax[2].set_ylim(-.172, -.092); ax[0].set_yticks([200, 240, 280])
    for a in ax:
        for v in mep: a.axvline(v, color=NHAT, lw=.9, zorder=0)
        a.set_xticks([0, 20, 40, 60, 80]); a.set_xlim(0, 80); a.set_xlabel("độ cao (km)", labelpad=1)
    b = fig.add_subplot(gs[1, :])
    X = np.arange(0, 80 + buoc, buoc); Z = np.union1d(X, mep)
    for v in mep: b.axvline(v, color=NHAT, lw=.9, zorder=0)
    dong = [(2, X, None), (1, Z, None), (0, Z, np.r_[0, mep, 80])]
    for y, nut, cat in dong:
        if cat is None:
            b.plot([0, 80], [y, y], color=XANH, lw=1.6)
        else:
            for j, (lo, hi) in enumerate(zip(cat[:-1], cat[1:])):    # hai sắc cam xen kẽ: mỗi đoạn một spline
                b.plot([lo, hi], [y, y], color=CAM if j % 2 == 0 else CAM_NHAT, lw=4.5, solid_capstyle="butt")
        b.plot(nut, 0 * nut + y, marker="o", ls="none", ms=4, color=DEN, zorder=5)
        them = np.setdiff1d(nut, X)
        if len(them): b.plot(them, 0 * them + y, marker="o", ls="none", ms=6.5, mfc="white", mec=DEN, mew=1.1, zorder=6)
    b.set_yticks([2, 1, 0], [f"A: {len(X)} nút, một spline", f"B: {len(Z)} nút, một spline", f"C: {len(Z)} nút, {len(mep)+1} spline"])
    b.set_ylim(-.55, 2.55); b.set_xlim(-1, 81); b.set_xticks([0, 11, 20, 32, 47, 51, 71, 80]); b.tick_params(axis="y", length=0)
    b.spines["left"].set_visible(False); b.set_xlabel("độ cao (km), các vạch xám là mép tầng", labelpad=1)
    pos = b.get_position(); b.set_position([.245, pos.y0, .985 - .245, pos.height])
    luu(fig, "minh_hoa_mep_tang.png")


# ---------- vì sao sai số trên lưới đều phân kỳ (Phụ lục A.2) ----------
def phan_ky(M=20):
    d = 1 / 5; m = np.arange(2, M + 1)
    W = lambda z, k: np.abs(z * np.prod([z - (j / k) ** 2 for j in range(1, k + 1)]))
    tu = np.array([W((1 - 1 / (2 * k)) ** 2, k) for k in m]); mau = np.array([W(-d * d, k) for k in m])
    loi = tu / mau / (1 + 25 * (1 - 1 / (2 * m)) ** 2)
    for k in (2, 6, 10):                                         # đối chiếu với nội suy thật
        v = 1 - 1 / (2 * k); that = abs(f_runge(v) - float(poly_equal(f_runge, df_runge, -1, 1, 2 * k + 1)(v)))
        assert abs(that / loi[k - 2] - 1) < 1e-9
        print(f"m = {k} ({2*k+1} nút): sai số tại trung điểm khoảng cuối = {that:.4g}")
    ht, hm = exp(2 * log(2) - 2), exp(log(1 + d * d) - 2 + 2 * d * atan(1 / d))
    print(f"mỗi bước m: tử ×{ht:.4f}, mẫu ×{hm:.4f}, thương ×{ht/hm:.4f}")
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.35))
    fig.subplots_adjust(left=.09, right=.985, top=.88, bottom=.19, wspace=.26)
    a.semilogy(m, tu, "o-", color=XANH, ms=4, lw=1.3)
    a.semilogy(m, mau, "s-", color=CAM, ms=3.8, lw=1.3)
    a.set_title("Tử số và mẫu số cùng giảm"); a.set_ylim(1e-14, 8)
    a.text(20.3, 9e-5, "tử số: còn khoảng\n0,54 lần mỗi bước", ha="right", va="bottom", fontsize=8.5, linespacing=1.3)
    a.text(1.8, 2.5e-13, "mẫu số: còn khoảng\n0,24 lần mỗi bước", ha="left", va="bottom", fontsize=8.5, linespacing=1.3)
    b.semilogy(m, loi, "o-", color=XANH, ms=4, lw=1.3); b.set_title(r"Sai số tại $\xi_M$ tăng")
    b.text(11.4, 2.2, "gấp khoảng 2,2 lần\nmỗi bước", ha="left", va="bottom", fontsize=8.5, linespacing=1.3)
    for c in (a, b):
        c.set_xlabel("$M$ (số nút là $2M+1$)"); c.set_xticks([2, 5, 10, 15, 20]); c.minorticks_off()
        c.grid(True, axis="y", color="#ececec", lw=.7); c.set_axisbelow(True)
    a.set_yticks([1e-12, 1e-8, 1e-4, 1]); b.set_yticks([1, 1e2, 1e4])
    luu(fig, "minh_hoa_phan_ky.png")


# ---------- sai lệch biên của spline tự nhiên tắt dần theo từng nút ----------
def tat_dan(n=21):
    x = np.linspace(0, 1, n)
    A = spline_natural(f_cos, df_cos, 0, 1, n)(x, 2) - spline_clamped(f_cos, df_cos, 0, 1, n)(x, 2)
    q = 2 - 3 ** .5
    fig, a = plt.subplots(figsize=(6.3, 2.35))
    fig.subplots_adjust(left=.105, right=.70, top=.95, bottom=.19)
    i = np.arange(1, n + 1); duong = A > 0
    ly = np.abs(A[0]) * q ** (np.minimum(i, n + 1 - i) - 1)
    a.semilogy(i, ly, color=XAM, lw=1, ls=(0, (6, 4)))
    a.plot(i[duong], np.abs(A[duong]), color=XANH, **NUT)
    a.plot(i[~duong], np.abs(A[~duong]), color=CAM, marker="s", ls="none", ms=5.5, mec="white", mew=1.1, zorder=5)
    a.set_xticks([1, 6, 11, 16, 21]); a.set_xlabel("số thứ tự nút $i$"); a.set_ylabel(r"$|\delta_i|$")
    a.set_ylim(3e-5, 2e2); a.set_yticks([1e-4, 1e-2, 1, 100]); a.minorticks_off()
    kw = dict(transform=a.transAxes, va="center", fontsize=9, linespacing=1.35)
    for y, mk, mau, s in [(.90, "o", XANH, r"$\delta_i>0$"), (.76, "s", CAM, r"$\delta_i<0$")]:
        a.plot([1.055], [y], transform=a.transAxes, marker=mk, color=mau, ms=6, mec="white", mew=1, clip_on=False)
        a.text(1.09, y, s, **kw)
    a.text(1.03, .44, "Vào trong thêm một nút,\n$|\\delta_i|$ còn khoảng 27%\n(nét đứt: mỗi nút\nnhân với $2-\\sqrt{3}$)", **kw)
    print("A_1 = %.4f, tỉ số" % A[0], np.round(A[1:7] / A[:6], 5), " q =", round(q, 5))
    luu(fig, "minh_hoa_tat_dan.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, help="Thư mục riêng, hình ghi vào <thư mục>/hinh/")
    args = parser.parse_args()
    if args.output:
        HINH = args.output / "hinh"
    HINH.mkdir(parents=True, exist_ok=True)
    plt.rcdefaults(); plt.rcParams.update(KIEU)
    for ve in (lagrange, runge, cuc_tieu_chuan, trong_so, chi_phi, do_uon, ba_cach_noi, tat_dan, mep_tang, phan_ky):
        ve()
