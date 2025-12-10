"""
widgets.py - Widgets customizados para a interface
"""
import customtkinter as ctk
from typing import Dict, Optional
from .theme import FONTS, SPACING, SIZES, SENTIMENT_EMOJI, SENTIMENT_COLOR


class ResultCard(ctk.CTkFrame):
    """Card para exibir informação formatada."""
    
    def __init__(self, master, title: str, expandable: bool = False, **kwargs):
        super().__init__(master, **kwargs)
        
        self.configure(corner_radius=10, fg_color=("gray90", "gray20"))
        self.expandable = expandable
        self.full_text = ""
        
        # Frame do título com botão expandir
        title_frame = ctk.CTkFrame(self, fg_color="transparent")
        title_frame.pack(fill="x", pady=(SPACING["md"], SPACING["sm"]), padx=SPACING["md"])
        
        # Título
        self.title_label = ctk.CTkLabel(
            title_frame,
            text=title,
            font=FONTS["subheading"],
            anchor="w"
        )
        self.title_label.pack(side="left", fill="x", expand=True)
        
        # Botão expandir (se habilitado)
        if expandable:
            self.expand_btn = ctk.CTkButton(
                title_frame,
                text="🔍 Expandir",
                width=100,
                height=28,
                font=FONTS["small"],
                command=self._expand_text
            )
            self.expand_btn.pack(side="right", padx=(SPACING["sm"], 0))
        
        # Container de conteúdo
        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.content_frame.pack(fill="both", expand=True, padx=SPACING["md"], pady=(0, SPACING["md"]))
    
    def add_field(self, label: str, value: str):
        """Adiciona um campo ao card."""
        field_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        field_frame.pack(fill="x", pady=SPACING["xs"])
        
        label_widget = ctk.CTkLabel(
            field_frame,
            text=f"{label}:",
            font=FONTS["body"],
            text_color=("gray50", "gray70"),
            anchor="w",
            width=120
        )
        label_widget.pack(side="left", padx=(0, SPACING["sm"]))
        
        value_widget = ctk.CTkLabel(
            field_frame,
            text=str(value),
            font=FONTS["body"],
            anchor="w"
        )
        value_widget.pack(side="left", fill="x", expand=True)
    
    def add_text(self, text: str):
        """Adiciona texto ao card."""
        self.full_text = text  # Armazena texto completo
        
        text_widget = ctk.CTkTextbox(
            self.content_frame,
            height=100,
            font=FONTS["body"],
            wrap="word"
        )
        text_widget.pack(fill="both", expand=True, pady=SPACING["xs"])
        text_widget.insert("1.0", text)
        text_widget.configure(state="disabled")
    
    def _expand_text(self):
        """Abre janela modal com texto expandido."""
        if not self.full_text:
            return
        
        # Criar janela modal
        modal = ctk.CTkToplevel(self)
        modal.title("📄 Resumo Completo")
        modal.geometry("700x500")
        
        # Centralizar
        modal.transient(self.winfo_toplevel())
        modal.grab_set()
        
        # Título
        title = ctk.CTkLabel(
            modal,
            text="📄 Resumo da Empresa",
            font=FONTS["heading"]
        )
        title.pack(pady=SPACING["lg"], padx=SPACING["lg"])
        
        # Texto expandido
        text_box = ctk.CTkTextbox(
            modal,
            font=FONTS["body"],
            wrap="word"
        )
        text_box.pack(fill="both", expand=True, padx=SPACING["lg"], pady=(0, SPACING["md"]))
        text_box.insert("1.0", self.full_text)
        text_box.configure(state="disabled")
        
        # Botão fechar
        close_btn = ctk.CTkButton(
            modal,
            text="✓ Fechar",
            command=modal.destroy,
            height=SIZES["button_height"]
        )
        close_btn.pack(pady=(0, SPACING["lg"]), padx=SPACING["lg"], fill="x")


