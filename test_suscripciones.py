# test_suscripciones.py
import pytest
from procesador_pagos import procesar_pago

@pytest.mark.parametrize("saldo, costo, activa, vencida, vip, esperado", [
    (50, 100, True, False, False, "PAGO_RECHAZADO"),
    (200, 100, False, False, False, "PAGO_RECHAZADO"),
    (200, 100, True, False, False, "PAGO_EXITOSO"),
    (200, 100, True, True, True, "PAGO_CON_ADVERTENCIA"),
    (200, 100, True, True, False, "PAGO_RECHAZADO"),
])
def test_matriz_payflow(saldo, costo, activa, vencida, vip, esperado):
    assert procesar_pago(saldo, costo, activa, vencida, vip) == esperado