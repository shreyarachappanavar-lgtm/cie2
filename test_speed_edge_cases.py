from speed import calculate_speed
import pytest

def test_speed_zero_time():
    with pytest.raises(ZeroDivisionError):
        calculate_speed(100, 0)

def test_speed_float_values():
    assert calculate_speed(55.5, 1.5) == 37.0