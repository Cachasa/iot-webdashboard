import streamlit as st
import pandas as pd
import requests
import plotly.express as px
from streamlit_autorefresh import st_autorefresh
# CONFIGURAÇÃO DA PÁGINA
st.set_page_config(
    page_title="Dashboard IoT",
    page_icon="🌎",
    layout="wide"
)
st_autorefresh(interval=3000, key="dados")
# TÍTULO
st.title("🌎 Monitoramento Ambiental")
st.subheader("Qualidade do Ar e da Água")

# URL DA API FLASK
API_URL = "http://127.0.0.1:5000/dados"

# PEGAR DADOS DA API
try:

    resposta = requests.get(API_URL)

    dados = resposta.json()

    df = pd.DataFrame(dados)

except:

    st.error("Erro ao conectar com a API")

    st.stop()

# VERIFICAR SE TEM DADOS
if df.empty:

    st.warning("Nenhum dado encontrado")

    st.stop()

# ÚLTIMO REGISTRO
ultimo = df.iloc[-1]

# CARDS
col1, col2, col3 = st.columns(3)

col1.metric(
    "🌡 Temperatura",
    f"{ultimo['temperatura']} °C"
)

col2.metric(
    "💧 pH da Água",
    ultimo["ph"]
)

col3.metric(
    "🌫 Qualidade do Ar",
    ultimo["qualidade_ar"]
)

st.divider()

# GRÁFICO TEMPERATURA
fig_temp = px.line(
    df,
    y="temperatura",
    title="Temperatura"
)

st.plotly_chart(
    fig_temp,
    use_container_width=True
)

# GRÁFICO PH
fig_ph = px.line(
    df,
    y="ph",
    title="pH da Água"
)

st.plotly_chart(
    fig_ph,
    use_container_width=True
)

# GRÁFICO QUALIDADE DO AR
fig_ar = px.line(
    df,
    y="qualidade_ar",
    title="Qualidade do Ar"
)

st.plotly_chart(
    fig_ar,
    use_container_width=True
)

# TABELA
st.subheader("Dados Recebidos")

st.dataframe(df)