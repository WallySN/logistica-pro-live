import sys
from src.conexion import obtener_conexion
from src.etl_diario import cargar_datos_excel
from src.alertas import generar_alertas

def menu():
    while True:
        print("\n" + "="*45)
        print("    📦 SISTEMA DE GESTIÓN LOGÍSTICA PRO 📦    ")
        print("="*45)
        print("1. Probar Conexión a PostgreSQL")
        print("2. Ejecutar Proceso ETL (Cargar Excel)")
        print("3. Generar Alertas del Sistema")
        print("4. Salir")
        print("="*45)
        
        opcion = input("Selecciona una opción (1-4): ").strip()
        
        if opcion == "1":
            print("\n🔍 Comprobando conexión...")
            conn = obtener_conexion()
            if conn:
                conn.close()
        elif opcion == "2":
            print("\n🔄 Iniciando ETL...")
            cargar_datos_excel()
        elif opcion == "3":
            print("\n🔔 Consultando Alertas...")
            generar_alertas()
        elif opcion == "4":
            print("\n👋 ¡Hasta luego! Cerrando el sistema...")
            sys.exit()
        else:
            print("\n❌ Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    menu()
