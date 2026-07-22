import psycopg2

DB_HOST = "bore.pub"
DB_PORT = "56685"
DB_NAME = "logistica_db"
DB_USER = "postgres"
DB_PASSWORD = "biblioteca2024"

def obtener_conexion():
    try:
        conexion = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        print("¡Conexión exitosa a PostgreSQL mediante bore!")
        return conexion
    except Exception as error:
        print(f"Error al conectar con la base de datos: {error}")
        return None

if __name__ == "__main__":
    conn = obtener_conexion()
    if conn:
        conn.close()