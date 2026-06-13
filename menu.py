import os
import pytest
import time

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    while True:
        limpiar_pantalla()
        print("="*50)
        print("   SISTEMA PAYFLOW - EQUIPO 1 (Genaro y Omar)")
        print("="*50)
        print("1. Ejecutar Suite de Pruebas Completa (Pytest)")
        print("2. Generar Reporte de Cobertura HTML")
        print("3. Salir")
        print("="*50)
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == '1':
            limpiar_pantalla()
            print("Ejecutando pruebas unitarias y E2E de PayFlow...\n")
            pytest.main(["-v"])
            input("\nPresione Enter para continuar...")
            
        elif opcion == '2':
            limpiar_pantalla()
            print("Generando reporte de cobertura...\n")
            os.system("pytest --cov=. --cov-report=html")
            print("\n¡Reporte generado! Busque la carpeta 'htmlcov' y abra 'index.html'.")
            input("\nPresione Enter para continuar...")
            
        elif opcion == '3':
            print("\Saliendo del menú")
            time.sleep(1)
            break
        else:
            print("\nOpción no válida. Intente de nuevo")
            time.sleep(1)

if __name__ == "__main__":
    mostrar_menu()