import pytest

from gt_extras.plotting import _compute_global_bounds


def test_compute_global_bounds_default_padding():
    assert _compute_global_bounds([0, 10]) == (-1.0, 11.0)


def test_compute_global_bounds_uses_extremes():
    assert _compute_global_bounds([10, 30, 20]) == (8.0, 32.0)


def test_compute_global_bounds_negative_values():
    assert _compute_global_bounds([-10, 10]) == (-12.0, 12.0)


def test_compute_global_bounds_single_value():
    assert _compute_global_bounds([5]) == (4, 6)


def test_compute_global_bounds_equal_values():
    assert _compute_global_bounds([5, 5, 5]) == (4, 6)


def test_compute_global_bounds_custom_padding_fraction():
    assert _compute_global_bounds([0, 10], padding_fraction=0) == (0, 10)
    assert _compute_global_bounds([0, 10], padding_fraction=0.5) == (-5.0, 15.0)


def test_compute_global_bounds_floats():
    assert _compute_global_bounds([0.0, 0.3]) == pytest.approx((-0.03, 0.33))


def test_compute_global_bounds_empty():
    assert _compute_global_bounds([]) == (0, 1)


def test_compute_global_bounds_non_numeric_raises():
    with pytest.raises(ValueError, match="All values must be numeric"):
        _compute_global_bounds([1, "a"])
