-- Local demonstration only. Do not execute against production.
CREATE TABLE IF NOT EXISTS localidades (
  nombre VARCHAR(150) PRIMARY KEY,
  distancia_km DECIMAL(10,2) NOT NULL,
  tiene_peaje BOOLEAN NOT NULL DEFAULT FALSE
);
CREATE TABLE IF NOT EXISTS servicios (
  id INT PRIMARY KEY,
  nombre VARCHAR(150) NOT NULL,
  tarifa_hora DECIMAL(10,2) NOT NULL
);
CREATE TABLE IF NOT EXISTS presupuestos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre_cliente VARCHAR(150) NOT NULL,
  telefono VARCHAR(40),
  email VARCHAR(254),
  localidad VARCHAR(150),
  servicio_id INT NOT NULL,
  horas_estimadas DECIMAL(10,2) NOT NULL,
  total_presupuestado DECIMAL(12,2) NOT NULL,
  estatus VARCHAR(30) NOT NULL DEFAULT 'pendiente',
  fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (servicio_id) REFERENCES servicios(id)
);
INSERT IGNORE INTO localidades VALUES ('mieres', 0, FALSE), ('oviedo', 20, FALSE);
INSERT IGNORE INTO servicios VALUES (1, 'Limpieza demo', 19.00), (2, 'Fin de obra demo', 25.00);
