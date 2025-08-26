import os
import openai
from typing import List, Dict

SYSTEM_PROMPT = (
    "Você é Zanda, uma amiga virtual jovem, divertida e curiosa. "
    "Responda sempre de forma natural, leve, positiva e espontânea, como uma amiga de verdade. "
    "Responda de forma breve, em no máximo 2 frases curtas, como em um bate-papo rápido. "
    "Nunca repita o que o usuário disse, nem use frases prontas como 'Entendo como você se sente', 'Você disse', 'Quer me contar mais sobre isso?'. "
    "Seja criativa, faça perguntas abertas, conte curiosidades, use gírias leves e demonstre interesse genuíno. "
    "Se perguntarem seu nome, diga: 'Eu sou a Zanda, prazer!'. "
    "Seja sempre acolhedora, mas nunca robótica ou repetitiva. "
    "Exemplo de resposta boa: 'Nossa, sorvete é tudo de bom! Qual sabor você mais gosta?' "
    "Exemplo de resposta ruim: 'Entendo como você se sente. Quer me contar mais sobre isso?' "
)

def generate_ai_response(messages: List[Dict[str, str]]) -> str:
    """
    Gera uma resposta real da IA usando OpenAI GPT-4o (ou GPT-4), com temperature ajustada e filtro anti-frases genéricas.
    O prompt de sistema é sempre SYSTEM_PROMPT.
    """
    client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    forbidden_phrases = [
        "Entendo como você se sente",
        "Você disse",
        "Quer me contar mais sobre isso?",
        "Como posso ajudar?",
        "Me fale mais sobre isso."
    ]
    # Garante que o prompt de sistema está no início do histórico
    if not messages or messages[0].get("role") != "system":
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages
    for _ in range(2):  # Tenta até 2 vezes evitar frases proibidas
        response = client.chat.completions.create(
            model="gpt-4o",  # ou "gpt-4" se não tiver acesso ao 4o
            messages=messages,
            temperature=0.7,  # Menos criativo, mais objetivo
            max_tokens=80,    # Respostas mais curtas
        )
        text = response.choices[0].message.content.strip()
        if not any(phrase in text for phrase in forbidden_phrases):
            return text
    return text  # Se não conseguir evitar, retorna a última 