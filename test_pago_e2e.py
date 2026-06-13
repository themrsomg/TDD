# test_pago_e2e.py
import pytest
from payflow_pago import procesar_pago

def test_concepto_invalido():
    # Escenario C: Concepto no autorizado
    cuenta = {"id": 1, "saldo": 2000.0}
    resultado = procesar_pago(cuenta, "Agua", 500.0)

    assert resultado["estado"] == "Rechazada"
    assert resultado["mensaje"] == "Concepto inválido"
    assert cuenta["saldo"] == 2000.0

def test_saldo_insuficiente_por_comision():
    # Escenario B: Saldo insuficiente por sumar la comisión
    cuenta = {"id": 2, "saldo": 1010.0}
    resultado = procesar_pago(cuenta, "Luz", 1000.0)

    assert resultado["estado"] == "Rechazada"
    assert resultado["mensaje"] == "Fondos Insuficientes"
    assert cuenta["saldo"] == 1010.0

def test_pago_exitoso_renta():
    # Escenario A: Pago exitoso descontando monto + comisión
    cuenta = {"id": 3, "saldo": 5000.0}
    resultado = procesar_pago(cuenta, "Renta", 3500.0)

    assert resultado["estado"] == "Exitoso"
    assert resultado["saldo_actual"] == 1485.0
    assert resultado["folio"].startswith("PAGO-RENTA-")
    assert cuenta["saldo"] == 1485.0

def test_pago_exitoso_internet_sin_comision():
    # Escenario D: Nueva regla, Internet exenta de comisión ($0.00).
    cuenta = {"id": 4, "saldo": 1000.0}
    
    resultado = procesar_pago(cuenta, "Internet", 1000.0)

    assert resultado["estado"] == "Exitoso"
    assert resultado["saldo_actual"] == 0.0
    assert resultado["folio"].startswith("PAGO-INTERNET-")
    assert cuenta["saldo"] == 0.0
    