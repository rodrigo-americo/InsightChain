"""
main.py - Entrada principal do projeto (CLI)

Uso:
    python main.py <empresa> [--ticker TICKER] [--noticias N] [--sem-acoes]
    
Exemplos:
    python main.py Petrobras
    python main.py Petrobras --ticker PETR4.SA
    python main.py "Vale do Rio Doce" --ticker VALE3.SA --noticias 10
"""

import sys
import argparse
from core.logger import setup_logger
from modules.pipeline import execute_company_analysis
from modules.pipeline.workflow import print_analysis_result


def main():
    """Função principal do CLI."""
    # Configura parser de argumentos
    parser = argparse.ArgumentParser(
        description="Análise completa de empresas: resumo, notícias e dados de ações",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python main.py Petrobras
  python main.py Petrobras --ticker PETR4.SA
  python main.py "Vale do Rio Doce" --ticker VALE3.SA --noticias 10
  python main.py Itaú --ticker ITUB4.SA --sem-acoes
        """
    )
    
    parser.add_argument(
        "empresa",
        nargs="+",
        help="Nome da empresa para análise"
    )
    
    parser.add_argument(
        "--ticker",
        "-t",
        type=str,
        help="Ticker da ação (ex: PETR4.SA, VALE3.SA)"
    )
    
    parser.add_argument(
        "--noticias",
        "-n",
        type=int,
        default=5,
        help="Número de notícias para buscar (padrão: 5)"
    )
    
    parser.add_argument(
        "--sem-noticias",
        action="store_true",
        help="Não buscar notícias"
    )
    
    parser.add_argument(
        "--sem-acoes",
        action="store_true",
        help="Não buscar dados de ações"
    )
    
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Modo verbose (mais logs)"
    )
    
    # Parse argumentos
    args = parser.parse_args()
    
    # Configura logger
    import logging
    log_level = logging.DEBUG if args.verbose else logging.INFO
    logger = setup_logger(level=log_level)
    
    # Junta nome da empresa
    empresa = " ".join(args.empresa).strip()
    
    if not empresa:
        logger.error("Nome da empresa não pode ser vazio")
        parser.print_help()
        sys.exit(1)
    
    # Executa análise
    logger.info(f"Iniciando análise de: {empresa}")
    
    result = execute_company_analysis(
        empresa=empresa,
        ticker=args.ticker,
        incluir_noticias=not args.sem_noticias,
        incluir_acoes=not args.sem_acoes and args.ticker is not None,
        num_noticias=args.noticias
    )
    
    # Imprime resultado
    print_analysis_result(result)
    
    # Retorna código de erro se houver erros críticos
    if result.erros:
        sys.exit(1)


if __name__ == "__main__":
    main()
