# 📊 Análise de Empresas - Prova Lang

Sistema modular para análise completa de empresas, incluindo:
- 📄 Resumo gerado por LLM (OpenAI) ou Wikipedia
- 📰 Notícias recentes do Google News
- 💭 Análise de sentimento das notícias
- 📈 Dados de ações (preço, histórico, informações)

## 🏗️ Estrutura do Projeto

```
projeto/
│
├── main.py                     # Entrada principal (CLI)
│
├── core/
│   ├── __init__.py
│   ├── config.py               # Configurações gerais
│   └── logger.py               # Logger central
│
├── modules/
│   ├── __init__.py
│   │
│   ├── summarizer/
│   │   ├── __init__.py
│   │   ├── llm_summary.py      # Resumo via LLaMA/OpenAI
│   │   └── wiki_fallback.py    # Fallback Wikipedia
│   │
│   ├── news/
│   │   ├── __init__.py
│   │   ├── rss_fetcher.py      # Scraping via RSS
│   │   ├── html_scraper.py     # Scraping HTML (futuro)
│   │   └── sentiment.py        # Análise de sentimento
│   │
│   ├── stocks/
│   │   ├── __init__.py
│   │   └── price.py            # yfinance API
│   │
│   ├── pipeline/
│   │   ├── __init__.py
│   │   └── workflow.py         # Pipeline organizado
│   │
│   └── utils/
│       ├── __init__.py
│       └── helpers.py
│
├── gui/                        # Interface gráfica
│   ├── __init__.py
│   ├── app.py                  # Janela principal
│   ├── widgets.py              # Widgets customizados
│   └── theme.py                # Configurações de tema
│
├── gui_main.py                 # Entrada GUI
└── requirements.txt
```

## 🚀 Instalação

1. Clone o repositório
2. Crie um ambiente virtual:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. (Opcional) Configure sua chave da OpenAI:
```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY="sua-chave-aqui"

# Linux/Mac
export OPENAI_API_KEY="sua-chave-aqui"
```

## 📖 Uso

### 🖥️ Interface Gráfica (Recomendado)

Inicie a interface gráfica moderna:
```bash
python gui_main.py
```

**Funcionalidades da GUI:**
- 🎨 Interface moderna com tema dark/light
- 📝 Formulário intuitivo para entrada de dados
- 📊 Visualização rica e scroll ante dos resultados
- ⚡ Execução assíncrona (não trava a interface)
- 🎯 Indicadores visuais de sentimento
- 🔗 Links clicáveis para notícias

### 💻 Linha de Comando (CLI)

#### Uso Básico
```bash
python main.py "Nome da Empresa"
```

### Com Ticker de Ação
```bash
python main.py Petrobras --ticker PETR4.SA
```

### Opções Avançadas
```bash
# Mais notícias
python main.py Petrobras --ticker PETR4.SA --noticias 10

# Sem dados de ações
python main.py Petrobras --sem-acoes

# Sem notícias
python main.py Petrobras --sem-noticias

# Modo verbose
python main.py Petrobras -v
```

### Ajuda
```bash
python main.py --help
```

## 🔧 Módulos

### Core
- **config.py**: Configurações centralizadas (API keys, URLs, etc.)
- **logger.py**: Sistema de logging unificado

### Summarizer
- **llm_summary.py**: Gera resumos usando LangChain + OpenAI
- **wiki_fallback.py**: Fallback para resumos da Wikipedia

### News
- **rss_fetcher.py**: Busca notícias via RSS do Google News
- **html_scraper.py**: Scraping HTML (para expansão futura)
- **sentiment.py**: Análise de sentimento (positivo/negativo/neutro)

### Stocks
- **price.py**: Dados de ações via yfinance (preço, histórico, info)

### Pipeline
- **workflow.py**: Orquestra todos os módulos em um pipeline completo

### Utils
- **helpers.py**: Funções utilitárias (formatação, texto, etc.)

## 📝 Exemplos de Tickers

### Brasil (B3)
- Petrobras: `PETR4.SA`
- Vale: `VALE3.SA`
- Itaú: `ITUB4.SA`
- Bradesco: `BBDC4.SA`
- Ambev: `ABEV3.SA`

### EUA (NYSE/NASDAQ)
- Apple: `AAPL`
- Microsoft: `MSFT`
- Google: `GOOGL`
- Amazon: `AMZN`

## 🔑 Variáveis de Ambiente

- `OPENAI_API_KEY`: Chave da API OpenAI (opcional)
- `OPENAI_MODEL`: Modelo a usar (padrão: gpt-4o-mini)
- `OPENAI_TEMPERATURE`: Temperatura do modelo (padrão: 0.0)

## 📦 Dependências Principais

- **requests**: HTTP requests
- **beautifulsoup4**: Web scraping
- **langchain**: Framework LLM
- **openai**: API OpenAI
- **wikipedia**: API Wikipedia
- **yfinance**: Dados financeiros
- **customtkinter**: Interface gráfica moderna
- **Pillow**: Processamento de imagens

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor, abra uma issue ou pull request.

## 📄 Licença

MIT License
