"""Mô hình tham chiếu: Khí quyển chuẩn Hoa Kỳ 1976 (U.S. Standard Atmosphere, 1976,
NOAA-S/T 76-1562, NASA-TM-X-74335, U.S. Government Printing Office, Washington D.C.).

Mô hình 7 tầng theo độ cao địa thế vị H (geopotential altitude) 0–84,852 km:
trong mỗi tầng nhiệt độ T tuyến tính theo H, áp suất P lấy từ phương trình thuỷ tĩnh,
mật độ ρ = P·M0 / (R*·T).  Đây là cách bảng chuẩn được tính ra, nên ta có "đáp án đúng"
tại mọi độ cao để đo sai số nội suy.
"""
import numpy as np

G0 = 9.80665            # m/s²
R_STAR = 8.31432        # J/(mol·K), giá trị dùng trong bản 1976
M0 = 0.0289644          # kg/mol
H_B = np.array([0.0, 11.0, 20.0, 32.0, 47.0, 51.0, 71.0, 84.852]) * 1000.0   # m
L_B = np.array([-6.5, 0.0, 1.0, 2.8, 0.0, -2.8, -2.0]) / 1000.0               # K/m
T0, P0 = 288.15, 101325.0

# nhiệt độ và áp suất tại đáy mỗi tầng (tính nối tiếp từ mặt đất)
T_B = [T0]; P_B = [P0]
for k in range(len(L_B) - 1):
    dH = H_B[k + 1] - H_B[k]
    T_next = T_B[k] + L_B[k] * dH
    if L_B[k] == 0:
        P_next = P_B[k] * np.exp(-G0 * M0 * dH / (R_STAR * T_B[k]))
    else:
        P_next = P_B[k] * (T_B[k] / T_next) ** (G0 * M0 / (R_STAR * L_B[k]))
    T_B.append(T_next); P_B.append(P_next)
T_B = np.array(T_B); P_B = np.array(P_B)


def _tang(H):
    return np.clip(np.searchsorted(H_B, H, side="right") - 1, 0, len(L_B) - 1)


def nhiet_do(H):
    H = np.asarray(H, float); k = _tang(H)
    return T_B[k] + L_B[k] * (H - H_B[k])


def ap_suat(H):
    H = np.asarray(H, float); k = _tang(H)
    T = nhiet_do(H); L = L_B[k]
    dang_nhiet = P_B[k] * np.exp(-G0 * M0 * (H - H_B[k]) / (R_STAR * T_B[k]))
    with np.errstate(divide="ignore", invalid="ignore"):
        co_gradient = P_B[k] * (T_B[k] / T) ** (G0 * M0 / (R_STAR * np.where(L == 0, 1, L)))
    return np.where(L == 0, dang_nhiet, co_gradient)


def mat_do(H):
    return ap_suat(H) * M0 / (R_STAR * nhiet_do(H))


def dao_ham_mat_do(H, tang):
    """dρ/dH trong tầng `tang` (dùng cho spline kẹp, kể cả tại đúng mép tầng).
    Từ dP/dH = −ρ g0 (thuỷ tĩnh) và dT/dH = L:  ρ'/ρ = −g0 M0/(R* T) − L/T."""
    H = np.asarray(H, float)
    T = T_B[tang] + L_B[tang] * (H - H_B[tang])
    return mat_do(H) * (-G0 * M0 / (R_STAR * T) - L_B[tang] / T)


if __name__ == "__main__":
    # đối chiếu với các giá trị in trong bảng chuẩn (áp suất đáy tầng, Pa)
    chuan = {0: 101325.0, 11: 22632.1, 20: 5474.89, 32: 868.019, 47: 110.906, 51: 66.9389, 71: 3.95642}
    for km, p in chuan.items():
        print(f"H = {km:2d} km: P = {float(ap_suat(km*1000)):11.4f} Pa (bảng: {p}),  lệch {abs(float(ap_suat(km*1000))/p-1):.1e}")
    print("rho(0) =", float(mat_do(0.0)), " rho(11 km) =", float(mat_do(11000.0)))
