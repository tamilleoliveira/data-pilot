# 🚀 Data Pilot

**Dashboard de vendas com Inteligência Artificial e análise de dados.**

## 📌 Sobre o projeto

Este projeto foi desenvolvido como parte do desafio prático da formação Santander - Dados com Python e IA, oferecida pela DIO em parceria com o Santander.

O Data Pilot é uma aplicação desenvolvida em Python que combina análise de dados, visualização de indicadores e Inteligência Artificial para facilitar a interpretação de informações comerciais.

O projeto permite acompanhar indicadores de vendas por meio de um dashboard interativo e realizar perguntas em linguagem natural através de um chat integrado à IA.

## 🎯 Objetivos

- Automatizar cálculos de indicadores comerciais.
- Facilitar a análise de dados de vendas.
- Permitir consultas em linguagem natural.
- Integrar Python, análise de dados e Inteligência Artificial.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenRouter API
- Git e GitHub

## 📊 Funcionalidades

### Dashboard
- Visualização de indicadores de vendas.
- Faturamento por período.
- Faturamento por categoria.
- Filtros para exploração dos dados.

### Chat com Inteligência Artificial

O Data Pilot possui ferramentas Python que permitem à IA consultar indicadores calculados diretamente a partir da base de vendas.

Atualmente, estão disponíveis:

1. Faturamento total.
2. Quantidade de pedidos concluídos.
3. Ticket médio.
4. Taxa de cancelamento.
5. Faturamento por categoria.

## 📁 Estrutura do projeto

```text
data-pilot/
├── data/
│   ├── sales.csv
│   └── processed/
├── app.py
├── main.py
├── analises.py
├── teste_analises.py
├── .gitignore
└── README.md
```

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
https://github.com/tamilleoliveira/data-pilot.git
```

### 2. Entre na pasta

```bash
cd data-pilot
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual no Windows

```bash
.venv\Scripts\activate
```

### 5. Instale as dependências

```bash
pip install pandas streamlit plotly openai python-dotenv
```

### 6. Configure a API

Crie um arquivo `.env` na raiz do projeto:

```env
OPENROUTER_API_KEY=sua_chave_aqui
```

Substitua o texto pela sua chave pessoal da OpenRouter.

### 7. Execute a aplicação

```bash
python -m streamlit run app.py
```

## 🚧 Próximas melhorias

- Melhorar a formatação dos indicadores.
- Aprimorar as respostas da Inteligência Artificial.
- Implementar tratamento de erros.
- Ampliar as ferramentas de análise.
- Melhorar a experiência do usuário.

## 👩‍💻 Desenvolvimento

Projeto desenvolvido como parte dos estudos em Análise de Dados, Python e Inteligência Artificial.

**Status:** MVP funcional — em desenvolvimento contínuo.

