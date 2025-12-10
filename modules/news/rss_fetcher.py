"""
rss_fetcher.py - Coleta de notícias via RSS e scraping HTML do Google News
"""
from typing import List, Dict
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

from core.config import Config
from core.logger import default_logger as logger


def fetch_news_rss(empresa: str, limite: int = None) -> List[Dict[str, str]]:
    """
    Busca notícias via RSS do Google News.
    
    Args:
        empresa: Nome da empresa para buscar
        limite: Número máximo de notícias (padrão: NEWS_DEFAULT_LIMIT)
    
    Returns:
        Lista de dicionários com informações das notícias
    """
    if limite is None:
        limite = Config.NEWS_DEFAULT_LIMIT
    
    query = empresa.replace(" ", "+")
    url = (
        f"{Config.GOOGLE_NEWS_RSS_URL}?q={query}"
        f"&hl={Config.NEWS_LANG}&gl={Config.NEWS_COUNTRY}"
        f"&ceid={Config.NEWS_COUNTRY}:{Config.NEWS_LANG}"
    )
    
    logger.info(f"Buscando notícias RSS para: {empresa}")
    
    try:
        res = requests.get(url, timeout=10)
        res.raise_for_status()
        
        soup = BeautifulSoup(res.content, "xml")
        items = soup.find_all("item")[:limite]
        
        noticias = []
        for item in items:
            titulo = item.title.text if item.title else "Sem título"
            link = item.link.text if item.link else None
            data = item.pubDate.text if item.pubDate else "Data não informada"
            fonte = item.source.text if item.source else "Fonte desconhecida"
            
            noticias.append({
                "titulo": titulo,
                "link": link,
                "data": data,
                "fonte": fonte,
            })
        
        logger.info(f"Encontradas {len(noticias)} notícias via RSS")
        return noticias
        
    except Exception as e:
        logger.error(f"Erro ao buscar notícias RSS: {str(e)}")
        return []


def fetch_news_html(empresa: str, limite: int = None) -> List[Dict[str, str]]:
    """
    Faz scraping HTML do Google News (alternativa ao RSS).
    
    Args:
        empresa: Nome da empresa para buscar
        limite: Número máximo de notícias (padrão: NEWS_DEFAULT_LIMIT)
    
    Returns:
        Lista de dicionários com informações das notícias
    """
    if limite is None:
        limite = Config.NEWS_DEFAULT_LIMIT
    
    query = empresa.replace(" ", "+")
    url = (
        f"{Config.GOOGLE_NEWS_BASE_URL}/search?q={query}"
        f"&hl={Config.NEWS_LANG}&gl={Config.NEWS_COUNTRY}"
        f"&ceid={Config.NEWS_COUNTRY}:{Config.NEWS_LANG}"
    )
    
    headers = {"User-Agent": Config.USER_AGENT}
    
    logger.info(f"Fazendo scraping HTML de notícias para: {empresa}")
    
    try:
        res = requests.get(url, headers=headers, timeout=10)
        res.raise_for_status()
        
        soup = BeautifulSoup(res.text, "html.parser")
        artigos = soup.find_all("article")
        
        resultados = []
        for art in artigos[:limite]:
            # Título
            titulo_tag = art.find("a", attrs={"class": "gWjsZc"})
            if not titulo_tag:
                titulo_tag = art.find("a")
            
            titulo = titulo_tag.text.strip() if titulo_tag else "Sem título"
            
            # Link
            link_rel = titulo_tag.get("href") if titulo_tag else None
            link = urljoin(Config.GOOGLE_NEWS_BASE_URL, link_rel) if link_rel else None
            
            # Fonte
            fonte_tag = art.find("div", class_="vr1PYe")
            fonte = fonte_tag.text.strip() if fonte_tag else "Fonte desconhecida"
            
            # Tempo
            tempo_tag = art.find("time")
            tempo = tempo_tag.text.strip() if tempo_tag else "Tempo não informado"
            
            resultados.append({
                "titulo": titulo,
                "fonte": fonte,
                "tempo": tempo,
                "link": link,
            })
        
        logger.info(f"Encontradas {len(resultados)} notícias via HTML scraping")
        return resultados
        
    except Exception as e:
        logger.error(f"Erro ao fazer scraping de notícias: {str(e)}")
        return []
