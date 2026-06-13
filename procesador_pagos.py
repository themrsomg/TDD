# procesador_pagos.py
def procesar_pago(saldo, costo, cuenta_activa, tarjeta_vencida, es_vip):
    if not cuenta_activa:
        return "PAGO_RECHAZADO"
    if saldo < costo:
        return "PAGO_RECHAZADO"
    
    if tarjeta_vencida:
        if es_vip:
            return "PAGO_CON_ADVERTENCIA"
        return "PAGO_RECHAZADO"
        
    return "PAGO_EXITOSO"