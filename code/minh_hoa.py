"""Hình minh họa cho các chứng minh trong báo cáo (M1–M11).

Khác với thi_nghiem.py (đo sai số), file này chỉ vẽ hình giải thích từng bước lập luận.
Mọi đường cong đều tính từ công thức thật, không vẽ phỏng.
Chạy:  python3 minh_hoa.py --output lan-do-01   (bỏ --output thì ghi vào code/hinh/)
"""
import argparse
from math import atan, exp, log
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import numpy as np
from scipy.interpolate import BarycentricInterpolator, CubicSpline

from khi_quyen import G0, H_B, L_B, M0, R_STAR, mat_do, nhiet_do
from loi import chebyshev_points
from thi_nghiem import f_cos, f_runge, df_cos, df_runge, pl, poly_equal, spline_clamped, spline_natural

HINH = Path(__file__).with_name("hinh")

# Cùng quy ước với thi_nghiem.py: xanh = lưới đều hoặc đường đang xét, cam = Chebyshev hoặc điểm nhấn.
DEN, XAM, NHAT = "#222222", "#6f6f6f", "#d9d9d9"
XANH, CAM = "#1f77b4", "#d95f02"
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


# ---------- M1: đếm nghiệm bằng định lý Rolle (chứng minh công thức phần dư) ----------
def m1():
    nut = np.array([-1.0, -0.35, 1.0]); x = 0.45                 # n = 2, ba nút và một điểm x
    f = lambda t: np.exp(1.6 * t)
    p = BarycentricInterpolator(nut, f(nut))
    q = np.poly1d(np.poly(nut))
    c = (f(x) - float(p(x))) / q(x)
    a2, a1, a0 = np.polyfit(nut, f(nut), 2)
    pn = np.poly1d([a2, a1, a0])
    t = np.linspace(-1, 1, 4001)
    F = [lambda t, k=k: 1.6**k * f(t) - pn.deriv(k)(t) - c * q.deriv(k)(t) if k else f(t) - pn(t) - c * q(t)
         for k in range(4)]
    fig, ax = plt.subplots(4, 1, figsize=(6.3, 3.35), sharex=True)
    fig.subplots_adjust(left=.07, right=.69, top=.985, bottom=.075, hspace=.12)
    truoc = None
    ten = ["$F$", "$F'$", "$F''$", "$F'''$"]
    ghi = ["4 nghiệm: ba nút và điểm $x$", "ít nhất 3 nghiệm", "ít nhất 2 nghiệm",
           r"ít nhất 1 nghiệm, gọi là $\eta$"]
    for k, a in enumerate(ax):
        y = F[k](t); y = y / np.abs(y).max()
        if k == 0:
            z = np.sort(np.append(nut, x))
        else:
            z = np.array([np.interp(0, *(lambda u, v: (v, u) if v[0] < v[-1] else (v[::-1], u[::-1]))
                          (t[i:i + 2], y[i:i + 2])) for i in np.nonzero(np.diff(np.sign(y)))[0]])
        assert len(z) == 4 - k, (k, z)
        a.axhline(0, color=XAM, lw=.7)
        a.plot(t, y, color=XANH)
        a.plot(z, 0 * z, color=CAM, **NUT)
        if k == 0:
            for i, s in zip(z, ["$x_1$", "$x_2$", "$x$", "$x_3$"]):
                a.annotate(s, (i, 0), (0, 6 if s != "$x_2$" else 7), textcoords="offset points",
                           ha="center", fontsize=9)
        if k == 3:
            a.annotate(r"$\eta$", (z[0], 0), (9, 5), textcoords="offset points", ha="center", fontsize=10)
        if truoc is not None:                                    # mỗi nghiệm mới nằm giữa hai nghiệm cũ
            for l, r_, m in zip(truoc[:-1], truoc[1:], z):
                assert l < m < r_
                # đỉnh hoặc đáy của hàm phía trên nằm ngay trên nghiệm của đạo hàm
                fig.add_artist(ConnectionPatch((m, np.interp(m, t, ytruoc)), (m, 0), "data", "data",
                                               axesA=ax[k - 1], axesB=a, color=XAM, lw=.9, ls=(0, (3, 2.5)), zorder=0))
        a.set_yticks([]); a.set_ylim(-1.28, 1.28); a.set_xlim(-1.06, 1.06); a.patch.set_visible(False)
        a.spines["left"].set_visible(False); a.spines["bottom"].set_visible(False)
        a.tick_params(length=0)
        a.text(-.03, .5, ten[k], transform=a.transAxes, ha="right", va="center", fontsize=11)
        a.text(1.03, .5, ghi[k], transform=a.transAxes, ha="left", va="center", fontsize=9)
        truoc, ytruoc = z, y
    ax[-1].set_xticks([]); ax[-1].set_xlabel("biến $t$, điểm $x$ được giữ cố định", labelpad=1)
    luu(fig, "M1_rolle.png")


