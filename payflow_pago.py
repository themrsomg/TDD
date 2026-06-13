# payflow_pago.py
import time

# Función A (Capa Superior)
def validar_disponibilidad(saldo, monto, comision):
    return saldo >= (monto + comision)

# Función B (Capa Inferior)
def aplicar_descuento(saldo, monto, comision):
    return saldo - monto - comision

# Función C (Capa Media)
def generar_comprobante(concepto):
    return f"PAGO-{concepto.upper()}-{int(time.time())}"

def procesar_pago(cuenta, concepto, monto):
    conceptos_validos = ["Renta", "Internet", "Luz"]
    
    if concepto == "Internet":
        comision = 0.0
    else:
        comision = 15.0
    
    if concepto not in conceptos_validos:
        return {"estado": "Rechazada", "mensaje": "Concepto inválido", "folio": None}
        
    if not validar_disponibilidad(cuenta["saldo"], monto, comision):
        return {"estado": "Rechazada", "mensaje": "Fondos Insuficientes", "folio": None}
        
    nuevo_saldo = aplicar_descuento(cuenta["saldo"], monto, comision)
    cuenta["saldo"] = nuevo_saldo
    
    folio = generar_comprobante(concepto)
    
    return {
        "estado": "Exitoso",
        "mensaje": "Pago realizado",
        "saldo_actual": nuevo_saldo,
        "folio": folio
    }