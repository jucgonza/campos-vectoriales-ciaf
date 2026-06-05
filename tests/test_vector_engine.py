import numpy as np
from vector_engine import green_circulo, stokes_circulo, campo_conservativo

'''
    Test: Comparación numérica vs analítica
'''
def test_green():
    _, num = green_circulo(2)
    assert abs(num - 24*np.pi) < 0.01

'''
    Test: área del círculo
'''
def test_stokes():
    _, num = stokes_circulo(2)
    assert abs(num - np.pi*4) < 0.01


'''
    Test: Valor exacto esperado
'''
def test_conservativo():
    _, num = campo_conservativo()
    assert abs(num - 3.0) < 1e-9


if __name__ == "__main__":
    test_green()
    test_stokes()
    test_conservativo()
    print("Tests OK")