# ---------- M2: thêm nút cách đều trên hàm Runge ----------
def m2():
    fig, ax = plt.subplots(1, 3, figsize=(6.3, 2.15))
    fig.subplots_adjust(left=.065, right=.995, top=.80, bottom=.13, wspace=.27)
    t = np.linspace(-1, 1, 20001)
    for a, n in zip(ax, (5, 13, 21)):
        g = poly_equal(f_runge, df_runge, -1, 1, n)(t); e = np.abs(g - f_runge(t))
        a.plot(t, f_runge(t), color=DEN, lw=1.3, label="hàm Runge $f$")
        a.plot(t, g, color=XANH, lw=1.4, label="đa thức nội suy")
        u = np.linspace(-1, 1, n)
        a.plot(u, f_runge(u), color=XANH, **{**NUT, "ms": 4.5 if n < 21 else 3.4, "mew": .8 if n < 21 else .5})
        a.set_title(f"{n} nút, sai tới {so(e.max(), 3 if n > 5 else 2)}")
        a.set_xticks([-1, 0, 1]); a.margins(x=.03)
        a.set_yticks({5: [0, .5, 1], 13: [-3, -2, -1, 0, 1], 21: [-60, -40, -20, 0]}[n],
                     {5: ["0", "0,5", "1"], 13: ["−3", "−2", "−1", "0", "1"], 21: ["−60", "−40", "−20", "0"]}[n])
        print(f"M2 {n} nút: sai số lớn nhất {e.max():.4g} tại |x| = {abs(t[e.argmax()]):.3f}, "
              f"|x| < 0,2: {e[np.abs(t) < .2].max():.2g}")
    h, l = ax[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(.53, 1.02))
    luu(fig, "M2_runge_them_nut.png")


# ---------- M3: nửa đường tròn, nút và đa thức Chebyshev trên cùng trục hoành ----------
def m3(N=5):
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.3, 3.95), sharex=True,
                               gridspec_kw=dict(height_ratios=[1.62, 1]))
    fig.subplots_adjust(left=.09, right=.69, top=.995, bottom=.095, hspace=.0)
    th = np.linspace(0, np.pi, 721)
    dau = np.arange(N + 1) * np.pi / N                           # đầu các cung  -> các đỉnh
    giua = (2 * np.arange(1, N + 1) - 1) * np.pi / (2 * N)       # giữa các cung -> các nút
    a.plot(np.cos(th), np.sin(th), color=DEN, lw=1.3)
    a.axhline(0, color=XAM, lw=.7)
    for v in dau:
        a.plot([0, np.cos(v)], [0, np.sin(v)], color=NHAT, lw=.9, zorder=1)
    for v in giua:
        a.plot([np.cos(v)] * 2, [np.sin(v), 0], color=CAM, lw=1, ls=(0, (4, 2.5)), zorder=2)
    a.plot(np.cos(dau), np.sin(dau), color=XANH, marker="s", ls="none", ms=5, mec="white", mew=.9, zorder=5)
    a.plot(np.cos(giua), np.sin(giua), color=CAM, **NUT)
    a.plot(np.cos(giua), 0 * giua, color=CAM, **NUT)
    a.set_aspect("equal"); a.set_xlim(-1.12, 1.12); a.set_ylim(-.10, 1.1); a.axis("off")
    ck = 2.0 ** (1 - N)
    b.axhline(0, color=XAM, lw=.7)
    for s in (1, -1):
        b.axhline(s, color=XAM, lw=.9, ls=(0, (6, 4)))
    for v in giua:
        b.plot([np.cos(v)] * 2, [0, 1.45], color=CAM, lw=1, ls=(0, (4, 2.5)), zorder=2, clip_on=False)
    b.plot(np.cos(th), np.cos(N * th), color=XANH)
    b.plot(np.cos(dau), np.cos(N * dau), color=XANH, marker="s", ls="none", ms=5, mec="white", mew=.9, zorder=5)
    b.plot(np.cos(giua), 0 * giua, color=CAM, **NUT)
    b.set_ylim(-1.35, 1.35); b.set_yticks([1, 0, -1], [f"$2^{{-{N-1}}}$", "0", f"$-2^{{-{N-1}}}$"])
    b.set_xticks([-1, 0, 1]); b.spines["bottom"].set_visible(False); b.spines["left"].set_visible(False)
    b.tick_params(length=0); b.set_xlabel("$x$", labelpad=1)
    # chú giải viết thẳng bên phải
    a.text(1.05, .74, f"Nửa đường tròn chia thành\n{N} cung bằng nhau", transform=a.transAxes, fontsize=9, va="center", linespacing=1.35)
    for y, mk, mau, s in [(.52, "o", CAM, "giữa cung"), (.38, "s", XANH, "đầu cung")]:
        a.plot([1.075], [y], transform=a.transAxes, marker=mk, color=mau, ms=6, mec="white", mew=1, clip_on=False)
        a.text(1.11, y, s, transform=a.transAxes, va="center", fontsize=9)
    b.text(1.05, .86, f"Đường xanh: $2^{{-{N-1}}}\\,T_{N}(x)$", transform=b.transAxes, va="center", fontsize=9)
    for y, mk, mau, s in [(.60, "o", CAM, "nghiệm, dùng làm nút"), (.34, "s", XANH, "đỉnh, cao bằng nhau")]:
        b.plot([1.075], [y], transform=b.transAxes, marker=mk, color=mau, ms=6, mec="white", mew=1, clip_on=False)
        b.text(1.11, y, s, transform=b.transAxes, va="center", fontsize=9)
    x = np.sort(chebyshev_points(-1, 1, N))
    assert np.allclose(np.sort(np.cos(giua)), x)
    print("M3 nút:", np.round(x, 3), " bóng các cung:", np.round(-np.diff(np.cos(dau)), 3))
    luu(fig, "M3_nua_duong_tron.png")


