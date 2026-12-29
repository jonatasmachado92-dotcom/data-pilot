# Data Pilot — Painel de Vendas com Agente de IA

O **Data Pilot** é uma aplicação em Python que combina um painel interativo de vendas (Streamlit + Plotly) com um assistente conversacional em português conectado ao OpenRouter via *tool calling*.

A regra central da arquitetura é: **o Python calcula, a IA só explica**. O modelo de linguagem escolhe qual função chamar com base na pergunta do usuário, evitando alucinações numéricas.

## Origem dos Dados
Os dados partem de uma base de vendas (`data/sales.csv`) tratada em `src/data_prep.py` (conversão de datas, padronização de status, remoção de duplicados e cálculo de receita), gerando o arquivo limpo `data/sales_clean.csv` com `;` como separador e `,` como decimal.

## Melhorias Implementadas
Além das métricas base do desafio, foram adicionadas:
- **Nova métrica e ferramenta:** Receita Média por Cliente (`get_avg_revenue_per_customer`), exibida no painel e disponível no chat.
- **Novo gráfico:** Top 5 Cidades por Receita (`get_top_cities`) no painel interativo.

## Ferramentas Disponíveis para o Agente
- `get_total_revenue`: receita total dos pedidos concluídos.
- `get_total_orders`: quantidade de pedidos concluídos.
- `get_avg_ticket`: ticket médio por pedido concluído.
- `get_unique_customers`: total de clientes únicos.
- `get_cancellation_rate`: taxa percentual de cancelamento.
- `get_avg_revenue_per_customer`: receita média por cliente único.

## Como Instalar e Rodar

1. Clone o repositório e instale as dependências:
```bash
pip install -r requirements.txt
```

2. Configure as variáveis de ambiente copiando o `.env.example` para `.env` e inserindo sua chave do OpenRouter:
```env
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

3. Gere a base limpa e inicie o painel:
```bash
python src/data_prep.py
streamlit run app.py
```

## Evidências de Funcionamento

### Painel de Vendas
![Painel de Vendas](assets/painel.png)

### Chat com Dados
![Chat com Dados](assets/chat.png)
