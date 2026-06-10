import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configuración de la página
st.set_page_config(
    page_title="Productos",
    page_icon="📦",
    layout="wide"
)

# Título principal
st.title("📦 Catálogo de Productos")

# Imagen
st.image(
    "https://images.unsplash.com/photo-1556740749-887f6717d7e4?w=1000",
    caption="Catálogo de productos",
    use_container_width=True
)

# DataFrame de productos
df = pd.DataFrame({
    "Nombre": [
        "Laptop Lenovo",
        "Mouse Logitech",
        "Teclado Mecánico",
        "Monitor Samsung",
        "Audífonos Sony"
    ],
    "Categoría": [
        "Computadores",
        "Accesorios",
        "Accesorios",
        "Monitores",
        "Audio"
    ],
    "Precio": [
        3200,
        120,
        280,
        950,
        450
    ],
    "Stock": [
        15,
        50,
        30,
        12,
        25
    ]
})

# Filtro por categoría
categorias = st.multiselect(
    "Filtrar por categoría",
    options=df["Categoría"].unique()
)

df_filtrado = df.copy()

if categorias:
    df_filtrado = df_filtrado[
        df_filtrado["Categoría"].isin(categorias)
    ]

# Mostrar tabla
st.subheader("📋 Lista de Productos")
st.dataframe(df_filtrado, use_container_width=True)

# Métrica
st.metric(
    label="Total de Productos",
    value=len(df_filtrado)
)

# Gráfico de barras
st.subheader("📊 Precio por Producto")

fig, ax = plt.subplots(figsize=(8, 4))

ax.bar(
    df_filtrado["Nombre"],
    df_filtrado["Precio"]
)

ax.set_title("Precio de los Productos")
ax.set_xlabel("Producto")
ax.set_ylabel("Precio")

plt.xticks(rotation=20)

st.pyplot(fig)
plt.close(fig)