import os
import pytest
import time

from presupuesto import validar_presupuesto
from payflow_pago import procesar_pago as procesar_pago_e2e

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def simulacion_presupuesto():
    limpiar_pantalla()
    print("--- Configuración de Presupuesto ---")
    try:
        pmt = float(input("Ingrese su Presupuesto Mensual Total (PMT): $"))
        ahorro = float(input("Ingrese su Meta de Ahorro: $"))
        servicios = float(input("Ingrese su histórico de Servicios: $"))
        suscripciones = float(input("Ingrese sus Suscripciones Fijas: $"))
        ocio = float(input("Ingrese su histórico de Ocio: $"))
        
        estado, alertas = validar_presupuesto(pmt, ahorro, servicios, suscripciones, ocio)
        
        print(f"\n[RESULTADO] Estado financiero: {estado}")
        if alertas:
            print("[ALERTAS DE DÉFICIT]:")
            for alerta in alertas:
                print(f" - {alerta}")
        elif estado == "EJERCICIO":
            print("¡Felicidades! Su PMT cubre todas sus prioridades financieras.")
            
    except ValueError as e:
        print(f"\n[ERROR DE INTEGRIDAD]: {e}")
    
    input("\nPresione Enter para regresar al menú...")

def simulacion_pagos():
    limpiar_pantalla()
    print("--- Procesamiento de Pagos E2E ---")
    try:
        saldo_inicial = float(input("Ingrese el saldo disponible en su cuenta: $"))
        cuenta = {"id": 1, "saldo": saldo_inicial}
        
        print("\nConceptos válidos: Renta, Internet, Luz")
        concepto = input("Ingrese el concepto a pagar: ")
        monto = float(input("Ingrese el monto a pagar: $"))
        
        resultado = procesar_pago_e2e(cuenta, concepto, monto)
        
        print("\n[RESULTADO DE LA TRANSACCIÓN]")
        print(f"Estado: {resultado.get('estado')}")
        print(f"Mensaje: {resultado.get('mensaje')}")
        
        if resultado.get('folio'):
            print(f"Folio de comprobante: {resultado.get('folio')}")
            print(f"Saldo restante en cuenta: ${resultado.get('saldo_actual')}")
            
    except ValueError:
        print("\n[ERROR]: Por favor ingrese valores numéricos válidos.")
        
    input("\nPresione Enter para regresar al menú...")

def mostrar_menu():
    while True:
        limpiar_pantalla()
        print("="*55)
        print("   SISTEMA PAYFLOW")
        print("="*55)
        print("1. Ejecutar Módulo de Presupuesto (Validación)")
        print("2. Ejecutar Módulo de Pagos de Servicios (Cobros E2E)")
        print("3. Ejecutar la Suite de Pruebas Completa (Pytest)")
        print("4. Generar Reportes de Cobertura (HTML)")
        print("5. Salir")
        print("="*55)
        
        opcion = input("\nSeleccione una opción para la revisión: ")
        
        if opcion == '1':
            simulacion_presupuesto()
            
        elif opcion == '2':
            simulacion_pagos()
            
        elif opcion == '3':
            limpiar_pantalla()
            print("Ejecutando pruebas unitarias y de integración...\n")
            pytest.main(["-v"])
            input("\nPresione Enter para continuar...")
            
        elif opcion == '4':
            limpiar_pantalla()
            print("Generando reporte de cobertura...\n")
            os.system("pytest --cov=. --cov-report=html")
            print("\n¡Reporte HTML generado con éxito!")
            print("Por favor, abra el archivo 'index.html' dentro de la carpeta 'htmlcov'.")
            input("\nPresione Enter para continuar...")
            
        elif opcion == '5':
            print("\nCerrando sistema PayFlow.")
            time.sleep(1)
            break
            
        else:
            print("\nOpción no válida. Intente de nuevo.")
            time.sleep(1)

if __name__ == "__main__":
    mostrar_menu()