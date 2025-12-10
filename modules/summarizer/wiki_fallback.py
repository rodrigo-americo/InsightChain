"""
wiki_fallback.py - Fallback para obter resumos da Wikipedia
"""
from typing import Optional
from core.config import Config
from core.logger import default_logger as logger

# Wikipedia imports
try:
    import wikipedia
    WIKI_AVAILABLE = True
except ImportError:
    WIKI_AVAILABLE = False
    logger.warning("Wikipedia não está disponível. Instale com: pip install wikipedia")


def get_wikipedia_summary(company: str, sentences: int = 3) -> Optional[str]:
    """
    Tenta obter um sumário da Wikipedia (pt) ou (en) como fallback.
    
    Args:
        company: Nome da empresa para buscar
        sentences: Número de sentenças no resumo
    
    Returns:
        Texto do resumo da Wikipedia ou None se não encontrado
    """
    if not WIKI_AVAILABLE:
        logger.warning("Wikipedia não disponível")
        return None
    
    logger.info(f"Buscando '{company}' na Wikipedia")
    
    try:
        # Tenta em português primeiro
        wikipedia.set_lang(Config.WIKI_DEFAULT_LANG)
        search_results = wikipedia.search(company, results=3)
        
        if not search_results:
            # Tenta em inglês
            logger.info("Não encontrado em português, tentando em inglês")
            wikipedia.set_lang(Config.WIKI_FALLBACK_LANG)
            search_results = wikipedia.search(company, results=3)
            
            if not search_results:
                logger.info("Nenhum resultado encontrado na Wikipedia")
                return None
        
        # Pega o primeiro resultado
        page_title = search_results[0]
        logger.info(f"Encontrado: {page_title}")
        
        # Busca página e resumo
        page = wikipedia.page(page_title, auto_suggest=False)
        summary = wikipedia.summary(page_title, sentences=sentences, auto_suggest=False)
        
        # Retorna título + resumo + fonte
        result = f"{page.title}\n\n{summary}\n\nFonte: Wikipedia"
        logger.info("Resumo da Wikipedia obtido com sucesso")
        return result
        
    except wikipedia.exceptions.DisambiguationError as e:
        logger.warning(f"Página de disambiguação encontrada: {e.options[:3]}")
        # Tenta o primeiro resultado da disambiguação
        try:
            page = wikipedia.page(e.options[0], auto_suggest=False)
            summary = wikipedia.summary(e.options[0], sentences=sentences, auto_suggest=False)
            result = f"{page.title}\n\n{summary}\n\nFonte: Wikipedia"
            return result
        except Exception:
            return None
    except Exception as e:
        logger.error(f"Erro ao buscar Wikipedia: {str(e)}")
        return None
