"""
Stocks module - Responsável por obter informações de ações e mercado financeiro.
"""
from .price import get_stock_price, get_stock_info, get_stock_history

__all__ = ["get_stock_price", "get_stock_info", "get_stock_history"]
