
import pandas as pd

# Caminho do arquivo
caminho_arquivo = "data/sales.csv"

# Ler a base de vendas
df = pd.read_csv(caminho_arquivo)

# Mostrar as primeiras linhas
print(df.head())

# Mostrar a quantidade de linhas e colunas
print("\nDimensões da base:")
print(df.shape)

# Mostrar os nomes das colunas
print("\nColunas disponíveis:")
print(df.columns)

# Mostrar informações sobre os dados
print("\nInformações da base:")
df.info()

# Verificar valores ausentes
print("\nValores ausentes:")
print(df.isnull().sum())

# Verificar registros duplicados
print("\nRegistros duplicados:")
print(df.duplicated().sum())

# Converter a coluna data para formato de data
df["data"] = pd.to_datetime(df["data"])

# Conferir os tipos de dados
print("\nTipos de dados após conversão:")
print(df.dtypes)

# Padronizar os status dos pedidos
df["status"] = df["status"].str.strip().str.lower()

# Conferir os status existentes
print("\nStatus disponíveis:")
print(df["status"].value_counts())

# Criar coluna de faturamento
df["faturamento"] = df["quantidade"] * df["preco_unitario"]

# Mostrar alguns pedidos e seus faturamentos
print("\nFaturamento por pedido:")
print(
    df[
        ["pedido_id", "quantidade", "preco_unitario",
         "status", "faturamento"]
    ].head()
)

# Filtrar somente pedidos concluídos
pedidos_concluidos = df[df["status"] == "concluido"]

# Calcular a receita total
receita_total = pedidos_concluidos["faturamento"].sum()

# Contar pedidos concluídos
total_pedidos = len(pedidos_concluidos)

# Calcular ticket médio
ticket_medio = receita_total / total_pedidos

# Contar clientes únicos
total_clientes = pedidos_concluidos["cliente_id"].nunique()

# Contar pedidos cancelados
total_cancelados = len(df[df["status"] == "cancelado"])

# Calcular taxa de cancelamento
taxa_cancelamento = (total_cancelados / len(df)) * 100

# Exibir todos os indicadores organizados
print("\n" + "=" * 40)
print("       DATA PILOT - RESUMO DE VENDAS")
print("=" * 40)

print(f"Receita total: R$ {receita_total:,.2f}")
print(f"Pedidos concluídos: {total_pedidos}")
print(f"Ticket médio: R$ {ticket_medio:,.2f}")
print(f"Clientes únicos: {total_clientes}")
print(f"Pedidos cancelados: {total_cancelados}")
print(f"Taxa de cancelamento: {taxa_cancelamento:.2f}%")

print("=" * 40)

# Salvar a base tratada
df.to_csv(
    "data/processed/sales_clean.csv",
    sep=";",
    decimal=",",
    index=False
)

print("\nBase tratada salva com sucesso!")

# Ler novamente a base tratada
df_tratado = pd.read_csv(
    "data/processed/sales_clean.csv",
    sep=";",
    decimal=","
)

# Conferir as primeiras linhas
print("\nConferindo a base tratada:")
print(df_tratado.head())

# Conferir a quantidade de registros
print("\nDimensões da base tratada:")
print(df_tratado.shape)