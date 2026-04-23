from app.calculator import add, divide

def test_full_calculation_flow():
    result = divide(add(10, 10), 4)
    assert result == 5.0