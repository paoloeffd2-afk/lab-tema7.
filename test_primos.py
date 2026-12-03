import pytest
from primos import es_primo


@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97])
def test_numeros_primos(n):
    assert es_primo(n) is True


@pytest.mark.parametrize("n", [0, 1, 4, 9, 15, 100])
def test_numeros_no_primos(n):
    assert es_primo(n) is False


def test_negativos_no_son_primos():
    assert es_primo(-7) is False
