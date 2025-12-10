"""
workflow.py - Pipeline organizado que junta todos os módulos
"""
from typing import Optional, Dict, List
from dataclasses import dataclass, asdict

from core.logger import default_logger as logger
from modules.summarizer import summarize_with_llm, build_context, get_wikipedia_summary
from modules.summarizer.llm_summary import is_llm_available
from modules.news import fetch_news_rss, analyze_news_sentiment, get_overall_sentiment
from modules.stocks import get_stock_price, get_stock_info


@dataclass
class CompanyAnalysisResult:
    """Resultado completo da análise de uma empresa."""
    empresa: str
    resumo: Optional[str] = None
    resumo_fonte: Optional[str] = None  # 'llm', 'wikipedia', ou None
    noticias: Optional[List[Dict]] = None
    sentimento_geral: Optional[Dict] = None
    dados_acao: Optional[Dict] = None
    info_acao: Optional[Dict] = None
    erros: Optional[List[str]] = None
    
    def to_dict(self) -> Dict:
        """Converte para dicionário."""
        return asdict(self)


def execute_company_analysis(
    empresa: str,
    ticker: Optional[str] = None,
    incluir_noticias: bool = True,
    incluir_acoes: bool = True,
    num_noticias: int = 5
) -> CompanyAnalysisResult:
    """
    Executa análise completa de uma empresa.
    
    Args:
        empresa: Nome da empresa
        ticker: Símbolo da ação (opcional, ex: 'PETR4.SA')
        incluir_noticias: Se deve buscar notícias
        incluir_acoes: Se deve buscar dados de ações
        num_noticias: Número de notícias para buscar
    
    Returns:
        CompanyAnalysisResult com todas as informações coletadas
    """
    logger.info(f"=== Iniciando análise completa de: {empresa} ===")
    
    result = CompanyAnalysisResult(empresa=empresa, erros=[])
    
    # 1. Gerar resumo da empresa
    logger.info("Etapa 1: Gerando resumo da empresa")
    try:
        context = build_context(empresa)
        
        if is_llm_available():
            logger.info("Usando LLM para gerar resumo")
            result.resumo = summarize_with_llm(context, empresa)
            result.resumo_fonte = "llm"
        else:
            logger.info("LLM não disponível, usando fallback Wikipedia")
            wiki_summary = get_wikipedia_summary(empresa)
            if wiki_summary:
                result.resumo = wiki_summary
                result.resumo_fonte = "wikipedia"
            else:
                result.resumo = f"Não foi possível obter resumo para: {empresa}"
                result.resumo_fonte = None
    except Exception as e:
        error_msg = f"Erro ao gerar resumo: {str(e)}"
        logger.error(error_msg)
        result.erros.append(error_msg)
    
    # 2. Buscar notícias
    if incluir_noticias:
        logger.info("Etapa 2: Buscando notícias")
        try:
            noticias = fetch_news_rss(empresa, limite=num_noticias)
            if noticias:
                # Adiciona análise de sentimento
                result.noticias = analyze_news_sentiment(noticias)
                result.sentimento_geral = get_overall_sentiment(noticias)
                logger.info(f"Encontradas {len(noticias)} notícias")
            else:
                logger.warning("Nenhuma notícia encontrada")
                result.noticias = []
        except Exception as e:
            error_msg = f"Erro ao buscar notícias: {str(e)}"
            logger.error(error_msg)
            result.erros.append(error_msg)
    
    # 3. Buscar dados de ações
    if incluir_acoes and ticker:
        logger.info(f"Etapa 3: Buscando dados de ações ({ticker})")
        try:
            result.dados_acao = get_stock_price(ticker)
            result.info_acao = get_stock_info(ticker)
            if result.dados_acao:
                logger.info(f"Preço atual: {result.dados_acao.get('preco_atual')}")
        except Exception as e:
            error_msg = f"Erro ao buscar dados de ações: {str(e)}"
            logger.error(error_msg)
            result.erros.append(error_msg)
    
    logger.info("=== Análise completa finalizada ===")
    return result


def print_analysis_result(result: CompanyAnalysisResult) -> None:
    """
    Imprime o resultado da análise de forma formatada.
    
    Args:
        result: Resultado da análise
    """
    print("\n" + "=" * 80)
    print(f"ANÁLISE DE EMPRESA: {result.empresa}")
    print("=" * 80)
    
    # Resumo
    if result.resumo:
        print(f"\n📄 RESUMO ({result.resumo_fonte or 'N/A'}):")
        print("-" * 80)
        print(result.resumo)
    
    # Dados de ações
    if result.dados_acao:
        print(f"\n📈 DADOS DE AÇÕES:")
        print("-" * 80)
        dados = result.dados_acao
        print(f"Ticker: {dados.get('ticker')}")
        print(f"Preço Atual: {dados.get('preco_atual')} {dados.get('moeda')}")
        print(f"Abertura: {dados.get('abertura')}")
        print(f"Máxima/Mínima: {dados.get('maxima_dia')} / {dados.get('minima_dia')}")
        print(f"Volume: {dados.get('volume'):,}" if dados.get('volume') else "")
    
    if result.info_acao:
        info = result.info_acao
        print(f"\n🏢 INFORMAÇÕES DA EMPRESA:")
        print("-" * 80)
        print(f"Nome: {info.get('nome')}")
        print(f"Setor: {info.get('setor')}")
        print(f"Indústria: {info.get('industria')}")
        print(f"País: {info.get('pais')}")
    
    # Notícias
    if result.noticias:
        print(f"\n📰 NOTÍCIAS ({len(result.noticias)}):")
        print("-" * 80)
        for i, noticia in enumerate(result.noticias, 1):
            sentiment = noticia.get('sentimento', {})
            classificacao = sentiment.get('classificacao', 'neutro')
            emoji = {"positivo": "✅", "negativo": "❌", "neutro": "⚪"}.get(classificacao, "⚪")
            
            print(f"\n{i}. {emoji} {noticia.get('titulo')}")
            print(f"   Fonte: {noticia.get('fonte')} | Data: {noticia.get('data')}")
            print(f"   Link: {noticia.get('link')}")
            print(f"   Sentimento: {classificacao} (polaridade: {sentiment.get('polaridade', 0):.2f})")
    
    # Sentimento geral
    if result.sentimento_geral:
        sent = result.sentimento_geral
        print(f"\n💭 SENTIMENTO GERAL DAS NOTÍCIAS:")
        print("-" * 80)
        print(f"Total: {sent['total']} notícias")
        print(f"Positivas: {sent['positivas']} | Negativas: {sent['negativas']} | Neutras: {sent['neutras']}")
        print(f"Polaridade média: {sent['polaridade_media']:.2f}")
    
    # Erros
    if result.erros:
        print(f"\n⚠️  ERROS ENCONTRADOS:")
        print("-" * 80)
        for erro in result.erros:
            print(f"- {erro}")
    
    print("\n" + "=" * 80)
