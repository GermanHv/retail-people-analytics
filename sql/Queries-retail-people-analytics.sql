-- Empleados totales por region
SELECT
    s.region,
    COUNT(*) AS total_empleados
FROM empleados e
JOIN sucursales s ON e.id_sucursal = s.id_sucursal
GROUP BY s.region
ORDER BY total_empleados DESC;

-- Rotación general simple
SELECT
    COUNT(*) AS total,
    COUNT(fecha_baja) AS bajas,
    ROUND(COUNT(fecha_baja) * 100.0 / COUNT(*), 1) AS tasa_rotacion_pct
FROM empleados;

-- Rotación por región
SELECT
    s.region,
    COUNT(*) AS total,
    COUNT(e.fecha_baja) AS bajas,
    ROUND(COUNT(e.fecha_baja) * 100.0 / COUNT(*), 1) AS tasa_rotacion_pct
FROM empleados e
JOIN sucursales s ON e.id_sucursal = s.id_sucursal
GROUP BY s.region
ORDER BY tasa_rotacion_pct DESC;

-- ¿cuánto tiempo dura la gente antes de irse?
-- Paso 1 — Calcular la permanencia de cada baja:
SELECT
    id_empleado,
    puesto,
    fecha_ingreso,
    fecha_baja,
    fecha_baja - fecha_ingreso AS dias_trabajados
FROM empleados
WHERE fecha_baja IS NOT NULL
ORDER BY dias_trabajados;

-- Paso 2 — Cuantificar el patrón (agrupando por rangos de permanencia):
SELECT
    CASE
        WHEN fecha_baja - fecha_ingreso <= 90 THEN '0-90 dias'
        WHEN fecha_baja - fecha_ingreso <= 180 THEN '91-180 dias'
        WHEN fecha_baja - fecha_ingreso <= 365 THEN '181-365 dias'
        ELSE 'mas de 365 dias'
    END AS rango_permanencia,
    COUNT(*) AS num_bajas
FROM empleados
WHERE fecha_baja IS NOT NULL
GROUP BY rango_permanencia
ORDER BY num_bajas DESC;
-- Qué puesto renuncia más?
SELECT
    puesto,
    COUNT(*) AS bajas,
    ROUND(AVG(fecha_baja - fecha_ingreso), 0) AS promedio_dias
FROM empleados
WHERE fecha_baja IS NOT NULL
GROUP BY puesto
ORDER BY promedio_dias;

-- Estatus de empleados
SELECT
    e.id_empleado,
    e.id_sucursal,
    s.ciudad,
    s.region,
    e.puesto,
    e.genero,
    e.edad,
    e.fecha_ingreso,
    e.fecha_baja,
    e.motivo_baja,
    e.salario,
    CASE WHEN e.fecha_baja IS NULL THEN 'Activo' ELSE 'Baja' END AS estatus,
    e.fecha_baja - e.fecha_ingreso AS dias_trabajados
FROM empleados e
JOIN sucursales s ON e.id_sucursal = s.id_sucursal;

-- export
SELECT * FROM sucursales;
SELECT * FROM vacantes;