# ---------- M4: vì sao không thể hạ mọi đỉnh cùng lúc ----------
def m4(k=4):
    fig, a = plt.subplots(figsize=(6.3, 2.5))
    fig.subplots_adjust(left=.085, right=.69, top=.99, bottom=.09)
    th = np.linspace(0, np.pi, 1441); tj = np.cos(np.arange(k + 1) * np.pi / k)
    r = .72                                                      # dải giả định, thấp hơn đỉnh 1
    a.axhspan(-r, r, color=NHAT, alpha=.55, lw=0)
    a.axhline(0, color=XAM, lw=.7)
    for s in (1, -1):
        a.axhline(s, color=XAM, lw=.9, ls=(0, (6, 4)))
    a.plot(np.cos(th), np.cos(k * th), color=CAM)
    a.plot(tj, np.cos(k * np.arccos(tj)), color=CAM, **NUT)
    for j, x in enumerate(tj):
        s = (-1) ** j
        a.annotate("", (x, s * .93), (x, s * r), arrowprops=dict(arrowstyle="-|>", color=DEN, lw=1.1,
                                                                  shrinkA=0, shrinkB=0, mutation_scale=9))
        a.text(x, s * 1.27, "$D>0$" if s > 0 else "$D<0$", ha="center", va="center", fontsize=9)
    a.set_ylim(-1.5, 1.5); a.set_xlim(-1.13, 1.13)
    a.set_yticks([1, 0, -1], ["$2^{1-k}$", "0", "$-2^{1-k}$"]); a.set_xticks(tj, [f"$t_{j}$" for j in range(k + 1)])
    a.tick_params(length=0); [a.spines[s].set_visible(False) for s in ("left", "bottom")]
    kw = dict(transform=a.transAxes, fontsize=9, va="center", linespacing=1.35)
    a.text(1.03, .87, f"Đường cam: $C_k$ với $k={k}$", **kw)
    a.text(1.03, .62, "Dải xám: đồ thị của $P$\nnếu $P$ thấp hơn $C_k$", **kw)
    a.text(1.03, .28, f"$D=C_k-P$ đổi dấu {k} lần,\nphải có ít nhất {k} nghiệm,\nnhưng bậc của $D$ chỉ $\\leq {k-1}$", **kw)
    luu(fig, "M4_minimax.png")


