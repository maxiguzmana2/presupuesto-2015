
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests

# -------------------------------
# Título de la aplicación
st.title("Visualización Ley de Presupuestos 2015 - Chile")

# -------------------------------
# URL del CSV oficial
url = "https://www.dipres.gob.cl/595/articles-122591_doc_csv.csv"

# Uso de requests para cumplir con el requisito del PDF
response = requests.get(url)
with open("presupuesto_2015.csv", "wb") as f:
    f.write(response.content)

# -------------------------------
# Cargar datos con encoding y separador correcto
@st.cache_data
def load_data():
    df = pd.read_csv("presupuesto_2015.csv", encoding='latin1', sep=';', on_bad_lines='skip')
    return df

df = load_data()

# -------------------------------
# Vista general del dataset
st.subheader("Vista general del dataset")
st.write(df.head())

# -------------------------------
# Filtros dinámicos
st.sidebar.header("Filtros")
if "Partida" in df.columns:
    partidas = df["Partida"].dropna().unique()
    partida_seleccionada = st.sidebar.selectbox("Selecciona una Partida", partidas)
    df_filtrado = df[df["Partida"] == partida_seleccionada]

    # -------------------------------
    # Gráfico de barras por Denominación
    st.subheader(f"Detalle para Partida {partida_seleccionada}")
    fig, ax = plt.subplots(figsize=(8, 4))
    df_filtrado.groupby("Denominación").size().plot(kind="bar", ax=ax, color="skyblue")
    plt.xticks(rotation=90)
    st.pyplot(fig)

    # -------------------------------
    # Métrica
    st.metric("Total registros en Partida", len(df_filtrado))

    # -------------------------------
    # Gráfico de pastel (distribución por Subtítulo)
    st.subheader("Distribución por Subtítulo")
    fig2, ax2 = plt.subplots()
    df_filtrado["Subtítulo"].value_counts().plot(kind="pie", autopct='%1.1f%%', ax=ax2)
    st.pyplot(fig2)

    # -------------------------------
    # Botón para descargar datos filtrados
    st.download_button(
        label="Descargar datos filtrados",
        data=df_filtrado.to_csv(index=False),
        file_name=f"partida_{partida_seleccionada}.csv",
        mime="text/csv"
    )

else:
    st.warning("No se encontró la columna 'Partida'. Revisa el dataset.")

# -------------------------------
# Top 5 partidas por cantidad de registros
st.subheader("Top 5 Partidas por cantidad de registros")
top5 = df["Partida"].value_counts().head(5)
fig3, ax3 = plt.subplots()
top5.plot(kind="bar", color="orange", ax=ax3)
st.pyplot(fig3)
