
import streamlit as st
import pandas as pd
import plotly.express as px
import os
from dotenv import load_dotenv
from openai import OpenAI
import json

from analises import (
    calcular_faturamento_total,
    contar_pedidos_concluidos,
    calcular_ticket_medio,
    calcular_taxa_cancelamento,
    calcular_faturamento_por_categoria
)

# ==========================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Data Pilot",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# 2. CONFIGURAÇÃO DA OPENROUTER
# ==========================================

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if api_key:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )
    st.sidebar.success("Chave da OpenRouter carregada!")
else:
    client = None
    st.sidebar.warning(
        "Chave da OpenRouter não encontrada. "
        "Verifique o arquivo .env."
    )

# ==========================================
# FERRAMENTAS DISPONÍVEIS PARA A IA
# ==========================================


ferramentas = [
    {
        "type": "function",
        "function": {
            "name": "calcular_faturamento_total",
            "description": (
                "Calcula o faturamento total considerando "
                "somente os pedidos concluídos."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "contar_pedidos_concluidos",
            "description": (
                "Conta a quantidade de pedidos que foram "
                "concluídos na base de vendas."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    
    {
    "type": "function",
    "function": {
        "name": "calcular_ticket_medio",
        "description": (
            "Calcula o ticket médio dos pedidos concluídos, "
            "dividindo o faturamento total pela quantidade "
            "de pedidos concluídos."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
},
    {
    "type": "function",
    "function": {
        "name": "calcular_taxa_cancelamento",
        "description": (
            "Calcula a porcentagem de pedidos cancelados "
            "em relação ao total de pedidos."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
},
    {
    "type": "function",
    "function": {
        "name": "calcular_faturamento_por_categoria",
        "description": (
            "Calcula o faturamento total de cada categoria "
            "considerando apenas os pedidos concluídos. "
            "Retorna as categorias ordenadas do maior "
            "para o menor faturamento."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
}
]

# # ==========================================
# EXECUTOR DE FERRAMENTAS
# ==========================================

def executar_ferramenta(nome_ferramenta):

    if nome_ferramenta == "calcular_faturamento_total":

        resultado = calcular_faturamento_total()
        return resultado

    elif nome_ferramenta == "contar_pedidos_concluidos":

        resultado = contar_pedidos_concluidos()
        return resultado

    elif nome_ferramenta == "calcular_ticket_medio":

        resultado = calcular_ticket_medio()
        return resultado
    
    elif nome_ferramenta == "calcular_taxa_cancelamento":

        resultado = calcular_taxa_cancelamento()
        return resultado
    
    elif nome_ferramenta == "calcular_faturamento_por_categoria":

        resultado = calcular_faturamento_por_categoria()
        return resultado

    else:
        raise ValueError(
            f"Ferramenta não reconhecida: {nome_ferramenta}"
        )

# ==========================================
# 3. MENU DE NAVEGAÇÃO
# ==========================================

pagina = st.sidebar.radio(
    "Navegação",
    ["Dashboard", "Chat"]
)



# ==========================================
# 4. PÁGINA CHAT
# ==========================================

if pagina == "Chat":

    st.title("💬 Data Pilot - Assistente de Vendas")

    st.write(
        "Faça perguntas e converse com o assistente Data Pilot."
    )

    # Inicializando o histórico da conversa
    if "mensagens" not in st.session_state:
        st.session_state.mensagens = []

    # Exibindo o histórico
    for mensagem in st.session_state.mensagens:
        with st.chat_message(mensagem["role"]):
            st.write(mensagem["content"])

    # Campo para digitar perguntas
    pergunta = st.chat_input(
        "Ex.: Qual foi o faturamento total?"
    )

    # Processando a pergunta
    if pergunta:

        if not client:
            st.error(
                "Não foi possível conectar à IA. "
                "Verifique sua chave da OpenRouter."
            )

        else:
            # Salvando a pergunta do usuário
            st.session_state.mensagens.append({
                "role": "user",
                "content": pergunta
            })

            # Exibindo a resposta da inteligência artificial
            with st.chat_message("assistant"):

                with st.spinner("Data Pilot está pensando..."):

                    try:

                        # Preparando o histórico da conversa
                        mensagens_api = [
                            {
                                "role": "system",
                                "content": (
                                    "Você é o assistente Data Pilot. "
                                    "Responda em português, de forma "
                                    "clara, objetiva e amigável. "
                                    "Você é um assistente de análise "
                                    "de vendas. Utilize as ferramentas "
                                    "disponíveis para consultar os dados."
                                )
                            }
                        ]

                        mensagens_api.extend(
                            st.session_state.mensagens
                        )

                        # Primeira chamada: a IA analisa a pergunta
                        resposta = client.chat.completions.create(
                            model="openrouter/free",
                            messages=mensagens_api,
                            tools=ferramentas,
                            tool_choice="auto"
                        )

                        mensagem_ia = resposta.choices[0].message

                        # Verificando se a IA solicitou uma ferramenta
                        if mensagem_ia.tool_calls:

                            # Guardando a solicitação da IA
                            mensagens_api.append(
                                mensagem_ia.model_dump(exclude_none=True)
                            )

                            # Executando cada ferramenta solicitada
                            for chamada in mensagem_ia.tool_calls:

                                nome = chamada.function.name

                                argumentos = json.loads(
                                    chamada.function.arguments or "{}"
                                )

                                resultado = executar_ferramenta(nome)

                                # Devolvendo o resultado para a IA
                                mensagens_api.append({
                                    "role": "tool",
                                    "tool_call_id": chamada.id,
                                    "content": json.dumps(resultado)
                                })

                            # Segunda chamada: a IA interpreta o resultado
                            resposta_final = client.chat.completions.create(
                                model="openrouter/free",
                                messages=mensagens_api
                            )

                            resposta_ia = (
                                resposta_final.choices[0].message.content
                            )

                        else:
                            # Caso a IA não solicite ferramenta
                            resposta_ia = mensagem_ia.content

                        # Exibindo a resposta
                        st.write(resposta_ia)

                        # Salvando a resposta no histórico
                        st.session_state.mensagens.append({
                            "role": "assistant",
                            "content": resposta_ia
                        })

                    except Exception as erro:
                        st.error(
                            f"Erro ao consultar a IA: {erro}"
                        )

            st.rerun()

# ==========================================
# 5. PÁGINA DASHBOARD
# ==========================================

else:

    st.title("📊 Data Pilot")
    st.write("Dashboard de análise de vendas")

    st.divider()

    # ==========================================
    # 6. CARREGAMENTO DOS DADOS
    # ==========================================

    df = pd.read_csv(
        "data/processed/sales_clean.csv",
        sep=";",
        decimal=","
    )

    df["data"] = pd.to_datetime(df["data"])

    # ==========================================
    # 7. FILTRO POR CATEGORIA
    # ==========================================

    st.subheader("Filtros")

    categorias = ["Todas"] + sorted(
        df["categoria"].dropna().unique().tolist()
    )

    categoria_selecionada = st.selectbox(
        "Selecione uma categoria:",
        categorias
    )

    if categoria_selecionada == "Todas":
        df_filtrado = df.copy()
    else:
        df_filtrado = df[
            df["categoria"] == categoria_selecionada
        ].copy()

    # ==========================================
    # 8. CÁLCULO DOS INDICADORES
    # ==========================================

    # Pedidos concluídos
    pedidos_concluidos = df_filtrado[
        df_filtrado["status"] == "concluido"
    ].copy()

    faturamento_total = pedidos_concluidos[
        "faturamento"
    ].sum()

    total_pedidos = len(pedidos_concluidos)

    ticket_medio = (
        faturamento_total / total_pedidos
        if total_pedidos > 0 else 0
    )

    # Pedidos cancelados
    pedidos_cancelados = df_filtrado[
        df_filtrado["status"] == "cancelado"
    ]

    total_cancelados = len(pedidos_cancelados)

    total_registros = len(df_filtrado)

    taxa_cancelamento = (
        (total_cancelados / total_registros) * 100
        if total_registros > 0 else 0
    )

    # Formatação monetária brasileira
    def formatar_moeda(valor):
        return (
            f"R$ {valor:,.2f}"
            .replace(",", "X")
            .replace(".", ",")
            .replace("X", ".")
        )

    # ==========================================
    # 9. EXIBIÇÃO DOS INDICADORES
    # ==========================================

    st.subheader("Indicadores de vendas")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Faturamento total",
        formatar_moeda(faturamento_total)
    )

    col2.metric(
        "Pedidos concluídos",
        total_pedidos
    )

    col3.metric(
        "Ticket médio",
        formatar_moeda(ticket_medio)
    )

    col4.metric(
        "Taxa de cancelamento",
        f"{taxa_cancelamento:.2f}%"
    )

    st.divider()

    # ==========================================
    # 10. GRÁFICO DE FATURAMENTO MENSAL
    # ==========================================

    st.subheader("Evolução do faturamento mensal")

    pedidos_concluidos["mes"] = (
        pedidos_concluidos["data"]
        .dt.to_period("M")
        .astype(str)
    )

    faturamento_mensal = (
        pedidos_concluidos
        .groupby("mes")["faturamento"]
        .sum()
        .reset_index()
    )

    grafico = px.line(
        faturamento_mensal,
        x="mes",
        y="faturamento",
        title="Faturamento mensal",
        markers=True,
        labels={
            "mes": "Mês",
            "faturamento": "Faturamento (R$)"
        }
    )

    st.plotly_chart(
        grafico,
        use_container_width=True
    )

    # ==========================================
    # 11. FATURAMENTO POR CATEGORIA
    # ==========================================

    st.subheader("Faturamento por categoria")

    faturamento_categoria = (
        pedidos_concluidos
        .groupby("categoria")["faturamento"]
        .sum()
        .reset_index()
    )

    faturamento_categoria = faturamento_categoria.sort_values(
        by="faturamento",
        ascending=False
    )

    grafico_categoria = px.bar(
        faturamento_categoria,
        x="categoria",
        y="faturamento",
        title="Faturamento por categoria",
        text_auto=".2s",
        labels={
            "categoria": "Categoria",
            "faturamento": "Faturamento (R$)"
        }
    )

    st.plotly_chart(
        grafico_categoria,
        use_container_width=True
    )

    # ==========================================
    # 12. PRÉVIA DOS DADOS
    # ==========================================

    st.divider()

    st.subheader("Prévia dos dados de vendas")

    st.dataframe(
        df_filtrado.head(),
        use_container_width=True
    )
