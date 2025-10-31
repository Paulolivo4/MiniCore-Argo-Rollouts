
-- Crear tablas
CREATE TABLE IF NOT EXISTS vendedores (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ventas (
    id INTEGER PRIMARY KEY,
    fecha_venta TEXT NOT NULL,
    vendedor_id INTEGER NOT NULL,
    cuota_monto REAL NOT NULL,
    FOREIGN KEY (vendedor_id) REFERENCES vendedores (id)
);

CREATE TABLE IF NOT EXISTS reglas (
    id INTEGER PRIMARY KEY,
    monto_minimo REAL NOT NULL,
    porcentaje_comision REAL NOT NULL
);


-- Insertar datos iniciales
BEGIN TRANSACTION;

-- Insertar vendedores
INSERT INTO vendedores (nombre) VALUES
    ('Perico P'),
    ('Zoila B'),
    ('Aquiles C'),
    ('Johny M');

-- Insertar ventas
INSERT INTO ventas (fecha_venta, vendedor_id, cuota_monto) VALUES
    ('2025-05-21', 1, 400.00),
    ('2025-05-29', 2, 600.00),
    ('2025-06-03', 2, 200.00),
    ('2025-06-09', 1, 300.00),
    ('2025-06-11', 3, 900.00),
    ('2025-06-15', 4, 1000.00),
    ('2025-06-20', 1, 1200.00),
    ('2025-06-25', 2, 800.00),
    ('2025-07-01', 3, 500.00),
    ('2025-07-05', 4, 700.00);

-- Insertar reglas de comisión
INSERT INTO reglas (monto_minimo, porcentaje_comision) VALUES
    (1000, 0.115),
    (800, 0.10),
    (600, 0.06),
    (500, 0.08);

COMMIT;