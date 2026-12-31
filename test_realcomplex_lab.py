import math
from fractions import Fraction

import realcomplex_lab as rc


def test_renou_ratio_is_sqrt_3_over_2():
    assert rc.renou_ratio_sq() == Fraction(3, 2)
    assert rc.renou_ratio_sq() == rc.N_QUBIT_RATIO_START_SQ


def test_renou_ratio_fraction_of_pi_over_2():
    f = rc.fraction_of_pi_over_2(math.sqrt(1.5))
    assert abs(f - 0.7797) < 1e-4


def test_n_qubit_limit_fraction_of_pi_over_2():
    f = rc.fraction_of_pi_over_2(math.sqrt(2))
    assert abs(f - 0.9003) < 1e-4
    # đầu mút họ n-qubit còn cách cận pi/2 hệ số pi/(2*sqrt(2))
    assert abs(rc.PI_OVER_2 / math.sqrt(2) - 1.1107) < 1e-4


def test_n_qubit_gain_start_to_limit():
    # sqrt(2)/sqrt(3/2) = 2/sqrt(3), bình phương 4/3
    assert rc.N_QUBIT_RATIO_LIMIT_SQ / rc.N_QUBIT_RATIO_START_SQ == Fraction(4, 3)


def test_all_runs_exceed_real_bound_exactly():
    for r in rc.EXP_RUNS:
        assert r * r > rc.EXP_BOUND_SQ


def test_run_margins():
    margins = rc.run_margins()
    assert abs(margins[0][0] - 0.3610) < 1e-4
    assert abs(margins[1][0] - 0.2310) < 1e-4
    assert abs(margins[2][0] - 0.4710) < 1e-4
    assert abs(margins[1][1] - 0.01989) < 1e-5  # biên tương đối nhỏ nhất ~1,99%


def test_rounding_cannot_erase_smallest_margin():
    # làm tròn 2 chữ số: giá trị thật của lần chạy thấp nhất >= 11,845
    low = Fraction(11845, 1000)
    assert low * low > rc.EXP_BOUND_SQ
    assert float(low) - math.sqrt(135) > 0.226


def test_run_scatter():
    mean, sd, rng = rc.run_scatter()
    assert mean == Fraction(3592, 300)
    assert rng == Fraction(24, 100)
    assert abs(sd - 0.12014) < 1e-5


def test_range_exceeds_smallest_margin():
    _, _, rng = rc.run_scatter()
    smallest_margin = min(m for m, _ in rc.run_margins())
    assert float(rng) > smallest_margin  # 0,24 > 0,2310


def test_repetitions_to_exceed_pi_over_2():
    assert rc.repetitions_to_exceed(Fraction(3, 2), rc.PI_OVER_2) == 3
    assert rc.repetitions_to_exceed(Fraction(4, 3), rc.PI_OVER_2) == 4


def test_repetitions_to_exceed_2_and_10():
    assert rc.repetitions_to_exceed(Fraction(3, 2), 2) == 4
    assert rc.repetitions_to_exceed(Fraction(4, 3), 2) == 5
    assert rc.repetitions_to_exceed(Fraction(3, 2), 10) == 12
    assert rc.repetitions_to_exceed(Fraction(4, 3), 10) == 17


def test_repetition_ratio_at_thresholds_exact():
    # (sqrt(3/2))^2 = 3/2 < pi/2; (2/sqrt(3))^3 bình phương = 64/27
    assert Fraction(3, 2) ** 2 == Fraction(9, 4)
    assert math.sqrt(1.5) ** 2 < rc.PI_OVER_2
    assert abs((2 / math.sqrt(3)) ** 3 - 1.5396) < 1e-4
    assert (2 / math.sqrt(3)) ** 3 < rc.PI_OVER_2


def test_se_needed_for_smallest_margin():
    se = rc.se_needed_for_significance(0.2310499613777477)
    assert abs(se - 0.11788) < 1e-5
