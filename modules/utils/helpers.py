"""
helpers.py - Funções auxiliares utilitárias
"""
import re
from typing import Optional


def format_currency(value: float, currency: str = "BRL") -> str:
    """
    Formata um valor como moeda.
    
    Args:
        value: Valor numérico
        currency: Código da moeda (BRL, USD, etc.)
    
    Returns:
        String formatada
    """
    if currency == "BRL":
        return f"R$ {value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    elif currency == "USD":
        return f"$ {value:,.2f}"
    else:
        return f"{value:,.2f} {currency}"


def format_number(value: int) -> str:
    """
    Formata um número grande com separadores.
    
    Args:
        value: Valor inteiro
    
    Returns:
        String formatada
    """
    return f"{value:,}".replace(",", ".")


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Trunca um texto se exceder o tamanho máximo.
    
    Args:
        text: Texto original
        max_length: Tamanho máximo
        suffix: Sufixo a adicionar quando truncado
    
    Returns:
        Texto truncado
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)].rstrip() + suffix


def clean_text(text: str) -> str:
    """
    Remove espaços extras e caracteres especiais de um texto.
    
    Args:
        text: Texto a limpar
    
    Returns:
        Texto limpo
    """
    # Remove múltiplos espaços
    text = re.sub(r'\s+', ' ', text)
    # Remove espaços no início e fim
    text = text.strip()
    return text


def safe_get(dictionary: dict, *keys, default=None):
    """
    Obtém valor de dicionário aninhado de forma segura.
    
    Args:
        dictionary: Dicionário fonte
        *keys: Chaves aninhadas
        default: Valor padrão se não encontrado
    
    Returns:
        Valor encontrado ou default
    
    Example:
        safe_get(data, 'user', 'profile', 'name', default='Unknown')
    """
    result = dictionary
    for key in keys:
        if isinstance(result, dict):
            result = result.get(key)
            if result is None:
                return default
        else:
            return default
    return result if result is not None else default
