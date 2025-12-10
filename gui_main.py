"""
gui_main.py - Ponto de entrada para a interface gráfica

Uso:
    python gui_main.py
"""
import sys
from gui.app import run_app
from core.logger import setup_logger

logger = setup_logger("GUI_Main")


def main():
    """Inicia a interface gráfica."""
    try:
        logger.info("Iniciando interface gráfica...")
        run_app()
    except KeyboardInterrupt:
        logger.info("Aplicação encerrada pelo usuário")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Erro ao iniciar aplicação: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
