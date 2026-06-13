# test_inversiones.py
import pytest

from unittest.mock import patch
from inversiones import evaluar_estado
from inversiones import calcular_interes
from inversiones import procesar_inversion

def test_evaluar_estado_rechazo_antiguedad():
    # R6: Riesgo Alto, antiguedad 2 meses -> RECHAZADA
    assert evaluar_estado(500, 1000, "Alto", 2) == "RECHAZADA"

def test_evaluar_estado_riesgosa():
    # R5: 600 es más del 50% de 1000 -> INVERSION_RIESGOSA
    assert evaluar_estado(600, 1000, "Bajo", 5) == "INVERSION_RIESGOSA"

def test_evaluar_estado_rechazo_saldo():
    # R7.1: Capital mayor al saldo -> RECHAZADA
    assert evaluar_estado(2000, 1000, "Bajo", 5) == "RECHAZADA"

def test_calcular_interes_exitoso():
    # R1: 1000 al 5% (0.05) por 12 meses.
    assert round(calcular_interes(1000, 0.05, 12), 2) > 1000

def test_calcular_interes_excepciones():
    # R3: Plazo menor a 12 lanza error
    with pytest.raises(ValueError, match="plazo mínimo es de 12 meses"):
        calcular_interes(1000, 0.05, 6)

@patch('inversiones.evaluar_estado')
@patch('inversiones.calcular_interes')
def test_procesar_inversion_integra_exito(mock_interes, mock_estado):
    # Simular las respuestas
    mock_estado.return_value = "INVERSION_ESTABLE"
    mock_interes.return_value = 1250.75
    
    resultado = procesar_inversion(100, 1000, "Bajo", 5, 12)
    
    assert resultado["nuevo_estado"] == "INVERSION_ESTABLE"
    assert resultado["folio_aprobacion"] == "BE-1251" # R9 Folio esperado

def test_procesar_inversion_integra_rechazo():
    # R8 y R9: Si se rechaza, folio es None
    resultado = procesar_inversion(5000, 1000, "Bajo", 5, 12)
    assert resultado["folio_aprobacion"] is None