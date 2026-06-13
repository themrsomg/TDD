# validador_spei.py
def validar_transferencia(monto, hora, tipo_cuenta, token_activo=False):
    if tipo_cuenta == "Misma":
        return "APROBADA"
    
    if tipo_cuenta == "Crédito":
        if 9 <= hora < 18:
            return "APROBADA"
        else:
            return "RECHAZADA_POR_POLITICA"
        
    if tipo_cuenta == "Débito":
        if monto < 5000:
            return "APROBADA"
        else:
            if token_activo == True:
                return "APROBADA"
            else:
                return "RECHAZADA_POR_POLITICA"
