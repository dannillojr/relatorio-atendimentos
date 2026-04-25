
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

