# 📊 People Analytics — Cadena de Retail

Proyecto de análisis de datos de Recursos Humanos para una cadena de retail ficticia, construido de extremo a extremo: generación de datos, modelado en base de datos, análisis con SQL y visualización en un dashboard interactivo.

> ⚠️ **Nota:** Los datos son **sintéticos** (generados con Python). No corresponden a ninguna empresa real. El objetivo del proyecto es demostrar el flujo completo de trabajo de un analista de datos / BI.

---

## 🎯 Objetivo

Analizar los principales indicadores de People Analytics de una operación multi-sucursal —**rotación, headcount, permanencia, compensaciones y cobertura de vacantes**— y transformarlos en información accionable a través de un dashboard.

---

## 🛠️ Stack tecnológico

| Etapa | Herramienta |
|-------|-------------|
| Generación de datos | Python (pandas, numpy) |
| Base de datos | PostgreSQL |
| Consulta / análisis | SQL |
| Visualización | Power BI |
| Exploración | Jupyter Notebook |

---

## 📁 Estructura del repositorio

```
retail-people-analytics/
├── README.md                  # Este archivo
├── src/                       # Scripts de generación de datos (Python)
│   ├── sucursales.py
│   ├── empleados.py
│   └── vacantes.py
├── data/                      # Datasets sintéticos generados (CSV)
├── sql/                       # Consultas analíticas
├── notebook/                  # Exploración y desarrollo (Jupyter)
└── dashboard/                 # Dashboard de Power BI + captura
    ├── retail-people-analytics.pbix
    └── dashboard.png
```

---

## 📈 Dashboard

![Dashboard de People Analytics](dashboard/dashboard.png)

El dashboard incluye:
- **KPIs principales:** total de empleados, tasa de rotación, bajas y días promedio de cobertura de vacantes.
- **Rotación por región:** identifica las zonas con mayor rotación.
- **Compensaciones:** salario promedio por puesto.
- **Permanencia:** distribución de las bajas según su tiempo en la empresa.

---

## 🔍 Hallazgo principal

Analizando la permanencia de los empleados que causaron baja, se detectó que una proporción relevante de las salidas ocurre en los **primeros 90 días** de trabajo. Al normalizar por tiempo, este periodo concentra la rotación más intensa, lo que apunta a un posible problema de **onboarding o retención temprana**.

Este tipo de insight permitiría a un área de RRHH **enfocar sus esfuerzos de retención en el periodo crítico inicial**, en lugar de dispersarlos a lo largo de todo el ciclo de vida del empleado.

---

## ⚙️ Cómo reproducir el proyecto

1. **Generar los datos** (requiere Python con pandas y numpy):
   ```bash
   python src/sucursales.py
   python src/empleados.py
   python src/vacantes.py
   ```
   Esto crea los CSV en la carpeta `data/`.

2. **Cargar en PostgreSQL:** crear las tablas y cargar los CSV con `\copy` (ver scripts en `sql/`).

3. **Analizar:** ejecutar las consultas de `sql/` para calcular los indicadores.

4. **Visualizar:** abrir el archivo `.pbix` de `dashboard/` en Power BI Desktop.

---

## 📚 Conceptos aplicados

- **Modelado de datos:** tablas relacionadas con integridad referencial (claves foráneas), esquema estrella.
- **SQL analítico:** `JOIN`, `GROUP BY`, agregados, `CASE WHEN`, cálculos con fechas.
- **Datos coherentes:** fechas que respetan la lógica de negocio; distribuciones realistas.
- **DAX:** medidas y columnas calculadas en Power BI.
- **Storytelling con datos:** visualización orientada a resaltar el hallazgo clave.

---

## 📌 Sobre el proyecto

Este proyecto lo desarrollé con el propósito de **aprender de primera mano el flujo de trabajo completo de un analista de datos** y adentrarme en el mundo del análisis y la ciencia de datos. La idea fue recorrer todas las etapas de un proyecto real —desde la generación y modelado de datos, pasando por el análisis con SQL, hasta la visualización en un dashboard— para entender cómo se conectan las piezas y cómo se transforma la información cruda en insights accionables.

Más que un resultado, representa mi proceso de aprendizaje práctico y mi interés por crecer profesionalmente en esta área.

---

## 👤 Sobre mí

Soy **Ingeniero en Informática** con un fuerte interés en la **ciencia de datos y el análisis de datos**. Me apasiona transformar datos en información útil para la toma de decisiones y estoy en constante aprendizaje de nuevas herramientas y técnicas del área.

- 💼 LinkedIn: [GermanHv](https://www.linkedin.com/in/germanhv/)