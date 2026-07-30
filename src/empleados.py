import pandas as pd
import numpy as np

# 1. Un solo seed para todo el proyecto
np.random.seed(42)
hoy = pd.Timestamp("2026-06-15")

# 2. Cargar dependencia
sucursales = pd.read_csv("data/sucursales.csv", parse_dates=["fecha_apertura"])

n = 2500

# 3. Data Frame de empleados
puestos = ["cajero", "almacenista", "supervisor", "gerente_tienda"]
probs =    [0.50,   0.30,          0.15,        0.05]

empleados = pd.DataFrame({
    "id_empleado": range(1, n + 1),
    "id_sucursal": np.random.choice(sucursales["id_sucursal"], size=n),
    "puesto": np.random.choice(puestos, size=n, p=probs),
    "genero": np.random.choice(["F", "M"], size=n, p=[0.5, 0.5]),
    "edad": np.random.randint(18, 55, size=n)  
})

# 4. Fecha de ingreso 
apertura_por_tienda = sucursales.set_index("id_sucursal")["fecha_apertura"]

empleados["fecha_apertura_tienda"] = empleados["id_sucursal"].map(apertura_por_tienda)

dias_extra = np.random.randint(0, 2000, size=n)
empleados["fecha_ingreso"] = empleados["fecha_apertura_tienda"] + pd.to_timedelta(dias_extra, unit="D")

# 5. Filtrar ingresos futuros (limpieza)
# Quitar ingresos futuros
empleados = empleados[empleados["fecha_ingreso"] <= hoy].copy()


# 6. Bajas y motivos
n_actual = len(empleados)
se_fue = np.random.choice([True, False], size=n_actual, p=[0.45, 0.55])

dias_hasta_baja = np.random.exponential(scale=400, size=n_actual).astype(int)

empleados["fecha_baja"] = pd.NaT
empleados.loc[se_fue, "fecha_baja"] = (
    empleados.loc[se_fue, "fecha_ingreso"]
    + pd.to_timedelta(dias_hasta_baja[se_fue], unit="D")
)

# Motivos de baja
motivos = ["renuncia_voluntaria", "mejor_oferta", "abandono", "despido", "fin_contrato"]
empleados["motivo_baja"] = pd.NA
empleados.loc[se_fue, "motivo_baja"] = np.random.choice(
    motivos, size=se_fue.sum(), p=[0.35, 0.25, 0.15, 0.10, 0.15]
)

# 7. Limpiar bajas futuras
futuro = empleados["fecha_baja"] > hoy
empleados.loc[futuro, "fecha_baja"] = pd.NaT
empleados.loc[futuro, "motivo_baja"] = pd.NA

# 8. Salarios
salario_base = {
    "cajero": 8000,
    "almacenista": 9500,
    "supervisor": 14000,
    "gerente_tienda": 22000,
}

base = empleados["puesto"].map(salario_base)

# Ruido: variación de ±15% para que no todos ganen exactamente igual
ruido = np.random.normal(1.0, 0.15, size=len(empleados))
empleados["salario"] = (base * ruido).round(0)

empleados.to_csv("data/empleados.csv", index=False)

