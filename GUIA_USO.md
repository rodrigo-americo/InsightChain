# 🚀 Guia de Uso Rápido

## ✅ Projeto Reestruturado com Sucesso!

O projeto foi completamente refatorado seguindo a arquitetura modular solicitada.

## 📁 Estrutura Final

```
prova_lang/
├── core/                       # Configurações e utilitários centrais
│   ├── config.py              # Configurações do projeto
│   └── logger.py              # Sistema de logging
│
├── modules/                    # Módulos funcionais
│   ├── summarizer/            # Geração de resumos
│   │   ├── llm_summary.py     # LLM (OpenAI/LangChain)
│   │   └── wiki_fallback.py   # Fallback Wikipedia
│   │
│   ├── news/                  # Coleta e análise de notícias
│   │   ├── rss_fetcher.py     # RSS e HTML scraping
│   │   ├── html_scraper.py    # Scraping avançado (futuro)
│   │   └── sentiment.py       # Análise de sentimento
│   │
│   ├── stocks/                # Dados de ações
│   │   └── price.py           # yfinance integration
│   │
│   ├── pipeline/              # Orquestração
│   │   └── workflow.py        # Pipeline completo
│   │
│   └── utils/                 # Utilitários
│       └── helpers.py         # Funções auxiliares
│
├── gui/                       # 🆕 Interface Gráfica
│   ├── app.py                 # Janela principal
│   ├── widgets.py             # Componentes visuais
│   └── theme.py               # Cores e estilos
│
├── gui_main.py                # 🆕 Executar interface gráfica
├── main.py                    # CLI principal
├── requirements.txt           # Dependências
├── README.md                  # Documentação completa
└── .gitignore                 # Gitignore configurado
```

## 🔧 Como Usar

### Opção 1: Interface Gráfica 🖥️ (RECOMENDADO)

A forma mais fácil e visual de usar o projeto!

```powershell
python gui_main.py
```

**Recursos da GUI:**
- ✨ Interface moderna e intuitiva
- 🌙 Tema dark/light alternável
- 📝 Formulário simples de preencher
- 📊 Resultados visuais com cores e ícones
- ⚡ Não trava (processamento em background)
- 🔗 Links clicáveis nas notícias
- 📈 Gráficos e indicadores de sentimento

**Como usar:**
1. Execute `python gui_main.py`
2. Preencha o nome da empresa
3. (Opcional) Adicione o ticker da ação
4. Ajuste número de notícias com o slider
5. Clique em "🔍 Analisar"
6. Aguarde os resultados aparecerem!

---

### Opção 2: Linha de Comando 💻

Para usuários avançados ou automação.

#### 1. Ativar ambiente virtual (se ainda não ativado)
```powershell
.\.venv\Scripts\activate
```

### 2. Ver opções disponíveis
```powershell
python main.py --help
```

### 3. Exemplos de uso

#### Análise básica (sem ticker)
```powershell
python main.py Petrobras
```

#### Com ticker de ação
```powershell
python main.py Petrobras --ticker PETR4.SA
```

#### Mais notícias
```powershell
python main.py Vale --ticket VALE3.SA --noticias 10
```

#### Apenas resumo (sem notícias nem ações)
```powershell
python main.py "Itaú Unibanco" --sem-noticias --sem-acoes
```

#### Análise completa
```powershell
python main.py "Magazine Luiza" --ticker MGLU3.SA --noticias 8
```

## 🔑 Configurar OpenAI (Opcional)

Para usar o LLM em vez de Wikipedia:

```powershell
# PowerShell
$env:OPENAI_API_KEY = "sua-chave-aqui"

# Executar
python main.py Petrobras
```

Sem a chave, o sistema usa Wikipedia automaticamente como fallback.

## 📊 O que o programa faz:

1. **Resumo da Empresa**: 
   - Tenta gerar via LLM (se tiver chave OpenAI)  
   - Caso contrário, busca na Wikipedia
   
2. **Notícias Recentes**:
   - Busca via RSS do Google News
   - Analisa sentimento (positivo/negativo/neutro)
   - Mostra sentimento geral

3. **Dados de Ações** (se fornecer ticker):
   - Preço atual
   - Abertura, máxima, mínima
   - Volume
   - Informações da empresa

## 🎯 Exemplos de Tickers

### Brasil (B3)
- Petrobras: `PETR4.SA`
- Vale: `VALE3.SA`
- Itaú: `ITUB4.SA`
- Magazine Luiza: `MGLU3.SA`

### EUA
- Apple: `AAPL`
- Microsoft: `MSFT`
- Tesla: `TSLA`

## ✨ Melhorias Implementadas

1. ✅ Arquitetura modular e organizada
2. ✅ Separação de responsabilidades
3. ✅ Configuração centralizada
4. ✅ Logging estruturado
5. ✅ CLI com argparse
6. ✅ Tratamento de erros robusto
7. ✅ Documentação completa
8. ✅ Type hints
9. ✅ Fallbacks automáticos
10. ✅ **Interface gráfica moderna com CustomTkinter** 🆕

## 🐛 Resolução de Problemas

### Erro de importação
```powershell
pip install -r requirements.txt
```

### Erro com langchain
```powershell
pip install langchain-openai langchain-core
```

### Wikipedia não funciona
```powershell
pip install wikipedia
```

## 📚 Próximos Passos (Opcional)

1. Adicionar testes unitários
2. Implementar cache de resultados
3. Adicionar mais fontes de notícias
4. Exportar resultados para JSON/CSV
5. Adicionar gráficos de histórico de ações

---

**Projeto reestruturado por:** Antigravity AI
**Data:** 09/12/2025
