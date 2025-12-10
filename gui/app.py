"""
app.py - Janela principal da aplicação
"""
import customtkinter as ctk
import threading
from typing import Optional
from datetime import datetime

from .theme import FONTS, SPACING, SIZES
from .widgets import ResultCard, NewsItem, StockInfo, ProgressDialog
from modules.pipeline import execute_company_analysis
from modules.pipeline.workflow import CompanyAnalysisResult
from core.logger import setup_logger

logger = setup_logger("GUI")


class CompanyAnalyzerApp(ctk.CTk):
    """Aplicação principal de análise de empresas."""
    
    def __init__(self):
        super().__init__()
        
        # Configuração da janela
        self.title("📊 Analisador de Empresas")
        self.geometry("900x600")
        
        # Centralizar na tela
        self._center_window()
        
        # Variáveis
        self.current_theme = "dark"
        self.analysis_result: Optional[CompanyAnalysisResult] = None
        
        # Layout em grid: sidebar (esquerda) + main (direita)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Criar componentes
        self._create_sidebar()
        self._create_main_area()
        
        logger.info("Aplicação iniciada")
    
    def _center_window(self):
        """Centraliza a janela na tela."""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
    
    def _create_sidebar(self):
        """Cria painel lateral com formulário."""
        self.sidebar = ctk.CTkFrame(
            self,
            width=SIZES["sidebar_width"],
            corner_radius=0
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(10, weight=1)  # Empurra botão para baixo
        
        # Logo/Título
        title_label = ctk.CTkLabel(
            self.sidebar,
            text="📊 Analisador\nde Empresas",
            font=FONTS["title"],
            justify="center"
        )
        title_label.grid(row=0, column=0, padx=SPACING["lg"], pady=(SPACING["xl"], SPACING["lg"]))
        
        # Campo: Empresa (obrigatório)
        label_empresa = ctk.CTkLabel(
            self.sidebar,
            text="Nome da Empresa *",
            font=FONTS["subheading"],
            anchor="w"
        )
        label_empresa.grid(row=1, column=0, padx=SPACING["lg"], pady=(SPACING["md"], SPACING["xs"]), sticky="w")
        
        self.entry_empresa = ctk.CTkEntry(
            self.sidebar,
            placeholder_text="ex: Petrobras, Vale, Itaú",
            height=SIZES["input_height"],
            font=FONTS["body"]
        )
        self.entry_empresa.grid(row=2, column=0, padx=SPACING["lg"], pady=(0, SPACING["md"]), sticky="ew")
        
        # Campo: Ticker (opcional)
        label_ticker = ctk.CTkLabel(
            self.sidebar,
            text="Ticker (opcional)",
            font=FONTS["subheading"],
            anchor="w"
        )
        label_ticker.grid(row=3, column=0, padx=SPACING["lg"], pady=(SPACING["md"], SPACING["xs"]), sticky="w")
        
        self.entry_ticker = ctk.CTkEntry(
            self.sidebar,
            placeholder_text="ex: PETR4.SA, VALE3.SA",
            height=SIZES["input_height"],
            font=FONTS["body"]
        )
        self.entry_ticker.grid(row=4, column=0, padx=SPACING["lg"], pady=(0, SPACING["md"]), sticky="ew")
        
        # Slider: Número de notícias
        label_noticias = ctk.CTkLabel(
            self.sidebar,
            text="Número de Notícias",
            font=FONTS["subheading"],
            anchor="w"
        )
        label_noticias.grid(row=5, column=0, padx=SPACING["lg"], pady=(SPACING["md"], SPACING["xs"]), sticky="w")
        
        self.slider_noticias = ctk.CTkSlider(
            self.sidebar,
            from_=1,
            to=20,
            number_of_steps=19,
            command=self._update_noticias_label
        )
        self.slider_noticias.set(5)
        self.slider_noticias.grid(row=6, column=0, padx=SPACING["lg"], pady=(0, SPACING["xs"]), sticky="ew")
        
        self.label_noticias_value = ctk.CTkLabel(
            self.sidebar,
            text="5 notícias",
            font=FONTS["body"],
            text_color=("gray50", "gray70")
        )
        self.label_noticias_value.grid(row=7, column=0, padx=SPACING["lg"], pady=(0, SPACING["md"]), sticky="w")
        
        # Switches
        self.switch_noticias = ctk.CTkSwitch(
            self.sidebar,
            text="Incluir Notícias",
            font=FONTS["body"]
        )
        self.switch_noticias.select()
        self.switch_noticias.grid(row=8, column=0, padx=SPACING["lg"], pady=SPACING["xs"], sticky="w")
        
        self.switch_acoes = ctk.CTkSwitch(
            self.sidebar,
            text="Incluir Dados de Ações",
            font=FONTS["body"]
        )
        self.switch_acoes.select()
        self.switch_acoes.grid(row=9, column=0, padx=SPACING["lg"], pady=SPACING["xs"], sticky="w")
        
        # Espaço flexível
        spacer = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        spacer.grid(row=10, column=0, sticky="nsew")
        
        # Botão Analisar
        self.btn_analisar = ctk.CTkButton(
            self.sidebar,
            text="🔍 Analisar",
            command=self._start_analysis,
            height=SIZES["button_height"] + 10,
            font=FONTS["subheading"]
        )
        self.btn_analisar.grid(row=11, column=0, padx=SPACING["lg"], pady=SPACING["lg"], sticky="ew")
        
        # Toggle Tema
        self.btn_theme = ctk.CTkButton(
            self.sidebar,
            text="🌙 Tema: Dark",
            command=self._toggle_theme,
            height=SIZES["button_height"],
            font=FONTS["body"],
            fg_color=("gray70", "gray30")
        )
        self.btn_theme.grid(row=12, column=0, padx=SPACING["lg"], pady=(0, SPACING["lg"]), sticky="ew")
    
    def _create_main_area(self):
        """Cria área principal de resultados."""
        self.main_frame = ctk.CTkFrame(self, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew")
        self.main_frame.grid_rowconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)
        
        # Header
        header = ctk.CTkFrame(self.main_frame, fg_color="transparent", height=60)
        header.grid(row=0, column=0, sticky="ew", padx=SPACING["lg"], pady=SPACING["lg"])
        header.grid_columnconfigure(0, weight=1)
        
        self.result_title = ctk.CTkLabel(
            header,
            text="Resultados aparecerão aqui",
            font=FONTS["heading"],
            anchor="w"
        )
        self.result_title.grid(row=0, column=0, sticky="w")
        
        self.status_label = ctk.CTkLabel(
            header,
            text="",
            font=FONTS["small"],
            text_color=("gray50", "gray70"),
            anchor="w"
        )
        self.status_label.grid(row=1, column=0, sticky="w")
        
        # Área de scroll para resultados
        self.scroll_frame = ctk.CTkScrollableFrame(
            self.main_frame,
            fg_color="transparent"
        )
        self.scroll_frame.grid(row=1, column=0, sticky="nsew", padx=SPACING["lg"], pady=(0, SPACING["lg"]))
        self.scroll_frame.grid_columnconfigure(0, weight=1)
        
        # Mensagem inicial
        self._show_welcome_message()
    
    def _show_welcome_message(self):
        """Mostra mensagem de boas-vindas."""
        welcome = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")
        welcome.grid(row=0, column=0, pady=SPACING["xl"], sticky="n")
        
        icon = ctk.CTkLabel(
            welcome,
            text="📊",
            font=("Segoe UI", 72)
        )
        icon.pack(pady=SPACING["lg"])
        
        title = ctk.CTkLabel(
            welcome,
            text="Bem-vindo ao Analisador de Empresas!",
            font=FONTS["heading"]
        )
        title.pack(pady=SPACING["sm"])
        
        instructions = ctk.CTkLabel(
            welcome,
            text="Preencha o formulário à esquerda\ne clique em 'Analisar' para começar.",
            font=FONTS["body"],
            text_color=("gray50", "gray70"),
            justify="center"
        )
        instructions.pack(pady=SPACING["sm"])
    
    def _update_noticias_label(self, value):
        """Atualiza label do número de notícias."""
        num = int(value)
        self.label_noticias_value.configure(text=f"{num} notícia{'s' if num != 1 else ''}")
    
    def _toggle_theme(self):
        """Alterna entre tema dark e light."""
        if self.current_theme == "dark":
            ctk.set_appearance_mode("light")
            self.current_theme = "light"
            self.btn_theme.configure(text="☀️ Tema: Light")
        else:
            ctk.set_appearance_mode("dark")
            self.current_theme = "dark"
            self.btn_theme.configure(text="🌙 Tema: Dark")
        
        logger.info(f"Tema alterado para: {self.current_theme}")
    
    def _start_analysis(self):
        """Inicia análise em thread separada."""
        empresa = self.entry_empresa.get().strip()
        
        if not empresa:
            self._show_error("Por favor, informe o nome da empresa.")
            return
        
        # Coletar parâmetros
        ticker = self.entry_ticker.get().strip() or None
        num_noticias = int(self.slider_noticias.get())
        incluir_noticias = bool(self.switch_noticias.get())
        incluir_acoes = bool(self.switch_acoes.get()) and ticker is not None
        
        # Desabilitar botão
        self.btn_analisar.configure(state="disabled", text="⏳ Analisando...")
        
        # Executar em thread
        thread = threading.Thread(
            target=self._run_analysis,
            args=(empresa, ticker, num_noticias, incluir_noticias, incluir_acoes),
            daemon=True
        )
        thread.start()
    
    def _run_analysis(self, empresa: str, ticker: Optional[str], num_noticias: int, 
                     incluir_noticias: bool, incluir_acoes: bool):
        """Executa análise (em thread)."""
        try:
            logger.info(f"Iniciando análise de: {empresa}")
            start_time = datetime.now()
            
            # Executar análise
            result = execute_company_analysis(
                empresa=empresa,
                ticker=ticker,
                incluir_noticias=incluir_noticias,
                incluir_acoes=incluir_acoes,
                num_noticias=num_noticias
            )
            
            # Calcular tempo
            elapsed = (datetime.now() - start_time).total_seconds()
            
            # Atualizar UI (na thread principal)
            self.after(0, lambda: self._display_results(result, elapsed))
            
        except Exception as e:
            logger.error(f"Erro na análise: {str(e)}")
            self.after(0, lambda: self._show_error(f"Erro: {str(e)}"))
        finally:
            # Reabilitar botão
            self.after(0, lambda: self.btn_analisar.configure(state="normal", text="🔍 Analisar"))
    
    def _display_results(self, result: CompanyAnalysisResult, elapsed: float):
        """Exibe resultados na interface."""
        self.analysis_result = result
        
        # Limpar scroll frame
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
        
        # Atualizar header
        self.result_title.configure(text=f"Análise: {result.empresa}")
        self.status_label.configure(text=f"⏱️ Concluído em {elapsed:.1f}s • Fonte: {result.resumo_fonte or 'N/A'}")
        
        row = 0
        
        # 1. Resumo
        if result.resumo:
            resumo_card = ResultCard(self.scroll_frame, title="📄 Resumo da Empresa", expandable=True)
            resumo_card.grid(row=row, column=0, pady=SPACING["md"], sticky="ew")
            resumo_card.add_text(result.resumo)
            row += 1
        
        # 2. Dados de Ações
        if result.dados_acao or result.info_acao:
            # Buscar histórico de 7 dias se houver ticker
            history = None
            if result.dados_acao and result.dados_acao.get("ticker"):
                try:
                    from modules.stocks import get_stock_history
                    ticker = result.dados_acao.get("ticker")
                    history = get_stock_history(ticker, period="7d", interval="1d")
                except Exception as e:
                    logger.warning(f"Não foi possível obter histórico: {e}")
            
            stock_widget = StockInfo(
                self.scroll_frame,
                stock_data=result.dados_acao,
                stock_info=result.info_acao,
                history=history,
                theme=self.current_theme
            )
            stock_widget.grid(row=row, column=0, pady=SPACING["md"], sticky="ew")
            row += 1
        
        # 3. Sentimento Geral
        if result.sentimento_geral:
            sent_card = ResultCard(self.scroll_frame, title="💭 Sentimento Geral das Notícias")
            sent_card.grid(row=row, column=0, pady=SPACING["md"], sticky="ew")
            
            sent = result.sentimento_geral
            sent_card.add_field("Total de Notícias", sent['total'])
            sent_card.add_field("Positivas", f"✅ {sent['positivas']}")
            sent_card.add_field("Negativas", f"❌ {sent['negativas']}")
            sent_card.add_field("Neutras", f"⚪ {sent['neutras']}")
            sent_card.add_field("Polaridade Média", f"{sent['polaridade_media']:.2f}")
            row += 1
        
        # 4. Notícias
        if result.noticias:
            noticias_title = ctk.CTkLabel(
                self.scroll_frame,
                text=f"📰 Notícias ({len(result.noticias)})",
                font=FONTS["heading"],
                anchor="w"
            )
            noticias_title.grid(row=row, column=0, pady=(SPACING["lg"], SPACING["sm"]), sticky="w")
            row += 1
            
            for i, noticia in enumerate(result.noticias, 1):
                news_item = NewsItem(self.scroll_frame, noticia, i)
                news_item.grid(row=row, column=0, pady=SPACING["sm"], sticky="ew")
                row += 1
        
        # 5. Erros (se houver)
        if result.erros:
            erro_card = ResultCard(self.scroll_frame, title="⚠️ Avisos e Erros")
            erro_card.grid(row=row, column=0, pady=SPACING["md"], sticky="ew")
            
            for erro in result.erros:
                erro_card.add_text(f"• {erro}")
            row += 1
        
        logger.info("Resultados exibidos na interface")
    
    def _show_error(self, message: str):
        """Mostra mensagem de erro."""
        # Limpar scroll frame
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
        
        error_frame = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")
        error_frame.grid(row=0, column=0, pady=SPACING["xl"])
        
        icon = ctk.CTkLabel(
            error_frame,
            text="⚠️",
            font=("Segoe UI", 72)
        )
        icon.pack(pady=SPACING["md"])
        
        error_label = ctk.CTkLabel(
            error_frame,
            text=message,
            font=FONTS["body"],
            text_color=("red", "lightcoral"),
            wraplength=500,
            justify="center"
        )
        error_label.pack(pady=SPACING["sm"])
        
        logger.warning(f"Erro exibido: {message}")


def run_app():
    """Executa a aplicação."""
    app = CompanyAnalyzerApp()
    app.mainloop()


if __name__ == "__main__":
    run_app()
