"""
price.py - Obtenção de dados de ações usando yfinance
"""
from typing import Dict, Optional, List
from datetime import datetime, timedelta
from core.logger import default_logger as logger

# yfinance para dados de ações
try:
    import yfinance as yf
    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False
    logger.warning("yfinance não disponível. Instale com: pip install yfinance")


def get_stock_price(ticker: str) -> Optional[Dict[str, any]]:
    """
    Obtém o preço atual de uma ação.
    
    Args:
        ticker: Símbolo da ação (ex: 'PETR4.SA', 'VALE3.SA')
    
    Returns:
        Dicionário com informações do preço ou None se não encontrado
    """
    if not YFINANCE_AVAILABLE:
        logger.error("yfinance não está instalado")
        return None
    
    try:
        logger.info(f"Buscando preço para ticker: {ticker}")
        stock = yf.Ticker(ticker)
        info = stock.info
        
        if not info or 'currentPrice' not in info:
            # Tenta obter do histórico recente
            hist = stock.history(period="1d")
            if hist.empty:
                logger.warning(f"Ticker não encontrado: {ticker}")
                return None
            
            last_price = hist['Close'].iloc[-1]
            return {
                "ticker": ticker,
                "preco_atual": float(last_price),
                "moeda": info.get("currency", "N/A"),
                "timestamp": datetime.now().isoformat()
            }
        
        result = {
            "ticker": ticker,
            "preco_atual": info.get("currentPrice", info.get("regularMarketPrice")),
            "abertura": info.get("open", info.get("regularMarketOpen")),
            "fechamento_anterior": info.get("previousClose", info.get("regularMarketPreviousClose")),
            "maxima_dia": info.get("dayHigh", info.get("regularMarketDayHigh")),
            "minima_dia": info.get("dayLow", info.get("regularMarketDayLow")),
            "volume": info.get("volume", info.get("regularMarketVolume")),
            "moeda": info.get("currency", "N/A"),
            "timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"Preço obtido: {result['preco_atual']} {result['moeda']}")
        return result
        
    except Exception as e:
        logger.error(f"Erro ao buscar preço: {str(e)}")
        return None


def get_stock_info(ticker: str) -> Optional[Dict[str, any]]:
    """
    Obtém informações detalhadas de uma ação.
    
    Args:
        ticker: Símbolo da ação
    
    Returns:
        Dicionário com informações detalhadas ou None
    """
    if not YFINANCE_AVAILABLE:
        logger.error("yfinance não está instalado")
        return None
    
    try:
        logger.info(f"Buscando informações para ticker: {ticker}")
        stock = yf.Ticker(ticker)
        info = stock.info
        
        if not info:
            logger.warning(f"Informações não encontradas para: {ticker}")
            return None
        
        result = {
            "ticker": ticker,
            "nome": info.get("longName", info.get("shortName", "N/A")),
            "setor": info.get("sector", "N/A"),
            "industria": info.get("industry", "N/A"),
            "pais": info.get("country", "N/A"),
            "site": info.get("website", "N/A"),
            "descricao": info.get("longBusinessSummary", "N/A"),
            "market_cap": info.get("marketCap", "N/A"),
            "funcionarios": info.get("fullTimeEmployees", "N/A"),
        }
        
        logger.info(f"Informações obtidas para: {result['nome']}")
        return result
        
    except Exception as e:
        logger.error(f"Erro ao buscar informações: {str(e)}")
        return None


def get_stock_history(
    ticker: str,
    period: str = "1mo",
    interval: str = "1d"
) -> Optional[List[Dict[str, any]]]:
    """
    Obtém histórico de preços de uma ação.
    
    Args:
        ticker: Símbolo da ação
        period: Período ('1d', '5d', '1mo', '3mo', '6mo', '1y', '5y', 'max')
        interval: Intervalo ('1m', '5m', '1h', '1d', '1wk', '1mo')
    
    Returns:
        Lista de dicionários com histórico de preços
    """
    if not YFINANCE_AVAILABLE:
        logger.error("yfinance não está instalado")
        return None
    
    try:
        logger.info(f"Buscando histórico para {ticker} (período: {period}, intervalo: {interval})")
        stock = yf.Ticker(ticker)
        hist = stock.history(period=period, interval=interval)
        
        if hist.empty:
            logger.warning(f"Nenhum histórico encontrado para: {ticker}")
            return None
        
        # Converte DataFrame para lista de dicionários
        result = []
        for index, row in hist.iterrows():
            result.append({
                "data": index.isoformat(),
                "abertura": float(row["Open"]),
                "maxima": float(row["High"]),
                "minima": float(row["Low"]),
                "fechamento": float(row["Close"]),
                "volume": int(row["Volume"])
            })
        
        logger.info(f"Histórico obtido: {len(result)} registros")
        return result
        
    except Exception as e:
        logger.error(f"Erro ao buscar histórico: {str(e)}")
        return None
