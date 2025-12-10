"""
config.py - Configurações gerais do projeto
"""
import os
from typing import Optional


class Config:
    """Classe centralizada de configuração do projeto."""
    
    # OpenAI API
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    OPENAI_TEMPERATURE: float = float(os.getenv("OPENAI_TEMPERATURE", "0.0"))
    
    # Wikipedia
    WIKI_DEFAULT_LANG: str = "pt"
    WIKI_FALLBACK_LANG: str = "en"
    WIKI_SUMMARY_SENTENCES: int = 4
    
    # News / RSS
    NEWS_DEFAULT_LIMIT: int = 3
    GOOGLE_NEWS_BASE_URL: str = "https://news.google.com"
    GOOGLE_NEWS_RSS_URL: str = "https://news.google.com/rss/search"
    NEWS_LANG: str = "pt-BR"
    NEWS_COUNTRY: str = "BR"
    
    # User Agent for scraping
    USER_AGENT: str = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
    
    @classmethod
    def has_openai_key(cls) -> bool:
        """Verifica se a chave da OpenAI está configurada."""
        return cls.OPENAI_API_KEY is not None and cls.OPENAI_API_KEY != ""


# Prompt template para LLM
PROMPT_TEMPLATE = """
Você é um assistente experiente em negócios. Recebeu informações (texto) sobre uma empresa e precisa devolver um resumo claro e direto.
Formato de saída:
- Nome: <nome da empresa>
- Setor: <ex.: energia, mineração, financeiro, alimentos e bebidas>
- Breve histórico: <2-3 frases>
- Principais produtos/serviços: <lista curta>
- Observações: <qualquer consideração importante, ex.: atuação internacional, ticker se souber>

Texto de referência:
{context}
"""
