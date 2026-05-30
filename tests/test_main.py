import pytest
from main import calculate_weight_calculation_result

# Test the calculate_weight_calculation_result function
def test_calculate_weight_calculation_result():
    weights = [70.12345, 75, 80, 85, 90]
    average_weight, max_weight, min_weight = calculate_weight_calculation_result(weights)
    assert average_weight == 80.02
    assert max_weight == 90.0
    assert min_weight == 70.12345

# Test the calculate_weight_calculation_result function with an empty list
def test_calculate_weight_calculation_result_empty_list():
    with pytest.raises(ZeroDivisionError):
        calculate_weight_calculation_result([])

# Test the calculate_weight_calculation_result function with a list of one weight
def test_calculate_weight_calculation_result_one_weight():
    weights = [70.12345]
    average_weight, max_weight, min_weight = calculate_weight_calculation_result(weights)
    assert average_weight == 70.12
    assert max_weight == 70.12345
    assert min_weight == 70.12345