class NewsItem(ctk.CTkFrame):
    """Widget para exibir notícia individual com sentimento."""
    
    def __init__(self, master, noticia: Dict, index: int, **kwargs):
        super().__init__(master, **kwargs)
        
        self.configure(corner_radius=8, fg_color=("gray85", "gray25"))
        
        # Sentimento
        sentiment_data = noticia.get("sentimento", {})
        classificacao = sentiment_data.get("classificacao", "neutro")
        polaridade = sentiment_data.get("polaridade", 0.0)
        
        emoji = SENTIMENT_EMOJI.get(classificacao, "⚪")
        color = SENTIMENT_COLOR.get(classificacao, "#757575")
        
        # Header com número e sentimento
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=SPACING["md"], pady=(SPACING["sm"], 0))
        
        num_label = ctk.CTkLabel(
            header_frame,
            text=f"{index}.",
            font=FONTS["subheading"],
            text_color=("gray40", "gray60")
        )
        num_label.pack(side="left", padx=(0, SPACING["sm"]))
        
        sentiment_label = ctk.CTkLabel(
            header_frame,
            text=f"{emoji} {classificacao.upper()}",
            font=FONTS["small"],
            text_color=color
        )
        sentiment_label.pack(side="right")
        
        # Título
        title_label = ctk.CTkLabel(
            self,
            text=noticia.get("titulo", "Sem título"),
            font=FONTS["body"],
            anchor="w",
            wraplength=600,
            justify="left"
        )
        title_label.pack(fill="x", padx=SPACING["md"], pady=SPACING["xs"])
        
        # Metadados
        meta_frame = ctk.CTkFrame(self, fg_color="transparent")
        meta_frame.pack(fill="x", padx=SPACING["md"], pady=(0, SPACING["sm"]))
        
        fonte = noticia.get("fonte", "Fonte desconhecida")
        data = noticia.get("data", noticia.get("tempo", ""))
        meta_text = f"📰 {fonte}"
        if data:
            meta_text += f" • 📅 {data}"
        
        meta_label = ctk.CTkLabel(
            meta_frame,
            text=meta_text,
            font=FONTS["small"],
            text_color=("gray50", "gray70"),
            anchor="w"
        )
        meta_label.pack(side="left")
        
        # Link (se hover, fica destacado)
        link = noticia.get("link")
        if link:
            link_label = ctk.CTkLabel(
                meta_frame,
                text="🔗 Abrir",
                font=FONTS["small"],
                text_color=("blue", "lightblue"),
                cursor="hand2"
            )
            link_label.pack(side="right")
            link_label.bind("<Button-1>", lambda e: self._open_link(link))
    
    def _open_link(self, url: str):
        """Abre link no navegador."""
        import webbrowser
        webbrowser.open(url)


