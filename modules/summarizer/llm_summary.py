"""
llm_summary.py - Geração de resumos usando LLMs (LangChain + OpenAI)
"""
from typing import Optional
from core.config import Config, PROMPT_TEMPLATE
from core.logger import default_logger as logger
from .wiki_fallback import get_wikipedia_summary

# LangChain / OpenAI imports
try:
    from langchain_openai import ChatOpenAI  # Nova importação
    from langchain_core.prompts import PromptTemplate  # Nova importação
    from langchain.chains import LLMChain
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    logger.warning("LangChain não está disponível. Instale com: pip install langchain langchain-openai langchain-core")


def is_llm_available() -> bool:
    """Verifica se o LLM está disponível para uso."""
    return LANGCHAIN_AVAILABLE and Config.has_openai_key()


def summarize_with_llm(context: str, company: str) -> str:
    """
    Usa LangChain + ChatOpenAI para gerar um resumo estruturado de uma empresa.
    
    Args:
        context: Texto de contexto sobre a empresa
        company: Nome da empresa
    
    Returns:
        Resumo estruturado gerado pelo LLM
    
    Raises:
        RuntimeError: Se LangChain não estiver disponível
        Exception: Se houver erro na chamada da API
    """
    if not LANGCHAIN_AVAILABLE:
        raise RuntimeError("LangChain não está disponível. Instale 'langchain' e dependências.")
    
    if not Config.has_openai_key():
        raise RuntimeError("OPENAI_API_KEY não configurada.")
    
    logger.info(f"Gerando resumo LLM para: {company}")
    
    # Cria instância do LLM
    llm = ChatOpenAI(
        model_name=Config.OPENAI_MODEL,
        temperature=Config.OPENAI_TEMPERATURE
    )
    
    # Cria prompt template
    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context"]
    )
    
    # Cria chain e executa
    chain = LLMChain(llm=llm, prompt=prompt)
    result = chain.run({"context": context})
    
    logger.info("Resumo LLM gerado com sucesso")
    return result


def build_context(company: str) -> str:
    """
    Constrói o contexto inicial para o LLM.
    Tenta obter informações da Wikipedia; caso contrário, usa apenas o nome da empresa.
    
    Args:
        company: Nome da empresa
    
    Returns:
        Contexto formatado para o LLM
    """
    logger.info(f"Construindo contexto para: {company}")
    
    wiki_summary = get_wikipedia_summary(
        company,
        sentences=Config.WIKI_SUMMARY_SENTENCES
    )
    
    if wiki_summary:
        context = f"Empresa consultada: {company}\n\n{wiki_summary}"
        logger.info("Contexto construído com dados da Wikipedia")
    else:
        context = (
            f"Empresa consultada: {company}\n\n"
            "Sem resumo na Wikipedia disponível; por favor gere um resumo "
            "baseado em conhecimento público."
        )
        logger.info("Contexto construído sem dados da Wikipedia")
    
    return context
