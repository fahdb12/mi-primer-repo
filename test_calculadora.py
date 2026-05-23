import pytest
from calculadora import suma, resta, multiplicacion, division


def test_suma():
    assert suma(2, 3) == 5
    assert suma(-1, 1) == 0

def test_resta():
    assert resta(5, 3) == 2
    assert resta(0, 4) == -4

def test_multiplicacion():
    assert multiplicacion(3, 4) == 12
    assert multiplicacion(-2, 5) == -10

def test_division():
    assert division(10, 2) == 5.0
    assert division(7, 2) == 3.5

def test_division_por_cero():
    with pytest.raises(ValueError):
        division(5, 0)