class StockInfo(ctk.CTkFrame):
    """Widget para exibir dados de ações."""
    
    def __init__(self, master, stock_data: Dict, stock_info: Optional[Dict] = None, 
                 history: Optional[list] = None, theme: str = "dark", **kwargs):
        super().__init__(master, **kwargs)
        
        self.configure(corner_radius=10, fg_color=("gray90", "gray20"))
        
        # Título
        title = ctk.CTkLabel(
            self,
            text="📈 Dados de Ações",
            font=FONTS["subheading"]
        )
        title.pack(pady=(SPACING["md"], SPACING["sm"]), padx=SPACING["md"])
        
        # Gráfico de histórico (se disponível)
        if history and len(history) >= 2:
            self._add_price_chart(stock_data.get("ticker", ""), history, theme)
        
        # Grid de informações
        info_frame = ctk.CTkFrame(self, fg_color="transparent")
        info_frame.pack(fill="both", expand=True, padx=SPACING["md"], pady=(0, SPACING["md"]))
        
        # Dados de preço
        if stock_data:
            self._add_price_info(info_frame, stock_data)
        
        # Informações da empresa
        if stock_info:
            separator = ctk.CTkFrame(info_frame, height=2, fg_color=("gray70", "gray40"))
            separator.pack(fill="x", pady=SPACING["md"])
            
            self._add_company_info(info_frame, stock_info)
    
    def _add_price_chart(self, ticker: str, history: list, theme: str):
        """Adiciona gráfico de preços."""
        from .chart import create_price_chart
        from PIL import ImageTk
        
        try:
            # Gerar gráfico
            chart_image = create_price_chart(history, ticker, theme)
            
            if chart_image:
                # Converter para PhotoImage
                photo = ImageTk.PhotoImage(chart_image)
                
                # Label para exibir gráfico
                chart_label = ctk.CTkLabel(
                    self,
                    image=photo,
                    text=""
                )
                chart_label.image = photo  # Manter referência
                chart_label.pack(pady=SPACING["md"], padx=SPACING["md"])
        except Exception as e:
            from core.logger import setup_logger
            logger = setup_logger("StockInfo")
            logger.error(f"Erro ao adicionar gráfico: {str(e)}")
    
    def _add_price_info(self, parent, data):
        """Adiciona informações de preço."""
        ticker = data.get("ticker", "N/A")
        preco = data.get("preco_atual", "N/A")
        moeda = data.get("moeda", "")
        
        # Preço grande e destacado
        price_frame = ctk.CTkFrame(parent, fg_color="transparent")
        price_frame.pack(fill="x", pady=SPACING["sm"])
        
        ticker_label = ctk.CTkLabel(
            price_frame,
            text=ticker,
            font=FONTS["heading"],
            text_color=("gray40", "gray60")
        )
        ticker_label.pack(side="left")
        
        price_label = ctk.CTkLabel(
            price_frame,
            text=f"{moeda} {preco}" if preco != "N/A" else "N/A",
            font=FONTS["title"],
        )
        price_label.pack(side="right")
        
        # Outros dados
        fields = [
            ("Abertura", data.get("abertura")),
            ("Fechamento Anterior", data.get("fechamento_anterior")),
            ("Máxima do Dia", data.get("maxima_dia")),
            ("Mínima do Dia", data.get("minima_dia")),
            ("Volume", f"{data.get('volume'):,}" if data.get('volume') else "N/A"),
        ]
        
        for label, value in fields:
            if value and value != "N/A":
                self._add_field(parent, label, str(value))
    
    def _add_company_info(self, parent, info):
        """Adiciona informações da empresa."""
        company_title = ctk.CTkLabel(
            parent,
            text="🏢 Informações da Empresa",
            font=FONTS["subheading"]
        )
        company_title.pack(pady=(SPACING["sm"], SPACING["xs"]))
        
        fields = [
            ("Nome", info.get("nome")),
            ("Setor", info.get("setor")),
            ("Indústria", info.get("industria")),
            ("País", info.get("pais")),
        ]
        
        for label, value in fields:
            if value and value != "N/A":
                self._add_field(parent, label, str(value))
    
    def _add_field(self, parent, label: str, value: str):
        """Adiciona campo de informação."""
        field_frame = ctk.CTkFrame(parent, fg_color="transparent")
        field_frame.pack(fill="x", pady=2)
        
        label_widget = ctk.CTkLabel(
            field_frame,
            text=f"{label}:",
            font=FONTS["body"],
            text_color=("gray50", "gray70"),
            anchor="w",
            width=150
        )
        label_widget.pack(side="left")
        
        value_widget = ctk.CTkLabel(
            field_frame,
            text=value,
            font=FONTS["body"],
            anchor="w"
        )
        value_widget.pack(side="left", fill="x", expand=True)


class ProgressDialog(ctk.CTkToplevel):
    """Diálogo de progresso com animação."""
    
    def __init__(self, master, title: str = "Processando...", **kwargs):
        super().__init__(master, **kwargs)
        
        self.title(title)
        self.geometry("400x150")
        self.resizable(False, False)
        
        # Centralizar na tela
        self.transient(master)
        self.grab_set()
        
        # Título
        title_label = ctk.CTkLabel(
            self,
            text=title,
            font=FONTS["heading"]
        )
        title_label.pack(pady=(SPACING["lg"], SPACING["md"]))
        
        # Barra de progresso indeterminada
        self.progress = ctk.CTkProgressBar(self, mode="indeterminate")
        self.progress.pack(pady=SPACING["md"], padx=SPACING["xl"], fill="x")
        self.progress.start()
        
        # Mensagem de status
        self.status_label = ctk.CTkLabel(
            self,
            text="Aguarde...",
            font=FONTS["body"],
            text_color=("gray50", "gray70")
        )
        self.status_label.pack(pady=(0, SPACING["lg"]))
    
    def update_status(self, message: str):
        """Atualiza mensagem de status."""
        self.status_label.configure(text=message)
        self.update()
    
    def close_dialog(self):
        """Fecha o diálogo."""
        self.progress.stop()
        self.grab_release()
        self.destroy()
