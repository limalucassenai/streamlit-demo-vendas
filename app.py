import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dashboard de Vendas", page_icon="📊", layout="wide")


@st.cache_data
def carregar() -> pd.DataFrame:
    return pd.read_csv("data/vendas.csv", parse_dates=["data"])


df = carregar()

# --- Filtros ---
with st.sidebar:
    st.header("Filtros")
    ini, fim = st.date_input("Período", (df.data.min(), df.data.max()))
    regioes = st.multiselect("Região", sorted(df.regiao.unique()), default=sorted(df.regiao.unique()))
    categorias = st.multiselect("Categoria", sorted(df.categoria.unique()), default=sorted(df.categoria.unique()))

f = df[df.data.between(pd.Timestamp(ini), pd.Timestamp(fim)) & df.regiao.isin(regioes) & df.categoria.isin(categorias)]

st.title("📊 Dashboard de Vendas")
st.caption("Dados fictícios gerados para demonstração.")

# --- KPIs ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Receita", f"R$ {f.receita.sum():,.0f}".replace(",", "."))
c2.metric("Pedidos", f"{len(f):,}".replace(",", "."))
c3.metric("Ticket médio", f"R$ {f.receita.mean() if len(f) else 0:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
c4.metric("Itens vendidos", f"{f.quantidade.sum():,}".replace(",", "."))

# --- Gráficos ---
mensal = f.set_index("data").resample("MS").receita.sum().reset_index()
st.plotly_chart(px.line(mensal, x="data", y="receita", markers=True, title="Receita mensal"), width="stretch")

g1, g2 = st.columns(2)
por_cat = f.groupby("categoria", as_index=False).receita.sum().sort_values("receita")
g1.plotly_chart(px.bar(por_cat, x="receita", y="categoria", orientation="h", title="Receita por categoria"), width="stretch")
por_reg = f.groupby("regiao", as_index=False).receita.sum()
g2.plotly_chart(px.pie(por_reg, names="regiao", values="receita", hole=0.45, title="Participação por região"), width="stretch")

with st.expander("Ver dados"):
    st.dataframe(f, width="stretch", hide_index=True)
