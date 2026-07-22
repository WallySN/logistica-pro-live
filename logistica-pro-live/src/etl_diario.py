import os
import glob
import pandas as pd
from sqlalchemy import create_engine

DB_HOST = "bore.pub"
DB_PORT = "56685"
DB_NAME = "logistica_db"
DB_USER = "postgres"
DB_PASSWORD = "biblioteca2024"

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def cargar_datos_excel():
    print("🚀 Iniciando proceso ETL...")
    archivos = glob.glob("datos/*.xlsx")
    
    if not archivos:
        print("❌ No se encontró ningún archivo .xlsx en la carpeta 'datos/'.")
        return

    ruta_excel = archivos[0]
    print(f"📁 Archivo detectado: {ruta_excel}")
    
    try:
        engine = create_engine(DATABASE_URL)
        print("🔌 Conectando a la base de datos...")
        xls = pd.ExcelFile(ruta_excel)
        
        print(f"📋 Hojas encontradas en el Excel: {xls.sheet_names}\n")
        
        for hoja in xls.sheet_names:
            print(f"⏳ Procesando hoja '{hoja}'...")
            df = pd.read_excel(xls, sheet_name=hoja)
            nombre_tabla = hoja.lower().strip()
            
            print(f"   Subiendo {len(df)} filas a la tabla '{nombre_tabla}'...")
            df.to_sql(nombre_tabla, engine, if_exists='append', index=False)
            print(f"   ✅ Tabla '{nombre_tabla}' cargada exitosamente.")
            
        print("\n🎉 ¡Proceso ETL finalizado con éxito!")

    except Exception as e:
        print(f"\n❌ Error durante el proceso ETL: {e}")

if __name__ == "__main__":
    cargar_datos_excel()
