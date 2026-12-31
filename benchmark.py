"""In các bảng kiểm toán từ số liệu abstract arXiv:2612.48015."""
import math
from fractions import Fraction

import realcomplex_lab as rc

print("Bảng 1 — Tỉ lệ phức/thực so với cận pi/2 = %.6f" % rc.PI_OVER_2)
for name, ratio in [
    ("Renou 6sqrt2/(4sqrt3) = sqrt(3/2)", math.sqrt(1.5)),
    ("họ n-qubit, đầu mút sqrt(2)", math.sqrt(2)),
]:
    print(f"  {name}: {ratio:.6f} = {100*rc.fraction_of_pi_over_2(ratio):.2f}% của pi/2")

print("\nBảng 2 — Ba lần chạy thực nghiệm vs cận thực 3sqrt15 = %.6f" % math.sqrt(135))
for r, (m, rel) in zip(rc.EXP_RUNS, rc.run_margins()):
    print(f"  {float(r):.2f}: biên +{m:.4f} ({100*rel:.2f}%)")
mean, sd, rng = rc.run_scatter()
print(f"  mean {float(mean):.4f}, SD mẫu {sd:.5f}, range {float(rng):.2f}")

print("\nBảng 3 — Số lần lặp k để tỉ lệ vượt mốc (nguồn tươi, quan sát viên riêng)")
for name, sq in [("(sqrt(3/2))^k", Fraction(3, 2)), ("(2/sqrt(3))^k", Fraction(4, 3))]:
    row = ", ".join(
        f">{t}: k={rc.repetitions_to_exceed(sq, t)}"
        for t in [rc.PI_OVER_2, 2, 10]
    )
    print(f"  {name}: {row}")

print("\nBảng 4 — SE tối đa để biên nhỏ nhất 0,2310 có ý nghĩa (minh họa)")
for z, label in [(1.645, "một phía 5%"), (1.96, "hai phía 5%"), (3.0, "3 sigma")]:
    print(f"  {label}: SE <= {rc.se_needed_for_significance(0.2310499613777477, z):.5f}")
