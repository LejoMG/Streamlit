import streamlit as st
import pandas as pd

st.title("📊 Análisis de Datos")

st.write("En esta sección puedes explorar y visualizar datos.")

# Dataset de ejemplo
ventas = {
    "Año": [2022, 2022, 2023, 2023],
    "Evento": ["Feria de las Flores", "Fiestas del Río", "Carnaval", "Festival Cultural"],
    "Presupuesto": [50000, 35000, 60000, 40000],
    "Gasto": [48000, 30000, 58000, 39000]
}

import pandas as pd
df = pd.DataFrame(ventas)

st.subheader("📑 Datos de Presupuesto Municipal")
st.dataframe(df)

# Cálculo de balance
df["Balance"] = df["Presupuesto"] - df["Gasto"]

st.subheader("📈 Gráfico de Presupuesto vs Gasto")
st.bar_chart(df.set_index("Evento")[ ["Presupuesto", "Gasto"] ])

st.success("Análisis básico generado correctamente.")


tab1, tab2, tab3 = st.tabs(["Cat", "Dog", "Owl"])

with tab1:
   st.header("A cat")
   st.image("https://static.streamlit.io/examples/cat.jpg")