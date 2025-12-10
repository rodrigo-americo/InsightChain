"""
Summarizer module - Responsável por gerar resumos de empresas usando LLM ou Wikipedia.
"""
from .llm_summary import summarize_with_llm, build_context
from .wiki_fallback import get_wikipedia_summary

__all__ = ["summarize_with_llm", "build_context", "get_wikipedia_summary"]
