import pandas as pd
from sqlalchemy import create_engine

# Configuración de conexión
DB_HOST = "bore.pub"
DB_PORT = "56685"
DB_NAME = "logistica_db"
DB_USER = "postgres"
DB_PASSWORD = "biblioteca2024"

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def generar_alertas():
    print("🔔 Verificando alertas de inventario y logística...\n")
    try:
        engine = create_engine(DATABASE_URL)
        
        # 1. Alerta de Stock Bajo (Inventario <= 10 unidades)
        query_inventario = """
            SELECT p.nombre, i.almacen_id, i.stock_actual
            FROM inventario i
            JOIN productos p ON i.producto_id = p.producto_id
            WHERE i.stock_actual <= 10;
        """
        df_stock = pd.read_sql(query_inventario, engine)
        
        print("⚠️  ALERTAS DE STOCK BAJO:")
        if not df_stock.empty:
            print(df_stock.to_string(index=False))
        else:
            print("   ✅ Todo el stock se encuentra en niveles normales.")
            
        print("\n" + "="*50 + "\n")
        
        # 2. Alerta de Transportistas con Alto Nivel de Incidentes
        query_transportistas = """
            SELECT nombre, incidentes_ultimos_30d, rating
            FROM transportistas
            WHERE incidentes_ultimos_30d > 2;
        """
        df_transp = pd.read_sql(query_transportistas, engine)
        
        print("🚚 ALERTAS DE TRANSPORTISTAS (Incidentes > 2):")
        if not df_transp.empty:
            print(df_transp.to_string(index=False))
        else:
            print("   ✅ Ningún transportista supera el límite de incidentes.")

    except Exception as e:
        print(f"❌ Error al consultar alertas: {e}")

if __name__ == "__main__":
    generar_alertas()
