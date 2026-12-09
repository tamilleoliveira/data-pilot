
import pandas as pd


def calcular_faturamento_total():

    # Carregando os dados de vendas
    df = pd.read_csv(
        "data/processed/sales_clean.csv",
        sep=";",
        decimal=","
    )

    # Selecionando somente pedidos concluídos
    pedidos_concluidos = df[
        df["status"] == "concluido"
    ]

    # Calculando o faturamento
    faturamento_total = pedidos_concluidos[
        "faturamento"
    ].sum()

    return round(float(faturamento_total), 2)


def contar_pedidos_concluidos():

    df = pd.read_csv(
        "data/processed/sales_clean.csv",
        sep=";",
        decimal=","
    )

    pedidos_concluidos = df[
        df["status"] == "concluido"
    ]

    return len(pedidos_concluidos)


def calcular_ticket_medio():

    faturamento = calcular_faturamento_total()
    quantidade = contar_pedidos_concluidos()

    if quantidade == 0:
        return 0

    return round(faturamento / quantidade, 2)


def calcular_taxa_cancelamento():

    df = pd.read_csv(
        "data/processed/sales_clean.csv",
        sep=";",
        decimal=","
    )

    total_pedidos = len(df)

    pedidos_cancelados = df[
        df["status"] == "cancelado"
    ]

    if total_pedidos == 0:
        return 0

    taxa = (len(pedidos_cancelados) / total_pedidos) * 100

    return round(taxa, 2)


def calcular_faturamento_por_categoria():

    df = pd.read_csv(
        "data/processed/sales_clean.csv",
        sep=";",
        decimal=","
    )

    pedidos_concluidos = df[
        df["status"] == "concluido"
    ]

    resultado = (
        pedidos_concluidos
        .groupby("categoria")["faturamento"]
        .sum()
        .sort_values(ascending=False)
    )

    return resultado.round(2).to_dict()
