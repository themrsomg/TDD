# test_presupuesto.py
import pytest
from presupuesto import validar_presupuesto

@pytest.mark.parametrize("pmt, ahorro, serv, susc, ocio, est_esp, alerta_esp", [
    (50, 100, 50, 50, 50, "EJERCICIO_DEFICIT", []),
    (150, 100, 200, 50, 50, "EJERCICIO_DEFICIT", ["Déficit detectado en Servicios"]),
    (300, 100, 100, 200, 50, "EJERCICIO_DEFICIT", ["Déficit detectado en Suscripciones"]),
    (400, 100, 100, 100, 200, "EJERCICIO_DEFICIT", ["Déficit detectado en Ocio"]),
    (1000, 100, 100, 100, 100, "EJERCICIO", []),
])

def test_prioridades_payflow(pmt, ahorro, serv, susc, ocio, est_esp, alerta_esp):
    estado, alertas = validar_presupuesto(pmt, ahorro, serv, susc, ocio)
    assert estado == est_esp
    assert alertas == alerta_esp