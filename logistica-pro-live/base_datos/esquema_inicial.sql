-- Limpieza preventiva de tablas si ya existen
DROP TABLE IF EXISTS incidentes_transporte CASCADE;
DROP TABLE IF EXISTS devoluciones CASCADE;
DROP TABLE IF EXISTS inventario CASCADE;
DROP TABLE IF EXISTS ventas CASCADE;
DROP TABLE IF EXISTS transportistas CASCADE;
DROP TABLE IF EXISTS proveedores CASCADE;
DROP TABLE IF EXISTS almacenes CASCADE;
DROP TABLE IF EXISTS clientes CASCADE;
DROP TABLE IF EXISTS productos CASCADE;

-- 1. TABLA PRODUCTOS
CREATE TABLE productos (
    producto_id VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    categoria VARCHAR(50),
    precio NUMERIC(10, 2),
    peso_kg NUMERIC(6, 2),
    fragilidad INT,
    tasa_devolucion_historica NUMERIC(4, 2),
    temporada_alta VARCHAR(20),
    stock_minimo INT
);

-- 2. TABLA CLIENTES
CREATE TABLE clientes (
    cliente_id VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    tipo VARCHAR(20),
    zona VARCHAR(20),
    score_riesgo INT,
    antiguedad_dias INT,
    frecuencia_compra_mes NUMERIC(5, 2),
    canal_preferido VARCHAR(20)
);

-- 3. TABLA ALMACENES
CREATE TABLE almacenes (
    almacen_id VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    zona VARCHAR(20),
    capacidad_total INT,
    capacidad_usada INT,
    eficiencia_operativa INT,
    proveedores_activos INT
);

-- 4. TABLA PROVEEDORES
CREATE TABLE proveedores (
    proveedor_id VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    pais VARCHAR(50),
    tiempo_entrega_dias INT,
    confiabilidad INT,
    tipo_transporte VARCHAR(30),
    costo_kg NUMERIC(8, 2)
);

-- 5. TABLA TRANSPORTISTAS
CREATE TABLE transportistas (
    transportista_id VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    tipo_vehiculo VARCHAR(30),
    zona_cobertura VARCHAR(20),
    incidentes_ultimos_30d INT,
    rating INT,
    promedio_entrega_horas NUMERIC(6, 2)
);

-- 6. TABLA VENTAS
CREATE TABLE ventas (
    venta_id VARCHAR(10) PRIMARY KEY,
    fecha_hora TIMESTAMP NOT NULL,
    cliente_id VARCHAR(10) REFERENCES clientes(cliente_id),
    producto_id VARCHAR(10) REFERENCES productos(producto_id),
    cantidad INT NOT NULL,
    precio_total NUMERIC(10, 2) NOT NULL,
    almacen_id VARCHAR(10) REFERENCES almacenes(almacen_id),
    transportista_id VARCHAR(10) REFERENCES transportistas(transportista_id),
    estado VARCHAR(20),
    probabilidad_devolucion NUMERIC(4, 2)
);

-- 7. TABLA DEVOLUCIONES
CREATE TABLE devoluciones (
    devolucion_id VARCHAR(10) PRIMARY KEY,
    venta_id VARCHAR(10) REFERENCES ventas(venta_id),
    fecha_devolucion TIMESTAMP NOT NULL,
    motivo VARCHAR(50),
    monto_reembolso NUMERIC(10, 2),
    estado VARCHAR(20)
);

-- 8. TABLA INCIDENTES_TRANSPORTE
CREATE TABLE incidentes_transporte (
    incidente_id VARCHAR(10) PRIMARY KEY,
    venta_id VARCHAR(10) REFERENCES ventas(venta_id),
    transportista_id VARCHAR(10) REFERENCES transportistas(transportista_id),
    tipo_incidente VARCHAR(50),
    gravedad INT,
    costo_incidente NUMERIC(10, 2),
    fecha_incidente TIMESTAMP NOT NULL
);

-- 9. TABLA INVENTARIO
CREATE TABLE inventario (
    producto_id VARCHAR(10) REFERENCES productos(producto_id),
    almacen_id VARCHAR(10) REFERENCES almacenes(almacen_id),
    stock_actual INT,
    stock_disponible INT,
    dias_stock_restante INT,
    alerta_reorden BOOLEAN,
    PRIMARY KEY (producto_id, almacen_id)
);