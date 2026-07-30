import pandas as pd
import numpy as np

np.random.seed(42)
hoy = pd.Timestamp("2026-06-15")   

sucursales = pd.read_csv("data/sucursales.csv", parse_dates=["fecha_apertura"])

n_vac = 800   # número de vacantes históricas

puestos = ["cajero", "almacenista", "supervisor", "gerente_tienda"]
probs = [0.50, 0.30, 0.15, 0.05]

vacantes = pd.DataFrame({
    "id_vacante": range(1, n_vac + 1),
    "id_sucursal": np.random.choice(sucursales["id_sucursal"], size=n_vac),
    "puesto": np.random.choice(puestos, size=n_vac, p=probs),
})

# fecha_apertura de la vacante: un día al azar entre 2022 y hoy
vacantes["fecha_apertura"] = pd.to_datetime(
    np.random.choice(pd.date_range("2022-01-01", hoy), size=n_vac)
)

# ¿Cuántos días tardó en cubrirse? (rápido para cajeros, lento para gerentes)
dias_cobertura = np.random.exponential(scale=30, size=n_vac).astype(int)

# Ejercicio C: ¿cuáles siguen abiertas? (~20%). Pista: usa np.random.choice
#              con [True, False] como hiciste con se_fue
sigue_abierta = np.random.choice([True, False], size=n_vac, p=[0.20, 0.80])

vacantes["fecha_cobertura"] = vacantes["fecha_apertura"] + pd.to_timedelta(dias_cobertura, unit="D")
# Las que siguen abiertas: fecha_cobertura = nulo
vacantes.loc[sigue_abierta, "fecha_cobertura"] = pd.NaT

futuro = vacantes["fecha_cobertura"] > hoy
vacantes.loc[futuro, "fecha_cobertura"] = pd.NaT

vacantes.to_csv("data/vacantes.csv", index=False)