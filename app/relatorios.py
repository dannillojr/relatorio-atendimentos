
import plotly.express as px
import plotly.graph_objects as go


def atendimentos_por_operador(df):
    return (
        df.groupby("usuario_abertura")
        .size()
        .reset_index(name="total_atendimentos")
        .sort_values("total_atendimentos", ascending=False)
    )


def atendimentos_sem_os(df):
    sem_os = df[df["quantidade_os"] == 0]
    return (
        sem_os.groupby("usuario_abertura")
        .size()
        .reset_index(name="atendimentos_sem_os")
        .sort_values("atendimentos_sem_os", ascending=False)
    )


def atendimentos_por_dia(df):
    df = df.copy()
    df["dia"] = df["data_cadastro"].dt.date
    return (
        df.groupby("dia")
        .size()
        .reset_index(name="total")
        .sort_values("dia")
    )


def atendimentos_por_operador_por_dia(df):
    df = df.copy()
    df["dia"] = df["data_cadastro"].dt.date
    tabela = df.pivot_table(
        index="usuario_abertura",
        columns="dia",
        values="protocolo",
        aggfunc="count",
        fill_value=0
    )
    tabela["TOTAL"] = tabela.sum(axis=1)
    return tabela

COR_PRIMARIA = "#00D4FF"
COR_SECUNDARIA = "#FF6B6B"
TEMPLATE = "plotly_dark"


def grafico_barras_operador(df):
    dados = atendimentos_por_operador(df)
    fig = px.bar(
        dados,
        x="total_atendimentos",
        y="usuario_abertura",
        orientation="h",
        title="Atendimentos por Operador",
        color="total_atendimentos",
        color_continuous_scale=["#1A1D26", COR_PRIMARIA],
        template=TEMPLATE,
        labels={"total_atendimentos": "Total", "usuario_abertura": "Operador"}
    )
    fig.update_layout(
        showlegend=False,
        coloraxis_showscale=False,
        plot_bgcolor="#1A1D26",
        paper_bgcolor="#1A1D26",
        title_font_color=COR_PRIMARIA,
        yaxis={"categoryorder": "total ascending"}
    )
    return fig


def grafico_linha_diario(df):
    dados = atendimentos_por_dia(df)
    fig = px.line(
        dados,
        x="dia",
        y="total",
        title="Evolução Diária de Atendimentos",
        template=TEMPLATE,
        markers=True,
        labels={"dia": "Data", "total": "Atendimentos"}
    )
    fig.update_traces(line_color=COR_PRIMARIA, marker_color=COR_PRIMARIA)
    fig.update_layout(
        plot_bgcolor="#1A1D26",
        paper_bgcolor="#1A1D26",
        title_font_color=COR_PRIMARIA
    )
    return fig


def grafico_pizza_os(df):
    com_os = len(df[df["quantidade_os"] == 1])
    sem_os = len(df[df["quantidade_os"] == 0])
    fig = go.Figure(data=[go.Pie(
        labels=["Com OS", "Sem OS"],
        values=[com_os, sem_os],
        hole=0.5,
        marker_colors=[COR_PRIMARIA, COR_SECUNDARIA]
    )])
    fig.update_layout(
        title="Distribuição: Com OS x Sem OS",
        template=TEMPLATE,
        plot_bgcolor="#1A1D26",
        paper_bgcolor="#1A1D26",
        title_font_color=COR_PRIMARIA
    )
    return fig


def grafico_sem_os_operador(df):
    dados = atendimentos_sem_os(df)
    fig = px.bar(
        dados,
        x="usuario_abertura",
        y="atendimentos_sem_os",
        title="Atendimentos sem OS por Operador",
        color="atendimentos_sem_os",
        color_continuous_scale=["#1A1D26", COR_SECUNDARIA],
        template=TEMPLATE,
        labels={"atendimentos_sem_os": "Sem OS", "usuario_abertura": "Operador"}
    )
    fig.update_layout(
        showlegend=False,
        coloraxis_showscale=False,
        plot_bgcolor="#1A1D26",
        paper_bgcolor="#1A1D26",
        title_font_color=COR_SECUNDARIA
    )
    return fig