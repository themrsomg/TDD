#test_validador.py
import pytest
from validador_spei import validar_transferencia

@pytest.mark.parametrize("monto, hora, tipo_cuenta, token_activo, esperado", [
    (10000, 3, "Misma", False, "APROBADA"),
    (10000, 14, "Crédito", False, "APROBADA"),
    (10000, 20, "Crédito", False, "RECHAZADA_POR_POLITICA"),
    (4141, 10, "Débito", False, "APROBADA"),
    (6767, 10, "Débito", True, "APROBADA"),
    (6767, 10, "Débito", False, "RECHAZADA_POR_POLITICA"),
])

def test_validar_transferencia_spei(monto, hora, tipo_cuenta, token_activo, esperado):
    
    assert validar_transferencia(monto, hora, tipo_cuenta, token_activo) == esperado