# ---------- M5: đếm phép nhân của Lagrange trực tiếp và barycentric ----------
def m5(N=8, m=3):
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
    a.text(0, .015, f"Mỗi ô là một thừa số. Mỗi điểm cần $N(N-1)={N*(N-1)}$ ô.", fontsize=9)
    a.text(x1, .015, f"Mỗi điểm mới chỉ cần $N={N}$ số hạng.", fontsize=9)
    a.set_xlim(-.03, x2 + W + .22); a.set_ylim(-.06, 1.21); a.set_aspect("equal"); a.axis("off")
    luu(fig, "M5_chi_phi.png")


# ---------- M6: ba cách nối qua cùng sáu nút (số liệu T1) ----------
def m6(n=6):
    fig, ax = plt.subplots(2, 3, figsize=(6.3, 3.05), sharex=True, sharey="row",
                           gridspec_kw=dict(height_ratios=[1.25, 1]))
    fig.subplots_adjust(left=.095, right=.995, top=.86, bottom=.105, wspace=.10, hspace=.16)
    t = np.linspace(0, 1, 10001); u = np.linspace(0, 1, n)
    for a, (ten, pp) in zip(ax.T, [("Tuyến tính từng khúc", pl), ("Spline tự nhiên", spline_natural),
                                   ("Spline kẹp", spline_clamped)]):
        g = pp(f_cos, df_cos, 0, 1, n)(t); e = np.abs(g - f_cos(t))
        a[0].plot(t, f_cos(t), color=DEN, lw=1.2, label=r"$f(x)=\cos 2\pi x$")
        a[0].plot(t, g, color=XANH, lw=1.5, ls=(0, (5, 2)), label="hàm nội suy")
        a[0].plot(u, f_cos(u), color=XANH, **{**NUT, "ms": 5}); a[0].set_title(ten)
        a[1].fill_between(t, e, color=XANH, alpha=.13, lw=0); a[1].plot(t, e, color=XANH, lw=1.3)
        k = e.argmax()
        a[1].text(.5, .86, f"lớn nhất {so(e[k])}", transform=a[1].transAxes, ha="center", fontsize=8.5)
        print(f"M6 {ten}: {e.max():.4g} tại x = {t[k]:.3f}")
        if pp is not pl:                                         # J = tích phân (s'')², s'' tuyến tính từng khúc
            m2 = pp(f_cos, df_cos, 0, 1, n)(u, 2)
            print(f"M6 {ten}: J = {np.sum(np.diff(u) * (m2[1:]**2 + m2[1:]*m2[:-1] + m2[:-1]**2) / 3):.1f}")
    ax[0, 0].set_ylabel("giá trị"); ax[1, 0].set_ylabel("sai số"); ax[1, 0].set_ylim(0, .235)
    ax[1, 0].set_yticks([0, .1, .2], ["0", "0,1", "0,2"]); ax[0, 0].set_yticks([-1, 0, 1])
    for a in ax[1]: a.set_xticks([0, .5, 1], ["0", "0,5", "1"])
    h, l = ax[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(.54, 1.02))
    luu(fig, "M6_ba_cach_noi.png")


# ---------- M7: nguồn gốc của h²/8 ----------
def m7():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.0))
    fig.subplots_adjust(left=.03, right=.985, top=.86, bottom=.16, wspace=.16)
    f = lambda x: 1.15 * np.sin(2.2 * x + .2)
    t = np.linspace(-.18, 1.18, 400); s = np.linspace(0, 1, 200)
    a.plot(t, f(t), color=DEN, lw=1.4)
    d = f(0) + (f(1) - f(0)) * s
    a.fill_between(s, d, f(s), color=XANH, alpha=.15, lw=0)
    a.plot(s, d, color=XANH); a.plot([0, 1], f(np.array([0, 1.])), color=XANH, **NUT)
    k = np.argmax(f(s) - d)
    a.annotate("", (s[k], f(s[k])), (s[k], d[k]), arrowprops=dict(arrowstyle="<->", color=CAM, lw=1.2, shrinkA=0, shrinkB=0))
    a.text(s[k] + .03, (f(s[k]) + d[k]) / 2 + .04, "$|f-L|$", va="center", fontsize=9)
    a.text(1.13, f(1.13) + .07, "$f$", fontsize=10); a.text(.62, f(0) + (f(1) - f(0)) * .62 - .16, "$L$", fontsize=10)
    a.set_title("Trên một khoảng: cung và dây"); a.set_yticks([]); a.set_ylim(-.03, 1.30)
    b.plot(s, s * (1 - s), color=XANH); b.fill_between(s, s * (1 - s), color=XANH, alpha=.13, lw=0)
    b.plot([.5, .5], [0, .25], color=CAM, lw=1.1, ls=(0, (4, 2.5))); b.plot([.5], [.25], color=CAM, **NUT)
    b.plot([0, 1], [0, 0], color=XANH, **NUT)
    b.text(.5, .278, "lớn nhất $h_i^2/4$ tại trung điểm", ha="center", fontsize=9)
    b.set_title("Thừa số $t\\,(h_i-t)$"); b.set_yticks([]); b.set_ylim(-.012, .325)
    for c in (a, b):
        c.set_xticks([0, .5, 1], ["$x_i$", "trung điểm", "$x_{i+1}$"]); c.spines["left"].set_visible(False)
        c.tick_params(length=0)
    luu(fig, "M7_tuyen_tinh.png")


