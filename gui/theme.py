"""
theme.py - Configurações de tema da interface
"""
import customtkinter as ctk

# Configuração de aparência padrão
ctk.set_appearance_mode("dark")  # "dark" ou "light"
ctk.set_default_color_theme("blue")  # "blue", "green", "dark-blue"

# Cores customizadas
COLORS = {
    "dark": {
        "bg": "#1a1a1a",
        "fg": "#ffffff",
        "primary": "#1f6aa5",
        "secondary": "#144870",
        "success": "#2fa572",
        "warning": "#ff9800",
        "error": "#f44336",
        "neutral": "#757575",
        "card_bg": "#2b2b2b",
        "border": "#404040",
    },
    "light": {
        "bg": "#f5f5f5",
        "fg": "#000000",
        "primary": "#1f6aa5",
        "secondary": "#5fa8d3",
        "success": "#4caf50",
        "warning": "#ff9800",
        "error": "#f44336",
        "neutral": "#9e9e9e",
        "card_bg": "#ffffff",
        "border": "#e0e0e0",
    }
}

# Fontes
FONTS = {
    "title": ("Segoe UI", 24, "bold"),
    "heading": ("Segoe UI", 18, "bold"),
    "subheading": ("Segoe UI", 14, "bold"),
    "body": ("Segoe UI", 12),
    "small": ("Segoe UI", 10),
    "mono": ("Consolas", 11),
}

# Espaçamentos
SPACING = {
    "xs": 4,
    "sm": 8,
    "md": 12,
    "lg": 20,
    "xl": 32,
}

# Dimensões
SIZES = {
    "window_width": 1000,
    "window_height": 700,
    "sidebar_width": 350,
    "button_height": 36,
    "input_height": 36,
}

# Emojis para sentimento
SENTIMENT_EMOJI = {
    "positivo": "✅",
    "negativo": "❌",
    "neutro": "⚪",
}

SENTIMENT_COLOR = {
    "positivo": "#2fa572",
    "negativo": "#f44336",
    "neutro": "#757575",
}


def get_color(color_name: str, theme: str = "dark") -> str:
    """Retorna cor do tema atual."""
    return COLORS.get(theme, COLORS["dark"]).get(color_name, "#ffffff")
