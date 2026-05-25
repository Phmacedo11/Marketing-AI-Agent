# Marketing Campaign Intelligence Agent

Um agente de IA que responde perguntas em linguagem natural sobre uma base de dados de campanhas de marketing. Você pergunta em português, ele consulta o BigQuery, analisa os dados e responde.

## O que esse projeto faz

O agente recebe uma pergunta como "qual canal teve o maior ROI médio?" e, de forma autônoma, gera o SQL necessário, executa no BigQuery, lê o resultado e formula uma resposta em português. Ele também mantém memória da conversa, então perguntas de acompanhamento como "e o menor?" funcionam sem precisar repetir o contexto.

## Motivação

Construí esse projeto para aprender na prática como funciona a construção de agentes de IA — desde chamadas a APIs de LLMs até integração com serviços de cloud como o BigQuery do GCP. O que mais me surpreendeu foi ver como as partes se conectam: o LangChain orquestrando o modelo, a tool de BigQuery sendo chamada automaticamente pelo agente, e a memória mantendo o contexto — tudo funcionando junto como um sistema coeso.

## Stack

- **Python** — linguagem principal
- **LangChain** — orquestração do agente e tools
- **Google Gemini** — modelo de linguagem
- **Google BigQuery** — armazenamento e consulta dos dados
- **Streamlit** — interface de chat
- **LangGraph** — memória de conversa com checkpointing

## Estrutura do projeto

```
marketing-agent/
├── app.py                      # interface Streamlit
├── .env                        # variáveis de ambiente (não versionado)
├── requirements.txt
├── data/
│   └── marketing_campaign.csv  # dataset original
├── setup/
│   └── upload_to_BQ.py         # script de upload para o BigQuery
└── src/
    ├── config.py               # carrega variáveis do .env
    ├── big_query_tool.py       # tool de consulta SQL no BigQuery
    ├── agent.py                # agente LangChain com memória
    └── system_prompt.txt       # instruções de comportamento do agente
```

## Como rodar

**1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/marketing-agent
cd marketing-agent
```

**2. Crie um ambiente virtual e instale as dependências**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

**3. Configure as variáveis de ambiente**

Crie um arquivo `.env` na raiz com:
```
GEMINI_API_KEY=sua_chave_aqui
GOOGLE_APPLICATION_CREDENTIALS=credenciais.json
GCP_PROJECT_ID=seu_projeto_id
BQ_DATASET=marketing
BQ_TABLE=campaigns
```

Você vai precisar de:
- API key do Gemini em [aistudio.google.com](https://aistudio.google.com)
- Projeto no GCP com BigQuery ativado
- Service Account com permissão de BigQuery Admin e o arquivo `.json` de credenciais

**4. Suba o dataset para o BigQuery**
```bash
python setup/upload_to_BQ.py
```

**5. Rode a aplicação**
```bash
streamlit run app.py
```

## Dataset

[Marketing Campaign Performance](https://www.kaggle.com/datasets/manishabhatt22/marketing-campaign-performance-dataset) — dados de campanhas com métricas como ROI, taxa de conversão, custo de aquisição, canal utilizado e público-alvo.

## Exemplos de perguntas

- "Qual canal de marketing teve o maior ROI médio?"
- "Quais campanhas tiveram taxa de conversão acima de 8%?"
- "Compare o desempenho entre Facebook e Google Ads"
- "Qual empresa investiu mais em aquisição?"
- "Quais campanhas foram feitas para o público feminino entre 25 e 34 anos?"