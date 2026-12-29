import streamlit as st
import plotly.express as px
from src import metrics
from src.agent import ask_agent

st.set_page_config(page_title="Data Pilot", layout="wide")
df = metrics.load_data()

menu = st.sidebar.radio("Menu", ["Painel de Vendas", "Chat com Dados"])

if menu == "Painel de Vendas":
    st.title("Data Pilot — Painel de Vendas")

    categorias = ["Todas"] + sorted(df["category"].dropna().unique().tolist())
    categoria = st.sidebar.selectbox("Filtrar por categoria", categorias)

    df_filtrado = df if categoria == "Todas" else df[df["category"] == categoria]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Receita Total", f"R$ {metrics.get_total_revenue(df_filtrado):,.2f}")
    col2.metric("Pedidos Concluídos", metrics.get_total_orders(df_filtrado))
    col3.metric("Ticket Médio", f"R$ {metrics.get_avg_ticket(df_filtrado):,.2f}")
    col4.metric("Receita Média / Cliente", f"R$ {metrics.get_avg_revenue_per_customer(df_filtrado):,.2f}")

    st.divider()

    g1, g2 = st.columns(2)
    with g1:
        monthly = metrics.get_monthly_revenue(df_filtrado)
        fig_mes = px.bar(monthly, x="month", y="revenue", title="Receita por Mês")
        st.plotly_chart(fig_mes, use_container_width=True)

    with g2:
        cities = metrics.get_top_cities(df_filtrado)
        fig_cid = px.bar(cities, x="city", y="revenue", title="Top 5 Cidades por Receita")
        st.plotly_chart(fig_cid, use_container_width=True)

else:
    st.title("Data Pilot — Chat com Dados")
    st.caption("Pergunte sobre receita, pedidos, ticket médio, clientes, cancelamento ou receita média por cliente.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    if prompt := st.chat_input("Ex: Qual é a receita média por cliente?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Consultando métricas..."):
                try:
                    resposta = ask_agent(prompt, df)
                except Exception as e:
                    resposta = f"Erro ao consultar o OpenRouter (tente novamente em alguns segundos): {e}"
                st.markdown(resposta)

        st.session_state.messages.append({"role": "assistant", "content": resposta})
