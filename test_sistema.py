import pytest

from sistema import login, es_par, dividir, promedio, calcular_total, password_valida


def test_login_correcto():
    assert login("admin", "1234") == True

def test_login_usuario_incorrecto():
    assert login("user", "1234") == False

def test_login_password_incorrecta():
    assert login("admin", "0000") == False

def test_login_vacio():
    assert login("", "") == False



@pytest.mark.parametrize("numero, resultado", [
    (2, True),
    (3, False), 
    (0, True)
])
def test_es_par(numero, resultado):
    assert es_par(numero) == resultado



def test_dividir():
    assert dividir(10, 2) == 5

def test_dividir_por_cero():
    with pytest.raises(ZeroDivisionError):
        dividir(10, 0)



def test_promedio_normal():
    assert promedio([10, 20, 30]) == 20

def test_promedio_vacia():
    with pytest.raises(ZeroDivisionError):
        promedio([])


def test_calcular_total_lista():
    assert calcular_total([10, 20, 30]) == 60

def test_calcular_total_lista_vacia():
    assert calcular_total([]) == 0

def test_calcular_total_datos_invalidos():
    with pytest.raises(TypeError):
        calcular_total([10, "a", 30])


def test_password_valida():
    assert password_valida("1234") == True

def test_password_corta():
    assert password_valida("123") == False

def test_password_vacia():
    assert password_valida("") == False