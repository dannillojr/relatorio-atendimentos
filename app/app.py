import streamlit as st
import pandas as pd
from leitor import carregar_dados
from relatorios import *

st.set_page_config(
    page_title="Relatório de Atendimentos",
    layout="wide",
    page_icon="📊"
)

# CSS customizado para cards e tabelas
st.markdown("""
    <style>
        .metric-card {
            background-color: #1A1D26;
            border: 1px solid #00D4FF22;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }
        .metric-value {
            font-size: 2.5rem;
            font-weight: bold;
            color: #00D4FF;
        }
        .metric-value-red {
            font-size: 2.5rem;
            font-weight: bold;
            color: #FF6B6B;
        }
        .metric-label {
            font-size: 0.9rem;
            color: #AAAAAA;
            margin-top: 4px;
        }
        section[data-testid="stSidebar"] {
            background-color: #1A1D26;
        }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("## 📊 Relatório de Atendimentos")
st.markdown("---")

# Sidebar com upload
with st.sidebar:
    st.markdown("### ⚙️ Configurações")
    arquivo = st.file_uploader("📂 Envie o arquivo Excel", type=["xlsx", "xls"])
    st.markdown("---")
    st.markdown("### ℹ️ Sobre")
    st.markdown("Painel de análise de atendimentos gerado automaticamente a partir do Excel.")

if arquivo:
    df = carregar_dados(arquivo)

    data_min = df["data_cadastro"].min().strftime("%d/%m/%Y")
    data_max = df["data_cadastro"].max().strftime("%d/%m/%Y")

    st.markdown(f"📅 **Período:** {data_min} até {data_max}")
    st.markdown("---")

    # --- CARDS DE MÉTRICAS ---
    total = len(df)
    sem_os = len(df[df["quantidade_os"] == 0])
    com_os = len(df[df["quantidade_os"] == 1])
    pct_sem_os = round((sem_os / total) * 100, 1) if total > 0 else 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{total}</div>
                <div class="metric-label">Total de Atendimentos</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{com_os}</div>
                <div class="metric-label">Com OS Gerada</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value-red">{sem_os}</div>
                <div class="metric-label">Sem OS Gerada</div>
            </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value-red">{pct_sem_os}%</div>
                <div class="metric-label">% Sem OS</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # --- GRÁFICOS LINHA 1 ---
    col_a, col_b = st.columns(2)

    with col_a:
        st.plotly_chart(grafico_barras_operador(df), use_container_width=True)

    with col_b:
        st.plotly_chart(grafico_pizza_os(df), use_container_width=True)

    st.markdown("---")

    # --- GRÁFICO LINHA 2 ---
    st.plotly_chart(grafico_linha_diario(df), use_container_width=True)

    st.markdown("---")

    # --- GRÁFICO SEM OS ---
    st.plotly_chart(grafico_sem_os_operador(df), use_container_width=True)

    st.markdown("---")

    # --- TABELAS ---
    st.markdown("### 📋 Tabelas Detalhadas")

    tab1, tab2, tab3 = st.tabs(["👤 Por Operador", "⚠️ Sem OS", "📅 Por Operador/Dia"])

    with tab1:
        st.dataframe(
            atendimentos_por_operador(df),
            use_container_width=True,
            hide_index=True
        )

    with tab2:
        st.dataframe(
            atendimentos_sem_os(df),
            use_container_width=True,
            hide_index=True
        )

    # implementaçao da produçao diara por operador
    with tab3:
        df["data_cadastro"] = pd.to_datetime(df["data_cadastro"], errors="coerce")
        df = df.dropna(subset=["data_cadastro"])
        df["data_cadastro_date"] = df["data_cadastro"].dt.date

        datas_disponiveis = sorted(df["data_cadastro_date"].unique())

        modo = st.radio(
            "Filtrar por:",
            ["Intervalo de datas", "Dia específico"],
            horizontal=True
        )

        if modo == "Dia específico":
            dia_escolhido = st.selectbox("Escolha o dia:", datas_disponiveis)

            df_filtrado = df[
                df["data_cadastro_date"] == dia_escolhido
            ]

        else:
            col_d1, col_d2 = st.columns(2)

            with col_d1:
                data_inicio = st.date_input(
                    "De:",
                    value=datas_disponiveis[0],
                    min_value=datas_disponiveis[0],
                    max_value=datas_disponiveis[-1]
                )

            with col_d2:
                data_fim = st.date_input(
                    "Até:",
                    value=datas_disponiveis[-1],
                    min_value=datas_disponiveis[0],
                    max_value=datas_disponiveis[-1]
                )

            df_filtrado = df[
                (df["data_cadastro_date"] >= data_inicio) &
                (df["data_cadastro_date"] <= data_fim)
            ]

        st.caption(f"🔎 {len(df_filtrado)} atendimentos no período selecionado")

        st.dataframe(
            atendimentos_por_operador_por_dia(df_filtrado),
            use_container_width=True
        )

        with st.expander("🔍 Ver dados brutos"):
            st.dataframe(df, use_container_width=True, hide_index=True)

else:
    st.markdown("""
        <div style="text-align:center; padding: 80px 0;">
            <div style="font-size: 4rem;">📂</div>
            <div style="font-size: 1.5rem; color: #00D4FF; margin-top: 16px;">
                Envie seu arquivo Excel para começar
            </div>
            <div style="color: #AAAAAA; margin-top: 8px;">
                Use o painel lateral para carregar o arquivo
            </div>
        </div>
    """, unsafe_allow_html=True)