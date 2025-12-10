# 📋 Documentação do Fluxo de Execução
## Aplicativo de Análise de Empresas

**Projeto:** Analisador de Empresas - Prova Lang  
**Data:** 09/12/2025  
**Versão:** 1.0

---

## 📚 Sumário

1. [Visão Geral](#visão-geral)
2. [Arquitetura do Sistema](#arquitetura-do-sistema)
3. [Fluxo de Execução CLI](#fluxo-de-execução-cli)
4. [Fluxo de Execução GUI](#fluxo-de-execução-gui)
5. [Pipeline de Dados](#pipeline-de-dados)
6. [Módulos e Responsabilidades](#módulos-e-responsabilidades)
7. [Fluxogramas](#fluxogramas)

---

## 🎯 Visão Geral

O sistema é uma aplicação modular de análise de empresas que oferece duas interfaces de acesso:
- **CLI (Command Line Interface)**: Para usuários técnicos e automação
- **GUI (Graphical User Interface)**: Para usuários finais com interface visual moderna

### Funcionalidades Principais

1. **Resumo de Empresa**: Geração via LLM (OpenAI) ou fallback para Wikipedia
2. **Notícias Recentes**: Coleta via RSS do Google News com análise de sentimento
3. **Dados de Ações**: Preços, informações e histórico via yfinance
4. **Visualização Gráfica**: Gráfico de preços dos últimos 7 dias (GUI)

---

## 🏗️ Arquitetura do Sistema

### Estrutura de Diretórios

```
prova_lang/
├── main.py                    # CLI Entry Point
├── gui_main.py                # GUI Entry Point
│
├── core/                      # Configurações Centrais
│   ├── config.py             # Configurações do projeto
│   └── logger.py             # Sistema de logging
│
├── modules/                   # Módulos Funcionais
│   ├── summarizer/           # Geração de resumos
│   │   ├── llm_summary.py    # LLM (OpenAI/LangChain)
│   │   └── wiki_fallback.py  # Fallback Wikipedia
│   │
│   ├── news/                 # Notícias e sentimento
│   │   ├── rss_fetcher.py    # Coleta RSS
│   │   ├── html_scraper.py   # Scraping HTML
│   │   └── sentiment.py      # Análise de sentimento
│   │
│   ├── stocks/               # Dados financeiros
│   │   └── price.py          # yfinance API
│   │
│   ├── pipeline/             # Orquestração
│   │   └── workflow.py       # Pipeline principal
│   │
│   └── utils/                # Utilitários
│       └── helpers.py        # Funções auxiliares
│
└── gui/                       # Interface Gráfica
    ├── app.py                # Janela principal
    ├── widgets.py            # Componentes customizados
    ├── chart.py              # Geração de gráficos
    └── theme.py              # Configurações visuais
```

### Padrões de Design Utilizados

- **Modular Architecture**: Separação clara de responsabilidades
- **Pipeline Pattern**: Processamento sequencial com error handling
- **Factory Pattern**: Criação de widgets customizados
- **Observer Pattern**: Threading para operações assíncronas (GUI)

---

## 💻 Fluxo de Execução CLI

### 1. Inicialização

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Usuário executa: python main.py Petrobras --ticker PETR4.SA │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. main.py: Parse de argumentos (argparse)                  │
│    - empresa: "Petrobras"                                    │
│    - ticker: "PETR4.SA"                                      │
│    - incluir_noticias: True                                  │
│    - incluir_acoes: True                                     │
│    - num_noticias: 5                                         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. Chamada: execute_company_analysis()                       │
│    Localização: modules/pipeline/workflow.py                │
└─────────────────────────────────────────────────────────────┘
```

### 2. Pipeline de Processamento

```
┌─────────────────────────────────────────────────────────────┐
│ ETAPA 1: Geração de Resumo                                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ build_context(empresa)                                       │
│ ├─ Buscar na Wikipedia (pt → en fallback)                   │
│ └─ Construir contexto textual                               │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ Verificar OPENAI_API_KEY                                     │
│ ├─ SE existir → summarize_with_llm()                        │
│ │   ├─ Criar ChatOpenAI instance                            │
│ │   ├─ Criar PromptTemplate                                 │
│ │   ├─ Executar LLMChain                                    │
│ │   └─ Retornar resumo estruturado                          │
│ └─ SE NÃO → Retornar resumo Wikipedia                       │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ ETAPA 2: Coleta de Notícias                                 │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ fetch_news_rss(empresa, limite)                             │
│ ├─ Construir URL Google News RSS                            │
│ ├─ Fazer request HTTP                                        │
│ ├─ Parse XML (BeautifulSoup)                                │
│ └─ Retornar lista de notícias                               │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ analyze_news_sentiment(noticias)                            │
│ ├─ Para cada notícia:                                        │
│ │   ├─ analyze_sentiment(titulo)                            │
│ │   │   ├─ Análise baseada em regras (PT-BR)               │
│ │   │   ├─ Palavras positivas/negativas                     │
│ │   │   └─ Calcular polaridade e classificação             │
│ │   └─ Adicionar dados de sentimento                        │
│ └─ Retornar notícias enriquecidas

                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ get_overall_sentiment(noticias)                             │
│ └─ Calcular estatísticas agregadas                          │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ ETAPA 3: Dados de Ações (se ticker fornecido)              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ get_stock_price(ticker)                                      │
│ ├─ Criar yfinance.Ticker instance                           │
│ ├─ Obter info e histórico                                   │
│ └─ Retornar dados de preço                                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ get_stock_info(ticker)                                       │
│ └─ Retornar informações da empresa                          │
└─────────────────────────────────────────────────────────────┘
```

### 3. Saída de Resultados

```
┌─────────────────────────────────────────────────────────────┐
│ Montar CompanyAnalysisResult                                 │
│ ├─ empresa: str                                              │
│ ├─ resumo: str                                               │
│ ├─ resumo_fonte: 'llm' | 'wikipedia'                        │
│ ├─ noticias: List[Dict]                                      │
│ ├─ sentimento_geral: Dict                                    │
│ ├─ dados_acao: Dict                                          │
│ ├─ info_acao: Dict                                           │
│ └─ erros: List[str]                                          │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ print_analysis_result(result)                                │
│ └─ Formatar e exibir no terminal                            │
└─────────────────────────────────────────────────────────────┘
```

---

## 🖥️ Fluxo de Execução GUI

### 1. Inicialização da Interface

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Usuário executa: python gui_main.py                      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. CompanyAnalyzerApp.__init__()                            │
│    ├─ Configurar janela (900x600)                           │
│    ├─ Centralizar na tela                                    │
│    ├─ Criar sidebar (formulário)                            │
│    └─ Criar main_area (resultados)                          │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. Exibir mensagem de boas-vindas                           │
│    "Preencha o formulário e clique em Analisar"            │
└─────────────────────────────────────────────────────────────┘
```

### 2. Interação do Usuário

```
┌─────────────────────────────────────────────────────────────┐
│ 4. Usuário preenche formulário:                             │
│    ├─ Nome da Empresa: "Petrobras"                          │
│    ├─ Ticker: "PETR4.SA"                                    │
│    ├─ Número de Notícias: 5 (slider)                        │
│    ├─ Incluir Notícias: ✓                                   │
│    └─ Incluir Ações: ✓                                      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 5. Usuário clica em "🔍 Analisar"                          │
│    Callback: _start_analysis()                              │
└─────────────────────────────────────────────────────────────┘
```

### 3. Processamento Assíncrono

```
┌─────────────────────────────────────────────────────────────┐
│ 6. _start_analysis()                                         │
│    ├─ Validar entrada (empresa não vazia)                   │
│    ├─ Coletar parâmetros                                     │
│    ├─ Desabilitar botão "⏳ Analisando..."                 │
│    └─ Criar Thread para _run_analysis()                     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 7. Thread Background: _run_analysis()                        │
│    ├─ Registrar tempo início                                │
│    ├─ execute_company_analysis()  [MESMO DO CLI]            │
│    ├─ Calcular tempo decorrido                              │
│    └─ Agendar _display_results() na thread principal        │
└─────────────────────────────────────────────────────────────┘
```

### 4. Exibição de Resultados

```
┌─────────────────────────────────────────────────────────────┐
│ 8. _display_results(result, elapsed)                        │
│    ├─ Limpar área de resultados                             │
│    ├─ Atualizar header                                       │
│    └─ Criar widgets:                                         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 9. Widget 1: ResultCard (Resumo)                            │
│    ├─ Título: "📄 Resumo da Empresa"                       │
│    ├─ Botão: "🔍 Expandir" → Modal 700x500                 │
│    └─ TextBox (100px altura, scrollable)                    │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 10. Widget 2: StockInfo (Dados de Ações)                   │
│     ├─ Gráfico de 7 dias (matplotlib)                       │
│     │   ├─ get_stock_history(ticker, "7d")                  │
│     │   ├─ create_price_chart(history, theme)               │
│     │   └─ Exibir como imagem PIL                           │
│     ├─ Preço Atual (grande, destacado)                      │
│     ├─ Dados do dia (abertura, máx, mín, volume)            │
│     └─ Informações da empresa                                │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 11. Widget 3: ResultCard (Sentimento Geral)                │
│     └─ Estatísticas: Total, Positivas, Negativas, Neutras  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 12. Widgets 4-N: NewsItem (cada notícia)                   │
│     ├─ Emoji sentimento + Classificação                     │
│     ├─ Título da notícia                                     │
│     ├─ Metadados (fonte, data)                              │
│     └─ Link clicável "🔗 Abrir"                             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ 13. Reabilitar botão "🔍 Analisar"                         │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 Pipeline de Dados

### Diagrama de Sequência - Análise Completa

```mermaid
sequenceDiagram
    participant User
    participant Main
    participant Pipeline
    participant Summarizer
    participant News
    participant Stocks
    participant Result

    User->>Main: Solicita análise (empresa, ticker)
    Main->>Pipeline: execute_company_analysis()
    
    Pipeline->>Summarizer: build_context(empresa)
    Summarizer->>Summarizer: get_wikipedia_summary()
    Summarizer-->>Pipeline: contexto
    
    alt OpenAI disponível
        Pipeline->>Summarizer: summarize_with_llm()
        Summarizer-->>Pipeline: resumo_llm
    else Sem OpenAI
        Pipeline->>Summarizer: get_wikipedia_summary()
        Summarizer-->>Pipeline: resumo_wiki
    end
    
    Pipeline->>News: fetch_news_rss(empresa)
    News-->>Pipeline: lista_noticias
    
    Pipeline->>News: analyze_news_sentiment()
    News-->>Pipeline: noticias_com_sentimento
    
    Pipeline->>News: get_overall_sentiment()
    News-->>Pipeline: sentimento_geral
    
    alt Ticker fornecido
        Pipeline->>Stocks: get_stock_price(ticker)
        Stocks-->>Pipeline: dados_preco
        
        Pipeline->>Stocks: get_stock_info(ticker)
        Stocks-->>Pipeline: info_empresa
    end
    
    Pipeline->>Result: CompanyAnalysisResult(...)
    Result-->>Main: resultado_completo
    Main-->>User: Exibir resultado
```

### Fluxo de Dados - Análise de Sentimento

```
┌─────────────────┐
│ Título Notícia  │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ analyze_sentiment(titulo)           │
│                                     │
│ 1. Converter para lowercase        │
│ 2. Contar palavras positivas       │
│ 3. Contar palavras negativas       │
│ 4. Calcular score = pos - neg      │
│ 5. Normalizar para -1 a 1          │
│                                     │
│ SE score > 0  → "positivo"          │
│ SE score < 0  → "negativo"          │
│ SE score == 0 → "neutro"            │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Resultado:                          │
│ {                                   │
│   "polaridade": 0.33,               │
│   "subjetividade": 0.0,             │
│   "classificacao": "positivo"       │
│ }                                   │
└─────────────────────────────────────┘
```

### Fluxo de Dados - Gráfico de Preços

```
┌──────────────┐
│ Ticker       │
└──────┬───────┘
       │
       ▼
┌─────────────────────────────────────┐
│ get_stock_history(ticker, "7d")     │
│ └─ yfinance API                     │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ history: List[Dict]                 │
│ [                                   │
│   {                                 │
│     "data": "2025-12-03",           │
│     "fechamento": 31.50,            │
│     "volume": 1234567               │
│   },                                │
│   ...                               │
│ ]                                   │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ create_price_chart(history, theme)  │
│                                     │
│ 1. Configurar matplotlib            │
│ 2. Extrair datas e preços           │
│ 3. Criar figura (6x3, dpi=100)      │
│ 4. Plot linha + área preenchida     │
│ 5. Configurar labels e grid         │
│ 6. Converter para PIL Image         │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│ PIL.Image (gráfico renderizado)     │
│ └─ Exibir em CTkLabel               │
└─────────────────────────────────────┘
```

---

## 📦 Módulos e Responsabilidades

### Core Package

| Módulo | Responsabilidade | Principais Funções |
|--------|------------------|-------------------|
| `config.py` | Configurações centralizadas | `Config` class com all settings |
| `logger.py` | Logging unificado | `setup_logger()` |

### Summarizer Package

| Módulo | Responsabilidade | Principais Funções |
|--------|------------------|-------------------|
| `llm_summary.py` | Geração via LLM | `summarize_with_llm()`, `build_context()` |
| `wiki_fallback.py` | Fallback Wikipedia | `get_wikipedia_summary()` |

### News Package

| Módulo | Responsabilidade | Principais Funções |
|--------|------------------|-------------------|
| `rss_fetcher.py` | Coleta de notícias | `fetch_news_rss()`, `fetch_news_html()` |
| `sentiment.py` | Análise de sentimento | `analyze_sentiment()`, `analyze_news_sentiment()` |
| `html_scraper.py` | Scraping avançado | `scrape_article_content()` (futuro) |

### Stocks Package

| Módulo | Responsabilidade | Principais Funções |
|--------|------------------|-------------------|
| `price.py` | Dados financeiros | `get_stock_price()`, `get_stock_info()`, `get_stock_history()` |

### Pipeline Package

| Módulo | Responsabilidade | Principais Funções |
|--------|------------------|-------------------|
| `workflow.py` | Orquestração | `execute_company_analysis()`, `print_analysis_result()` |

### GUI Package

| Módulo | Responsabilidade | Principais Classes/Funções |
|--------|------------------|---------------------------|
| `app.py` | Janela principal | `CompanyAnalyzerApp`, `run_app()` |
| `widgets.py` | Componentes UI | `ResultCard`, `NewsItem`, `StockInfo` |
| `chart.py` | Geração de gráficos | `create_price_chart()` |
| `theme.py` | Estilos visuais | `COLORS`, `FONTS`, `SPACING` |

---

## 📊 Fluxogramas

### Fluxograma Principal - CLI

```
                    [INÍCIO]
                       │
                       ▼
            ┌──────────────────────┐
            │ Parse argumentos CLI │
            └──────────┬───────────┘
                       │
                       ▼
            ┌──────────────────────┐
            │ Validar entrada      │
            └──────────┬───────────┘
                       │
                       ▼
            ╔══════════════════════╗
            ║ execute_company_     ║
            ║ analysis()           ║
            ╚══════════╦═══════════╝
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
   [RESUMO]       [NOTÍCIAS]     [AÇÕES]
        │              │              │
        │              ▼              │
        │     ┌────────────────┐     │
        │     │ Análise        │     │
        │     │ Sentimento     │     │
        │     └────────┬───────┘     │
        │              │              │
        └──────────────┼──────────────┘
                       │
                       ▼
            ┌──────────────────────┐
            │ Montar Resultado     │
            └──────────┬───────────┘
                       │
                       ▼
            ┌──────────────────────┐
            │ Exibir no Terminal   │
            └──────────┬───────────┘
                       │
                       ▼
                     [FIM]
```

### Fluxograma - GUI com Threading

```
              [INÍCIO GUI]
                    │
                    ▼
         ┌──────────────────────┐
         │ Inicializar Interface│
         └──────────┬───────────┘
                    │
                    ▼
         ┌──────────────────────┐
         │ Exibir Formulário    │
         └──────────┬───────────┘
                    │
                    ▼
         ┌──────────────────────┐
         │ Aguardar Usuário     │◄───┐
         └──────────┬───────────┘    │
                    │                │
              [Clique Analisar]      │
                    │                │
                    ▼                │
         ┌──────────────────────┐   │
         │ Desabilitar Botão    │   │
         └──────────┬───────────┘   │
                    │                │
                    ▼                │
         ╔══════════════════════╗   │
         ║ THREAD BACKGROUND    ║   │
         ║                      ║   │
         ║ 1. Executar Pipeline │   │
         ║ 2. Calcular Tempo    │   │
         ║ 3. Agendar UI Update │   │
         ╚══════════╦═══════════╝   │
                    │                │
                    ▼                │
         ╔══════════════════════╗   │
         ║ THREAD PRINCIPAL     ║   │
         ║                      ║   │
         ║ 1. Limpar Tela       ║   │
         ║ 2. Criar Widgets     ║   │
         ║ 3. Exibir Resultados ║   │
         ║ 4. Reabilitar Botão  ║───┘
         ╚══════════════════════╝
```

### Fluxograma - Análise de Sentimento

```
         [Título da Notícia]
                 │
                 ▼
      ┌──────────────────────┐
      │ Lowercase            │
      └──────────┬───────────┘
                 │
                 ▼
      ╔══════════════════════╗
      ║ Contar Palavras      ║
      ║ Positivas            ║
      ╚══════════╦═══════════╝
                 │
                 ▼
      ╔══════════════════════╗
      ║ Contar Palavras      ║
      ║ Negativas            ║
      ╚══════════╦═══════════╝
                 │
                 ▼
      ┌──────────────────────┐
      │ score = pos - neg    │
      └──────────┬───────────┘
                 │
     ┌───────────┼───────────┐
     │           │           │
score>0     score<0     score=0
     │           │           │
     ▼           ▼           ▼
[Positivo] [Negativo]  [Neutro]
     │           │           │
     └───────────┼───────────┘
                 │
                 ▼
       ┌─────────────────┐
       │ Retornar:       │
       │ - polaridade    │
       │ - classificacao │
       └─────────────────┘
```

---

## 🔐 Tratamento de Erros

### Hierarquia de Erros

```
execute_company_analysis()
│
├─ try: Etapa 1 (Resumo)
│  ├─ try: build_context()
│  │  └─ catch: Log warning, continua
│  └─ try: summarize_with_llm()
│     └─ catch: Fallback para Wikipedia
│
├─ try: Etapa 2 (Notícias)
│  ├─ try: fetch_news_rss()
│  │  └─ catch: Retorna lista vazia
│  └─ try: analyze_sentiment()
│     └─ catch: Retorna neutro
│
└─ try: Etapa 3 (Ações)
   ├─ try: get_stock_price()
   │  └─ catch: Retorna None
   └─ try: get_stock_info()
      └─ catch: Retorna None

Resultado SEMPRE retornado, mesmo com erros
Erros acumulados em: result.erros[]
```

---

## 📈 Métricas de Execução

### Tempo Médio por Etapa

| Etapa | Tempo Estimado |
|-------|----------------|
| Resumo (Wikipedia) | 1-3s |
| Resumo (LLM) | 5-10s |
| Notícias RSS | 1-2s |
| Análise Sentimento | 0.1-0.5s |
| Dados Ações | 1-2s |
| Gráfico (7 dias) | 0.5-1s |
| **Total (sem LLM)** | **3-8s** |
| **Total (com LLM)** | **7-15s** |

---

## ✅ Checklist de Validação

### Antes de Executar
- [ ] Python 3.8+ instalado
- [ ] Ambiente virtual ativado
- [ ] Dependências instaladas (`pip install -r requirements.txt`)
- [ ] (Opcional) `OPENAI_API_KEY` configurada

### Execução CLI
- [ ] `python main.py --help` funciona
- [ ] Análise básica retorna resumo
- [ ] Com ticker, retorna dados de ações
- [ ] Notícias aparecem com sentimento
- [ ] Erros são logados apropriadamente

### Execução GUI
- [ ] `python gui_main.py` abre janela
- [ ] Formulário aceita entrada
- [ ] Botão Analisar desabilita durante execução
- [ ] Resultados aparecem em cards
- [ ] Gráfico de 7 dias renderiza
- [ ] Botão Expandir abre modal
- [ ] Tema dark/light funciona
- [ ] Links de notícias abrem navegador

---

## 📝 Notas Técnicas

### Dependências Críticas
- `customtkinter`: GUI moderna
- `matplotlib`: Geração de gráficos
- `yfinance`: Dados financeiros
- `langchain` + `langchain-openai`: LLM integration
- `beautifulsoup4`: Parse HTML/XML
- `wikipedia`: API Wikipedia

### Variáveis de Ambiente
```bash
# Opcional - Para usar LLM
OPENAI_API_KEY=sk-...

# Opcional - Customizar modelo
OPENAI_MODEL=gpt-4o-mini

# Opcional - Ajustar temperatura
OPENAI_TEMPERATURE=0.0
```

### Logs
Todos os logs estão em stdout com formato:
```
YYYY-MM-DD HH:MM:SS - module_name - LEVEL - message
```

Níveis: DEBUG, INFO, WARNING, ERROR, CRITICAL

---

## 🎓 Conclusão

Este documento detalha o fluxo completo de execução do Analisador de Empresas, desde a entrada do usuário até a exibição dos resultados. O sistema demonstra:

1. **Arquitetura Modular**: Separação clara de responsabilidades
2. **Dual Interface**: CLI para power users, GUI para público geral
3. **Pipeline Robusto**: Processamento com fallbacks e error handling
4. **Visualização Rica**: Gráficos e interface moderna
5. **Performance Assíncrona**: Threading para não bloquear GUI

### Próximas Evoluções Possíveis
- Cache de resultados para consultas repetidas
- Exportação para PDF/JSON
- Comparação entre múltiplas empresas
- Alertas automáticos de notícias
- Gráficos interativos (plotly)

---

**Documento gerado em:** 09/12/2025  
**Versão do Sistema:** 1.0  
**Autor:** Rodrigo Gregorio Americo
