"""
sentiment.py - Análise de sentimento (LLM + fallback PT-BR)
"""

from typing import Dict, List, Literal
from core.logger import default_logger as logger

# ---------------------------------
# Tentativa de usar um LLM (Groq, OpenAI, Ollama etc)
# ---------------------------------
LLM_AVAILABLE = False
try:
    from modules.summarizer.llm_summary import get_llm   # sua função que retorna o LLM
    llm = get_llm()
    if llm:
        LLM_AVAILABLE = True
except Exception:
    LLM_AVAILABLE = False


SentimentType = Literal["positivo", "negativo", "neutro"]


# ---------------------------------
# Fallback: regra PT-BR baseada em palavras
# ---------------------------------
NEGATIVAS = [
    "queda", "despenca", "desvalorização", "perdeu", "prejuízo",
    "derrota", "rombo", "crise", "acusação", "problema",
    "risco", "alerta", "fraude", "investigação", "escândalo",
    "caiu", "recuo", "bloqueio", "multado", "multa",
]

POSITIVAS = [
    "alta", "valorização", "subiu", "cresceu", "lucro",
    "ganho", "recorde", "aprovação", "inovação", "expansão",
    "investimento", "avanço", "aumento", "crescimento",
]


def rule_based_sentiment(text: str) -> Dict[str, any]:
    """
    Analisa sentimento usando regras (PT-BR), sem IA.
    Melhor que TextBlob, focado em notícias financeiras.
    """
    text_lower = text.lower()

    score = 0
    for word in POSITIVAS:
        if word in text_lower:
            score += 1

    for word in NEGATIVAS:
        if word in text_lower:
            score -= 1

    # normalização simples
    if score > 0:
        classificacao = "positivo"
    elif score < 0:
        classificacao = "negativo"
    else:
        classificacao = "neutro"

    # score normalizado para -1 a 1
    normalized = max(-1, min(1, score / 3))

    return {
        "polaridade": normalized,
        "subjetividade": 0.0,
        "classificacao": classificacao,
    }


# ---------------------------------
# Versão com LLM (se disponível)
# ---------------------------------
def llm_sentiment(text: str) -> Dict[str, any]:
    prompt = f"""
    Classifique o sentimento desta manchete de notícia sobre uma empresa:

    Título: "{text}"

    Categorias permitidas:
    - positivo
    - negativo
    - neutro

    Retorne no formato JSON:
    {{
        "sentimento": "...",
        "score": número entre -1 e 1,
        "explicacao": "curto"
    }}
    """

    try:
        result = llm.invoke(prompt)
        import json
        data = json.loads(result.content)
        return {
            "polaridade": data.get("score", 0.0),
            "subjetividade": 0.0,
            "classificacao": data.get("sentimento", "neutro"),
            "explicacao": data.get("explicacao", "")
        }
    except Exception as e:
        logger.error(f"Erro no LLM para sentimento: {e}")
        return rule_based_sentiment(text)


# ---------------------------------
# API pública do módulo
# ---------------------------------
def analyze_sentiment(text: str) -> Dict[str, any]:
    """Usa LLM se existir, senão usa regra fallback."""
    if LLM_AVAILABLE:
        return llm_sentiment(text)
    else:
        return rule_based_sentiment(text)


def analyze_news_sentiment(noticias: List[Dict[str, str]]) -> List[Dict[str, any]]:
    logger.info(f"Analisando sentimento de {len(noticias)} notícias")

    result = []
    for noticia in noticias:
        titulo = noticia.get("titulo", "")
        sentimento = analyze_sentiment(titulo)

        noticia_exp = noticia.copy()
        noticia_exp["sentimento"] = sentimento
        result.append(noticia_exp)

    return result


def get_overall_sentiment(noticias: List[Dict[str, str]]) -> Dict[str, any]:
    if not noticias:
        return {
            "polaridade_media": 0.0,
            "total": 0,
            "positivas": 0,
            "negativas": 0,
            "neutras": 0,
        }

    sentiments = [analyze_sentiment(n.get("titulo", "")) for n in noticias]

    polaridades = [s["polaridade"] for s in sentiments]
    classes = [s["classificacao"] for s in sentiments]

    return {
        "polaridade_media": sum(polaridades) / len(polaridades),
        "total": len(sentiments),
        "positivas": classes.count("positivo"),
        "negativas": classes.count("negativo"),
        "neutras": classes.count("neutro"),
    }