# ---------- M8: sai lệch biên của spline tự nhiên tắt dần theo từng nút ----------
def m8(n=21):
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
    a.set_xticks([1, 6, 11, 16, 21]); a.set_xlabel("số thứ tự nút $i$"); a.set_ylabel("$|A_i|$")
    a.set_ylim(3e-5, 2e2); a.set_yticks([1e-4, 1e-2, 1, 100]); a.minorticks_off()
    kw = dict(transform=a.transAxes, va="center", fontsize=9, linespacing=1.35)
    for y, mk, mau, s in [(.90, "o", XANH, "$A_i>0$"), (.76, "s", CAM, "$A_i<0$")]:
        a.plot([1.055], [y], transform=a.transAxes, marker=mk, color=mau, ms=6, mec="white", mew=1, clip_on=False)
        a.text(1.09, y, s, **kw)
    a.text(1.03, .44, "Mỗi bước vào trong,\n$|A_i|$ còn 26,8%\n(nét đứt: $q=2-\\sqrt{3}$)", **kw)
    print("M8 A_1 = %.4f, tỉ số" % A[0], np.round(A[1:7] / A[:6], 5), " q =", round(q, 5))
    luu(fig, "M8_tat_dan_bien.png")


# ---------- M9: vì sao sai số trên lưới đều phân kỳ (Phụ lục A.2) ----------
def m9(M=20):
    d = 1 / 5; m = np.arange(2, M + 1)
    W = lambda z, k: np.abs(z * np.prod([z - (j / k) ** 2 for j in range(1, k + 1)]))
    tu = np.array([W((1 - 1 / (2 * k)) ** 2, k) for k in m]); mau = np.array([W(-d * d, k) for k in m])
    loi = tu / mau / (1 + 25 * (1 - 1 / (2 * m)) ** 2)
    for k in (2, 6, 10):                                         # đối chiếu với nội suy thật
        v = 1 - 1 / (2 * k); that = abs(f_runge(v) - float(poly_equal(f_runge, df_runge, -1, 1, 2 * k + 1)(v)))
        assert abs(that / loi[k - 2] - 1) < 1e-9
        print(f"M9 m = {k} ({2*k+1} nút): sai số tại trung điểm khoảng cuối = {that:.4g}")
    ht, hm = exp(2 * log(2) - 2), exp(log(1 + d * d) - 2 + 2 * d * atan(1 / d))
    print(f"M9 mỗi bước m: tử ×{ht:.4f}, mẫu ×{hm:.4f}, thương ×{ht/hm:.4f}")
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.35))
    fig.subplots_adjust(left=.09, right=.985, top=.88, bottom=.19, wspace=.26)
    a.semilogy(m, tu, "o-", color=XANH, ms=4, lw=1.3)
    a.semilogy(m, mau, "s-", color=CAM, ms=3.8, lw=1.3)
    a.set_title("Tử số và mẫu số cùng giảm"); a.set_ylim(1e-14, 8)
    a.text(20.3, 9e-5, "tử số: còn khoảng\n0,54 lần mỗi bước", ha="right", va="bottom", fontsize=8.5, linespacing=1.3)
    a.text(1.8, 2.5e-13, "mẫu số: còn khoảng\n0,24 lần mỗi bước", ha="left", va="bottom", fontsize=8.5, linespacing=1.3)
    b.semilogy(m, loi, "o-", color=XANH, ms=4, lw=1.3); b.set_title("Sai số tại $v_m$ tăng")
    b.text(11.4, 2.2, "gấp khoảng 2,2 lần\nmỗi bước", ha="left", va="bottom", fontsize=8.5, linespacing=1.3)
    for c in (a, b):
        c.set_xlabel("$m$ (số nút là $2m+1$)"); c.set_xticks([2, 5, 10, 15, 20]); c.minorticks_off()
        c.grid(True, axis="y", color="#ececec", lw=.7); c.set_axisbelow(True)
    a.set_yticks([1e-12, 1e-8, 1e-4, 1]); b.set_yticks([1, 1e2, 1e4])
    luu(fig, "M9_runge_phan_ky.png")


