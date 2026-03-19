"""
Módulo compartilhado para inicialização do LLM.

Centraliza a configuração do modelo para que todos os cenários
usem a mesma instância configurada via variáveis de ambiente.
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def get_llm(temperature=0):
    """Retorna uma instância do ChatOpenAI configurada via .env.

    Variáveis de ambiente utilizadas:
        OPENAI_API_KEY: chave da API (obrigatória)
        OPENAI_MODEL: modelo a usar (padrão: gpt-5.2)
    """
    return ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-5.2"),
        temperature=temperature,
    )
