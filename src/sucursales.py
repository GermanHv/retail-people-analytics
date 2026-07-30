import pandas as pd
import numpy as np

np.random.seed(42)

ciudades = ["CDMX", "Guadalajara", "Monterrey", "Puebla", "Querétaro", "Mérida"]
regiones = {"CDMX": "Centro", "Guadalajara": "Occidente", "Monterrey": "Norte",
            "Puebla": "Centro", "Querétaro": "Centro", "Mérida": "Sur"}
probs =    [0.35,   0.15,          0.15,        0.13,     0.12,        0.10]

sucursales = pd.DataFrame({
    "id_sucursal": range(1, 51),
    "ciudad": np.random.choice(ciudades, size=50, p=probs),
})
sucursales["region"] = sucursales["ciudad"].map(regiones)
sucursales["fecha_apertura"] = pd.to_datetime(
    np.random.choice(pd.date_range("2018-01-01", "2024-06-01"), size=50)
)

sucursales.to_csv("data/sucursales.csv", index=False)