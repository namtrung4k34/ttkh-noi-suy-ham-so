"""Kiểm thử phần lõi, dung sai T3 và đối chứng T10b."""
import csv
import unittest
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

from loi import bary_eval, bary_weights, bary_weights_cheb, chebyshev_points, lagrange_eval
from khi_quyen import H_B, mat_do
from thi_nghiem import (_spline_tung_tang, df_cos, f_cos, pl, poly_cheb,
                        sai_so, spline_clamped)


class NoiSuy(unittest.TestCase):
    def test_trung_nut(self):
        x = np.array([0., 1.])
        with np.errstate(all="raise"):
            for t in [[1.], [1., 0., 1.], [0., .5, 1.]]:
                np.testing.assert_array_equal(
                    bary_eval(x, [1, 2], bary_weights(x), t), np.add(t, 1))

    def test_nut_lap(self):
        with self.assertRaises(ValueError):
            bary_weights([1, 2, 1])

    def test_da_thuc(self):
        f = lambda x: x**3 - 2*x + 1
        t = np.linspace(-2, 3, 101)
        for n in [4, 13, 30]:
            x = chebyshev_points(-2, 3, n)
            np.testing.assert_allclose(lagrange_eval(x, f(x), t), f(t), atol=1e-12)
            for w in [bary_weights(x), bary_weights_cheb(n)]:
                np.testing.assert_array_equal(bary_eval(x, f(x), w, x), f(x))
                np.testing.assert_allclose(bary_eval(x, f(x), -3*w, t), f(t),
                                           rtol=1e-12, atol=1e-12)

    def test_t3(self):
        for method, n in [(pl, 224), (spline_clamped, 16), (poly_cheb, 9)]:
            first = next(k for k in range(2, n+1)
                         if sai_so(f_cos, method(f_cos, df_cos, 0, 1, k), 0, 1)[0] <= 1e-4)
            self.assertEqual(first, n)

    def test_t10b(self):
        t = np.linspace(0, 80000, 80001)
        ref = mat_do(t)
        log_density = lambda x: np.log(mat_do(x))
        with (Path(__file__).parent / 'bang/T10b_ABC.csv').open() as file:
            for row in csv.DictReader(file):
                h = float(row['buoc_km']) * 1000
                x = np.arange(0, 80000 + h, h)
                z = np.union1d(x, H_B[H_B <= 80000])
                self.assertEqual((len(x), len(z)), (int(row['N_A']), int(row['N_BC'])))
                curves = [CubicSpline(v, log_density(v))(t) for v in (x, z)]
                curves.append(_spline_tung_tang(z, t, log_density))
                for key, curve in zip('ABC', curves):
                    error = np.max(np.abs(np.exp(curve) - ref) / ref)
                    np.testing.assert_allclose(error, float(row[key]), rtol=1e-6)
