"""
Pipeline module - Orquestra o workflow completo do projeto.
"""
from .workflow import execute_company_analysis, CompanyAnalysisResult

__all__ = ["execute_company_analysis", "CompanyAnalysisResult"]
