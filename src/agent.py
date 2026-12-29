import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from src import metrics

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_total_revenue",
            "description": "Retorna a receita total (faturamento) dos pedidos concluídos em reais.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_total_orders",
            "description": "Retorna a quantidade total de pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_avg_ticket",
            "description": "Retorna o ticket médio (valor médio por pedido concluído) em reais.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_unique_customers",
            "description": "Retorna o número de clientes únicos com pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_cancellation_rate",
            "description": "Retorna a taxa percentual de pedidos cancelados.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_avg_revenue_per_customer",
            "description": "Retorna a receita média por cliente único nos pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

TOOL_MAP = {
    "get_total_revenue": metrics.get_total_revenue,
    "get_total_orders": metrics.get_total_orders,
    "get_avg_ticket": metrics.get_avg_ticket,
    "get_unique_customers": metrics.get_unique_customers,
    "get_cancellation_rate": metrics.get_cancellation_rate,
    "get_avg_revenue_per_customer": metrics.get_avg_revenue_per_customer,
}


def ask_agent(question: str, df) -> str:
    messages = [
        {
            "role": "system",
            "content": (
                "Você é o Data Pilot, um assistente de vendas em português. "
                "NUNCA invente números. Sempre chame uma ferramenta para obter os dados "
                "e responda de forma clara e direta usando apenas o valor retornado."
            ),
        },
        {"role": "user", "content": question},
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
    )

    msg = response.choices[0].message

    if not msg.tool_calls:
        return msg.content or "Não consegui identificar qual métrica calcular."

    messages.append(msg)

    for tool_call in msg.tool_calls:
        fn_name = tool_call.function.name
        fn = TOOL_MAP.get(fn_name)
        result = fn(df) if fn else "Função não encontrada."

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps({"resultado": result}, ensure_ascii=False),
            }
        )

    final_response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
    )
    return final_response.choices[0].message.content