# ---------- M10: đặt nút đúng điểm gãy vẫn chưa đủ ----------
def m10(n=9):
    x = np.linspace(-1, 1, n); h = x[1] - x[0]; t = np.linspace(-1, 1, 80001)
    s = CubicSpline(x, np.abs(x)); e = np.abs(s(t) - np.abs(t))
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.3, 2.2))
    fig.subplots_adjust(left=.065, right=.985, top=.86, bottom=.13, wspace=.20)
    a.plot(t, np.abs(t), color=DEN, lw=1.3, label="$|x|$")
    a.plot(t, s(t), color=XANH, lw=1.5, label="một spline")
    a.plot(x, np.abs(x), color=XANH, **NUT)
    a.set_xlim(-.56, .56); a.set_ylim(-.05, .60); a.set_xticks([-.5, 0, .5], ["−0,5", "0", "0,5"]); a.set_yticks([0, .5], ["0", "0,5"])
    a.set_title("Một spline xuyên qua điểm gãy"); a.legend(frameon=False, loc="upper center", handlelength=1.5, borderaxespad=0)
    hai = np.where(t < 0, CubicSpline(x[x <= 0], -x[x <= 0])(t), CubicSpline(x[x >= 0], x[x >= 0])(t))
    e2 = np.abs(hai - np.abs(t))
    b.plot(t, e, color=XANH, lw=1.4, label="một spline"); b.plot(t, e2, color=CAM, lw=1.8, label="hai spline, tách tại 0")
    b.set_xlim(-1, 1); b.set_ylim(-.002, .062); b.set_yticks([0, .02, .04], ["0", "0,02", "0,04"]); b.set_xticks([-1, 0, 1])
    b.set_title("Sai số"); b.legend(frameon=False, loc="upper center", ncol=2, handlelength=1.5, borderaxespad=0, columnspacing=1.2)
    for k in (9, 17, 33, 65):
        y = np.linspace(-1, 1, k); ek = np.abs(CubicSpline(y, np.abs(y))(t) - np.abs(t)).max()
        print(f"M10 {k} nút: một spline sai {ek:.5f} = {ek/(y[1]-y[0]):.4f} h, hai spline sai {e2.max():.1e}")
    luu(fig, "M10_diem_gay.png")


# ---------- M11: mép tầng khí quyển và ba phương án A, B, C ----------
def m11(buoc=4.0):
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
                b.plot([lo, hi], [y, y], color=CAM if j % 2 == 0 else "#f2b48a", lw=4.5, solid_capstyle="butt")
        b.plot(nut, 0 * nut + y, marker="o", ls="none", ms=4, color=DEN, zorder=5)
        them = np.setdiff1d(nut, X)
        if len(them): b.plot(them, 0 * them + y, marker="o", ls="none", ms=6.5, mfc="white", mec=DEN, mew=1.1, zorder=6)
    b.set_yticks([2, 1, 0], [f"A: {len(X)} nút, một spline", f"B: {len(Z)} nút, một spline", f"C: {len(Z)} nút, {len(mep)+1} spline"])
    b.set_ylim(-.55, 2.55); b.set_xlim(-1, 81); b.set_xticks([0, 11, 20, 32, 47, 51, 71, 80]); b.tick_params(axis="y", length=0)
    b.spines["left"].set_visible(False); b.set_xlabel("độ cao (km), các vạch xám là mép tầng", labelpad=1)
    pos = b.get_position(); b.set_position([.245, pos.y0, .985 - .245, pos.height])
    luu(fig, "M11_mep_tang.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, help="Thư mục riêng, hình ghi vào <thư mục>/hinh/")
    args = parser.parse_args()
    if args.output:
        HINH = args.output / "hinh"
    HINH.mkdir(parents=True, exist_ok=True)
    with plt.rc_context():
        plt.rcdefaults(); plt.rcParams.update(KIEU)
        for ve in (m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11):
            ve()
