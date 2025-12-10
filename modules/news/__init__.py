"""
News module - Responsável por coletar e analisar notícias.
"""
from .rss_fetcher import fetch_news_rss, fetch_news_html
from .sentiment import analyze_sentiment, analyze_news_sentiment, get_overall_sentiment

__all__ = [
    "fetch_news_rss",
    "fetch_news_html",
    "analyze_sentiment",
    "analyze_news_sentiment",
    "get_overall_sentiment"
]
