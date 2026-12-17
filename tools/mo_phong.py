"""Dùng cùng thuật toán với T2–T7. Lưu đường vẽ thưa và sai số đo trên lưới dày."""
import csv
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
import thi_nghiem as tn


def samples(y):
    return [float(f"{v:.8g}") for v in y[::25]]


def build():
    np.random.seed(0)
    data = {}
    for name, f, df, a in [("runge", tn.f_runge, tn.df_runge, -1),
                            ("cos", tn.f_cos, tn.df_cos, 0),
                            ("abs", np.abs, np.sign, -1)]:
        t = np.linspace(a, 1, 10001)
        target = f(t)
        case = data[name] = dict(a=a, target=samples(target), rows={})
        for n in range(3, 26):
            row = case["rows"][n] = {}
            for key, method in [('equal', tn.poly_equal), ('cheb', tn.poly_cheb),
                                ('line', tn.pl), ('natural', tn.spline_natural),
                                ('clamped', tn.spline_clamped)]:
                y = method(f, df, a, 1, n)(t)
                row[key] = dict(y=samples(y), error=float(np.max(np.abs(y-target))))
            for key, x in [('equal', np.linspace(a, 1, n)),
                           ('cheb', tn.chebyshev_points(a, 1, n))]:
                q = tn._q(x, t)
                row[key].update(nodes=list(zip(x.tolist(), f(x).tolist())),
                                q=samples(q), peak=float(np.max(np.abs(q))))
    with (ROOT/'code/bang/T10b_ABC.csv').open() as file:
        data['atm'] = [{k: float(v) for k,v in r.items()} for r in csv.DictReader(file)]
    return json.dumps(data, allow_nan=False, separators=(',', ':'))


if __name__ == '__main__':
    (ROOT/'docs/assets/mau.js').write_text('const mau = ' + build() + ';\n')
