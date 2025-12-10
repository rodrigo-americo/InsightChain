"""
chart.py - Geração de gráficos para a interface
"""
import matplotlib
matplotlib.use('Agg')  # Backend sem GUI
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg
import io
from PIL import Image
from datetime import datetime
from typing import List, Dict, Optional

from core.logger import setup_logger

logger = setup_logger("ChartGenerator")


def create_price_chart(history: List[Dict], ticker: str, theme: str = "dark") -> Optional[Image.Image]:
    """
    Cria gráfico de preços históricos.
    
    Args:
        history: Lista de dicionários com histórico de preços
                 Cada item deve ter: 'data', 'fechamento'
        ticker: Símbolo da ação
        theme: Tema do gráfico ('dark' ou 'light')
    
    Returns:
        Imagem PIL do gráfico ou None se erro
    """
    if not history or len(history) < 2:
        logger.warning("Histórico insuficiente para gerar gráfico")
        return None
    
    try:
        # Configurar estilo baseado no tema
        if theme == "dark":
            plt.style.use('dark_background')
            bg_color = '#1a1a1a'
            grid_color = '#404040'
            line_color = '#1f6aa5'
        else:
            plt.style.use('default')
            bg_color = '#ffffff'
            grid_color = '#e0e0e0'
            line_color = '#1f6aa5'
        
        # Extrair dados
        dates = []
        prices = []
        
        for item in history:
            try:
                # Parse data
                date_str = item.get('data', '')
                if 'T' in date_str:
                    date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                else:
                    date = datetime.strptime(date_str, '%Y-%m-%d')
                dates.append(date)
                
                # Preço de fechamento
                price = float(item.get('fechamento', 0))
                prices.append(price)
            except Exception as e:
                logger.warning(f"Erro ao processar item do histórico: {e}")
                continue
        
        if len(prices) < 2:
            logger.warning("Dados insuficientes após processamento")
            return None
        
        # Criar figura
        fig = Figure(figsize=(6, 3), dpi=100, facecolor=bg_color)
        ax = fig.add_subplot(111)
        ax.set_facecolor(bg_color)
        
        # Plotar linha
        ax.plot(dates, prices, color=line_color, linewidth=2, marker='o', 
                markersize=4, markerfacecolor=line_color, markeredgecolor=line_color)
        
        # Preencher área abaixo da linha
        ax.fill_between(dates, prices, alpha=0.2, color=line_color)
        
        # Configurar título e labels
        ax.set_title(f'{ticker} - Últimos {len(history)} Dias', 
                    fontsize=12, fontweight='bold', pad=10)
        ax.set_xlabel('Data', fontsize=9)
        ax.set_ylabel('Preço (R$)', fontsize=9)
        
        # Grid
        ax.grid(True, alpha=0.3, color=grid_color, linestyle='--', linewidth=0.5)
        
        # Formatar eixo X (datas)
        fig.autofmt_xdate(rotation=45)
        ax.tick_params(axis='both', labelsize=8)
        
        # Ajustar layout
        fig.tight_layout()
        
        # Converter para imagem PIL
        canvas = FigureCanvasAgg(fig)
        canvas.draw()
        
        # Obter buffer
        buf = io.BytesIO()
        canvas.print_png(buf)
        buf.seek(0)
        
        # Converter para PIL Image
        image = Image.open(buf)
        
        plt.close(fig)
        
        logger.info(f"Gráfico criado com sucesso para {ticker}")
        return image
        
    except Exception as e:
        logger.error(f"Erro ao criar gráfico: {str(e)}")
        return None


def create_sentiment_pie_chart(sentiment_data: Dict, theme: str = "dark") -> Optional[Image.Image]:
    """
    Cria gráfico de pizza para distribuição de sentimentos.
    
    Args:
        sentiment_data: Dicionário com contagens de sentimento
                       {'positivas': int, 'negativas': int, 'neutras': int}
        theme: Tema do gráfico
    
    Returns:
        Imagem PIL do gráfico ou None
    """
    try:
        positivas = sentiment_data.get('positivas', 0)
        negativas = sentiment_data.get('negativas', 0)
        neutras = sentiment_data.get('neutras', 0)
        
        if positivas + negativas + neutras == 0:
            return None
        
        # Configurar cores
        colors = ['#2fa572', '#f44336', '#757575']  # verde, vermelho, cinza
        
        if theme == "dark":
            plt.style.use('dark_background')
            bg_color = '#1a1a1a'
        else:
            plt.style.use('default')
            bg_color = '#ffffff'
        
        # Dados
        sizes = [positivas, negativas, neutras]
        labels = [f'Positivas ({positivas})', f'Negativas ({negativas})', f'Neutras ({neutras})']
        
        # Criar figura
        fig = Figure(figsize=(4, 4), dpi=100, facecolor=bg_color)
        ax = fig.add_subplot(111)
        ax.set_facecolor(bg_color)
        
        # Pizza
        ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
              startangle=90, textprops={'fontsize': 9})
        
        ax.set_title('Distribuição de Sentimentos', fontsize=12, fontweight='bold', pad=10)
        
        # Converter para PIL
        canvas = FigureCanvasAgg(fig)
        canvas.draw()
        
        buf = io.BytesIO()
        canvas.print_png(buf)
        buf.seek(0)
        
        image = Image.open(buf)
        plt.close(fig)
        
        logger.info("Gráfico de sentimento criado com sucesso")
        return image
        
    except Exception as e:
        logger.error(f"Erro ao criar gráfico de sentimento: {str(e)}")
        return None
