# inversiones.py
def evaluar_estado(capital, saldo, riesgo, antiguedad):
    # Guardias de rechazo
    if capital > saldo or (riesgo == "Alto" and antiguedad < 3):
        return "RECHAZADA"
        
    # Lógica de estados
    if capital > (saldo * 0.5):
        return "INVERSION_RIESGOSA"
    return "INVERSION_ESTABLE"

def calcular_interes(capital, tasa, meses):
    if meses < 12 or capital < 0:
        raise ValueError("El plazo mínimo es de 12 meses y el capital debe ser positivo.")
    
    # A = P(1+r)^n
    monto_final = capital * ((1 + tasa) ** meses)
    return monto_final

def procesar_inversion(capital, saldo, riesgo, antiguedad, meses):
    estado = evaluar_estado(capital, saldo, riesgo, antiguedad)
    
    if estado == "RECHAZADA":
        return {"monto_final": 0, "nuevo_estado": estado, "folio_aprobacion": None}
    
    tasa = 0.12 if riesgo == "Alto" else 0.05
    monto_final = calcular_interes(capital, tasa, meses)
    
    letra_perfil = "A" if riesgo == "Alto" else "B"
    letra_estado = "R" if estado == "INVERSION_RIESGOSA" else "E"
    
    folio = f"{letra_perfil}{letra_estado}-{round(monto_final)}"
    
    return {
        "monto_final": monto_final,
        "nuevo_estado": estado,
        "folio_aprobacion": folio
    }