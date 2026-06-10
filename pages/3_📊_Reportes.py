import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import date

# Configuración de página
st.set_page_config(
    page_title="Reportes",
    page_icon="📊",
    layout="wide"
)

# Título principal
st.title("📊 Dashboards y Reportes")

# KPIs
st.subheader("📈 Indicadores Principales")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Ventas Totales",
        value="$125,000",
        delta="+12%"
    )

with col2:
    st.metric(
        label="Clientes Activos",
        value="350",
        delta="+25"
    )

with col3:
    st.metric(
        label="Productos Vendidos",
        value="1,280",
        delta="+8%"
    )

st.divider()

# Selector de fechas
st.subheader("📅 Filtro de Fechas")

rango_fechas = st.date_input(
    "Selecciona un rango de fechas",
    value=(date(2024, 1, 1), date(2024, 12, 31))
)

# Datos de ejemplo
meses = [
    "Ene", "Feb", "Mar", "Abr", "May", "Jun",
    "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"
]

ventas = [
    12000, 15000, 13500, 18000,
    21000, 19500, 23000, 25000,
    24000, 27000, 29000, 32000
]

df = pd.DataFrame({
    "Mes": meses,
    "Ventas": ventas
})

# Gráfico de líneas
st.subheader("📉 Ventas por Mes")

fig, ax = plt.subplots(figsize=(10, 4))

ax.plot(
    df["Mes"],
    df["Ventas"],
    marker="o",
    linewidth=2.5
)

ax.set_title("Evolución de Ventas")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas ($)")
ax.grid(True)

st.pyplot(fig)
plt.close(fig)

# Tabla de datos
st.subheader("📋 Resumen de Datos")
st.dataframe(df, use_container_width=True)

# Descarga del reporte
csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Descargar Reporte CSV",
    data=csv,
    file_name="reporte_ventas.csv",
    mime="text/csv"
)