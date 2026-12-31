"""Kiểm toán số học chính xác abstract arXiv:2612.48015.

Chỉ dùng số in trong abstract chính thức. Mọi so sánh với căn được
quy về bình phương hữu tỉ (Fraction) để không phụ thuộc làm tròn.
"""
from fractions import Fraction
import math

# --- Số liệu abstract in ra ---
PI_OVER_2 = math.pi / 2          # cận trên nghiêm ngặt tỉ lệ phức/thực (test hữu hạn)
RENOU_REAL_SQ = Fraction(48)     # (4*sqrt(3))^2
RENOU_COMPLEX_SQ = Fraction(72)  # (6*sqrt(2))^2
N_QUBIT_RATIO_START_SQ = Fraction(3, 2)   # sqrt(3/2)
N_QUBIT_RATIO_LIMIT_SQ = Fraction(2)      # sqrt(2)
EXP_BOUND_SQ = Fraction(135)              # (3*sqrt(15))^2
EXP_RUNS = [Fraction(1198, 100), Fraction(1185, 100), Fraction(1209, 100)]
EXP_QUBITS = 8
REPETITION_RATIO_SQS = [Fraction(3, 2), Fraction(4, 3)]  # (sqrt(3/2))^k, (2/sqrt(3))^k


def renou_ratio_sq():
    """Tỉ lệ phức/thực của test Renou, bình phương: 72/48 = 3/2."""
    return RENOU_COMPLEX_SQ / RENOU_REAL_SQ


def fraction_of_pi_over_2(ratio):
    return ratio / PI_OVER_2


def run_margins():
    """Biên tuyệt đối và tương đối của 3 lần chạy so với cận thực 3*sqrt(15)."""
    bound = math.sqrt(EXP_BOUND_SQ)
    return [(float(r) - bound, float(r) / bound - 1) for r in EXP_RUNS]


def run_scatter():
    """Mean, SD mẫu, range của 3 lần chạy (Fraction chính xác cho mean/range)."""
    mean = sum(EXP_RUNS) / len(EXP_RUNS)
    var = sum((r - mean) ** 2 for r in EXP_RUNS) / (len(EXP_RUNS) - 1)
    return mean, math.sqrt(var), max(EXP_RUNS) - min(EXP_RUNS)


def repetitions_to_exceed(ratio_sq, target):
    """k nhỏ nhất để (sqrt(ratio_sq))^k > target, kiểm bằng bình phương."""
    k = 1
    while ratio_sq ** k <= Fraction(target).limit_denominator(10**12) ** 2:
        k += 1
    return k


def se_needed_for_significance(margin, z=1.96):
    """SE tối đa để biên `margin` đạt ý nghĩa hai phía ở mức z (minh họa)."""
    return margin / z
