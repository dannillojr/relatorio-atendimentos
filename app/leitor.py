# importacao da biblioteca colocado apelido de pd
import pandas as pd


def carregar_dados(arquivo):
    """
    essa funcao vai recerber o exel
    e retornar um dataFrame, como se fosse uma
    tabela de dados, ou uma planilha dentro do python
    """

    # le o arquivo exel e faz a transformacao
    df = pd.read_excel(arquivo)

    # renomeia as colunas para remover espacos que podem causar erros
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Garante que a coluna de data seja reconhecida como data (não texto)
    df["data_cadastro"] = pd.to_datetime(df["data_cadastro"], dayfirst=True, errors="coerce")

    # Garante que quantidade_os seja número
    df["quantidade_os"] = pd.to_numeric(df["quantidade_os"], errors="coerce").fillna(0)
    

    return df